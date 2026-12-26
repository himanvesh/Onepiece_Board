"""Downloads One Piece card data and TCGplayer prices from tcgcsv.com and writes data/cards.json."""
import json, os, urllib.request

BASE = "https://tcgcsv.com/tcgplayer"

def get(path):
    req = urllib.request.Request(f"{BASE}/{path}", headers={"User-Agent": "onepiece-local-board"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r).get("results", [])

cat = next(c for c in get("categories") if "one piece" in c["name"].lower())
cid = cat["categoryId"]
cards = []
for g in get(f"{cid}/groups"):
    gid = g["groupId"]
    try:
        products = get(f"{cid}/{gid}/products")
        prices = get(f"{cid}/{gid}/prices")
    except Exception as e:
        print("skipped", g["name"], e)
        continue
    best = {}
    for p in prices:
        if p.get("marketPrice") is not None and p["productId"] not in best:
            best[p["productId"]] = p
    for pr in products:
        ext = {x["name"]: x["value"] for x in pr.get("extendedData", [])}
        if "Number" not in ext:      # sealed products have no card number
            continue
        pp = best.get(pr["productId"], {})
        cards.append({"id": pr["productId"], "name": pr["name"], "set": g["name"], "number": ext["Number"],
                      "rarity": ext.get("Rarity", ""), "image": pr.get("imageUrl", ""), "url": pr.get("url", ""),
                      "market": pp.get("marketPrice"), "low": pp.get("lowPrice")})

os.makedirs("data", exist_ok=True)
with open("data/cards.json", "w") as f:
    json.dump(cards, f, separators=(",", ":"))
print(len(cards), "cards saved")
