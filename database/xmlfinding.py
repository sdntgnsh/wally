import gzip
import io
import logging
import sqlite3
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import List

import xml.etree.ElementTree as ET


# Base directory for the SQLite file (placed next to this module)
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "walmart_products.db"


# Public Walmart sitemap index files that list product-level sitemaps
SITEMAP_INDEX_URLS = [
    "https://www.walmart.com/sitemap_itp_01.xml",
    "https://www.walmart.com/sitemap_itp_02.xml",
    "https://www.walmart.com/sitemap_itp_03.xml",
]


# Logger for this module
logger = logging.getLogger(__name__)


def _download(url: str) -> bytes:
    """Download *url* and return the raw bytes.

    A tiny wrapper around ``urllib.request.urlopen`` that adds a meaningful
    User-Agent so the request is not rejected.
    """

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (compatible; WalmartScraper/1.0; +https://github.com/)"
        )
    }
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def _parse_xml_from_bytes(xml_bytes: bytes) -> ET.Element:
    """Parse *xml_bytes* and return the root ``Element`` object."""

    return ET.fromstring(xml_bytes)


def get_all_xml_websitepath() -> List[str]:
    """Return a list of product-level sitemap URLs from the Walmart index files.

    Walmart hosts three index files (``SITEMAP_INDEX_URLS``).  Each index
    contains many ``<sitemap>`` elements, each of which has a ``<loc>`` child
    pointing to a gzip-compressed sitemap (``.xml.gz``).
    """

    sitemap_urls: List[str] = []

    for index_url in SITEMAP_INDEX_URLS:
        try:
            xml_bytes = _download(index_url)
            root = _parse_xml_from_bytes(xml_bytes)

            # Iterate over <sitemap><loc> children.
            for sitemap in root.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}sitemap"):
                loc = sitemap.find("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
                if loc is not None and loc.text:
                    sitemap_urls.append(loc.text.strip())
        except Exception as exc:  # pragma: no cover – network errors are non-deterministic
            logger.warning("Failed to download or parse %s: %s", index_url, exc)

    return sitemap_urls


def get_all_the_product_link_from_xml(link: str) -> List[str]:
    """Download a product sitemap (*link*) and return all product URLs.

    The Walmart product-level sitemaps are delivered as gzip-compressed XML
    files.  This function downloads the file, decompresses it (if needed),
    parses the XML, and extracts every ``<loc>`` inside ``<url>`` elements.
    """

    logger.info("Processing sitemap: %s", link)
    try:
        raw_bytes = _download(link)

        # Decompress if the link points to a .gz file
        if link.endswith(".gz"):
            with gzip.GzipFile(fileobj=io.BytesIO(raw_bytes)) as gz:
                raw_bytes = gz.read()

        root = _parse_xml_from_bytes(raw_bytes)

        product_urls: List[str] = []
        for url in root.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url"):
            loc = url.find("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
            if loc is not None and loc.text:
                product_urls.append(loc.text.strip())

        return product_urls
    except Exception as exc:  # pragma: no cover
        logger.warning("Failed to process %s: %s", link, exc)
        return []


def _init_db():
    """Create the SQLite database and table if they do not exist."""

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS product_links (
                id   INTEGER PRIMARY KEY AUTOINCREMENT,
                url  TEXT NOT NULL UNIQUE
            )
            """
        )
        conn.commit()


def save_all_the_product_links_to_database(product_links: List[str]) -> None:
    """Persist *product_links* to the SQLite database.

    Duplicate URLs are ignored thanks to the UNIQUE constraint.
    """

    if not product_links:
        return

    _init_db()

    with sqlite3.connect(DB_PATH) as conn:
        conn.executemany(
            "INSERT OR IGNORE INTO product_links(url) VALUES (?)",
            ((url,) for url in product_links),
        )
        conn.commit()


def get_all_the_product_links() -> List[str]:
    """Fetch, aggregate, and store every product link exposed by Walmart.

    1. Retrieve all product-level sitemap URLs.
    2. Download and parse each sitemap in parallel (thread pool).
    3. Aggregate all product URLs, dropping duplicates.
    4. Persist the result to the SQLite database.

    The complete list of product URLs is also returned to the caller.
    """

    logger.info("Starting full product link retrieval workflow …")

    sitemap_urls = get_all_xml_websitepath()

    logger.info("Retrieved %d sitemap URLs", len(sitemap_urls))

    all_product_links: List[str] = []

    # Use a modest thread pool to avoid overwhelming either Walmart or the
    # local machine.8 threads offers good throughput without being rude.
    with ThreadPoolExecutor(max_workers=8) as executor:
        future_to_url = {
            executor.submit(get_all_the_product_link_from_xml, sitemap_url): sitemap_url
            for sitemap_url in sitemap_urls
        }

        for future in as_completed(future_to_url):
            product_links = future.result()
            all_product_links.extend(product_links)

    # Remove duplicates while preserving order (Python 3.7+ guarantees ordered dict)
    unique_product_links = list(dict.fromkeys(all_product_links))

    logger.info("Aggregated %d unique product links", len(unique_product_links))

    save_all_the_product_links_to_database(unique_product_links)

    logger.info("Finished persistence to database")

    return unique_product_links

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    )
    get_all_the_product_links()


