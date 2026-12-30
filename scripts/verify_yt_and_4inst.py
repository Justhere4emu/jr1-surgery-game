import urllib.request, urllib.parse, re, json
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageOps

# 1. Verify YouTube IDs via oEmbed
queries = [
    ("suturing", "Geeky Medics simple interrupted suture"),
    ("efast", "POCUS 101 eFAST exam"),
    ("lapchole", "SAGES critical view of safety laparoscopic cholecystectomy"),
    ("foley", "Geeky Medics male catheterisation"),
    ("abg", "Geeky Medics arterial blood gas"),
    ("airway", "modified Mallampati classification intubation"),
]
print("=== YOUTUBE OEMBED VERIFICATION ===")
yt_out = {}
for key, q in queries:
    try:
        u = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q)
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
        html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
        ids = []
        for m in re.finditer(r'"videoId":"([a-zA-Z0-9_-]{11})"', html):
            vid = m.group(1)
            if vid not in ids:
                ids.append(vid)
            if len(ids) >= 5:
                break
        for vid in ids:
            try:
                oe = json.loads(
                    urllib.request.urlopen(
                        f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json",
                        timeout=8,
                    ).read().decode()
                )
                print(f"[OK] {key:10s} | {vid} | {oe.get('author_name')} | {oe.get('title')}")
                yt_out[key] = {"id": vid, "author": oe.get("author_name"), "title": oe.get("title")}
                break
            except Exception:
                pass
    except Exception as e:
        print(f"[ERR] {key}: {e}")

# 2. Fetch remaining 4 instruments via direct Wikimedia Commons known titles/categories
UA = "JR1SurgeryQuestBot/1.0 (local verification)"
cand_dir = Path(r"C:\JR1Temp\jr1-surgery-game\scripts\candidates")

def api(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=20).read().decode())

def strip_h(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()

def try_search(key, terms, req_any):
    for t in terms:
        try:
            d = api({"action": "query", "list": "search", "srnamespace": 6, "srsearch": t, "srlimit": 12, "format": "json"})
            hits = [h["title"] for h in d.get("query", {}).get("search", []) if any(k in h["title"].lower() for k in req_any)]
            if not hits:
                continue
            info_d = api({"action": "query", "titles": "|".join(hits[:8]), "prop": "imageinfo", "iiprop": "url|extmetadata|mime|size", "iiurlwidth": 1000, "format": "json"})
            for p in info_d.get("query", {}).get("pages", {}).values():
                if "imageinfo" not in p:
                    continue
                inf = p["imageinfo"][0]
                if inf.get("mime") not in ("image/jpeg", "image/png", "image/webp"):
                    continue
                lic = strip_h(inf.get("extmetadata", {}).get("LicenseShortName", {}).get("value", ""))
                if not any(x in lic.upper() for x in ("CC", "PUBLIC DOMAIN", "PD")) or "NC" in lic.upper() or "ND" in lic.upper():
                    continue
                raw = urllib.request.urlopen(urllib.request.Request(inf.get("thumburl") or inf["url"], headers={"User-Agent": UA}), timeout=20).read()
                out = cand_dir / f"{key}.webp"
                with Image.open(BytesIO(raw)) as im:
                    im = ImageOps.exif_transpose(im)
                    im = im.convert("RGBA" if im.mode in ("RGBA", "LA") else "RGB")
                    im.thumbnail((1000, 1000), Image.Resampling.LANCZOS)
                    im.save(out, format="WEBP", quality=82, method=6)
                artist = re.sub(r"\s+", " ", strip_h(inf.get("extmetadata", {}).get("Artist", {}).get("value", "")))[:65] or "Wikimedia Commons"
                print(f"[IMG] {key:10s} | {lic} | {p['title']}")
                return {"title": p["title"], "license": lic, "sourceName": f"Wikimedia Commons ({artist})", "attributionUrl": inf.get("descriptionurl", "")}
        except Exception as e:
            print(f"[IMG-ERR] {key} ({t}): {e}")
    print(f"[MISS] {key}")
    return None

print("\n=== REMAINING 4 INSTRUMENTS ===")
imgs_out = {}
imgs_out["hemostat"] = try_search("hemostat", ["File:Halsted", "File:Mosquito forceps", "File:Kelly clamp", "Arterienklemme", "Pean forceps"], ["halsted", "mosquito", "kelly", "arterienklemme", "pean", "hemostat", "klemme"])
imgs_out["backhaus"] = try_search("backhaus", ["File:Backhaus", "Tuchklemme", "Pinza de campo", "towel clamp"], ["backhaus", "tuchklemme", "campo", "towel"])
imgs_out["ett"] = try_search("ett", ["File:Endotracheal", "File:Tracheal tube", "Endotrachealtubus", "Magill tube"], ["endotracheal", "tracheal", "tubus", "ett"])
imgs_out["mesh"] = try_search("mesh", ["File:Hernia mesh", "File:Surgical mesh", "Polypropylen Netz Hernie", "Marlex mesh"], ["mesh", "netz"])

Path(cand_dir / "round2.json").write_text(json.dumps({"youtube": yt_out, "images": imgs_out}, indent=2, ensure_ascii=False), encoding="utf-8")
