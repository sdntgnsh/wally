import requests

url = "https://www.croma.com/croma-200-watt-hand-blender-thermal-overload-protection-white-/p/244175"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Referer": "https://www.google.com/"
}

r = requests.get(url, headers=headers)
print("Status:", r.status_code)
print("Content snippet:", r.text[:500])
