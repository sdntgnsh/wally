
def get_all_xml_websitepath():
    """
    TODO: OPEN https://www.walmart.com/sitemap_itp_01.xml AND https://www.walmart.com/sitemap_itp_02.xml AND https://www.walmart.com/sitemap_itp_03.xml
    RETURN ALL THE XML SITE LISTED ON THESE XML FILES
    EXAMPLE:<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <sitemap>
<loc>https://www.walmart.com/sitemap_itp_01_1.xml.gz</loc>
<lastmod>2025-07-07</lastmod>
</sitemap>
    """
    pass


def get_all_the_product_link_from_xml(link: str):
    """
    TODO: OPEN ALL THE XML SITE LISTED ON THE XML FILES
    RETURN ALL THE PRODUCT LINKS
    EXAMPLE:<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:mobile="http://www.google.com/schemas/sitemap-mobile/1.0" xmlns:xhtml="http://www.w3.org/1999/xhtml">
    <url>
<loc>https://www.walmart.com/ip/Designart-Ancient-American-Flora-V-Traditional-Circle-Metal-Wall-Art-29x29-Disc-of-29/323358069</loc>
<lastmod>2025-05-30</lastmod>
</url>
    """
    pass

def save_all_the_product_links_to_database(product_links: list):
    """
    TODO: SAVE ALL THE PRODUCT LINKS TO THE DATABASE SQLITE
    """
    pass

def get_all_the_product_links():
    """
    TODO: GET ALL THE PRODUCT LINKS FROM ALL THE XML FILES then call get_all_the_product_link_from_xml in parllel AND THEN SAVE THEM TO SQLITE
    """
    xml_website_path = get_all_xml_websitepath()
    


