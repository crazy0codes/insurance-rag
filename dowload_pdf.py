# from pathlib import Path
# import requests

# Path("data/brochures").mkdir(
#     parents=True,
#     exist_ok=True
# )

# with open("pdf_links.txt") as f:
#     links = [line.strip() for line in f]

# for i, url in enumerate(links, start=1):

#     filename = url.split("/")[-1]

#     filepath = Path("data/brochures") / filename

#     if filepath.exists():
#         print(f"[{i}] Skip {filename}")
#         continue

#     print(f"[{i}] Downloading {filename}")

#     try:
#         r = requests.get(
#             url,
#             timeout=60
#         )

#         r.raise_for_status()

#         with open(filepath, "wb") as out:
#             out.write(r.content)

#     except Exception as e:
#         print("Failed:", e)


import requests
from pathlib import Path

Path("data/brochures").mkdir(
    parents=True,
    exist_ok=True
)

with open("data/brochure_urls.txt") as f:
    urls = [
        line.strip()
        for line in f
        if line.strip()
    ]

print("Found", len(urls), "PDFs")

for url in urls:
    filename = url.split("/")[-1]

    print("Downloading:", filename)

    r = requests.get(url, timeout=60)

    with open(
        f"data/brochures/{filename}",
        "wb"
    ) as fp:
        fp.write(r.content)