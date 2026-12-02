#!/usr/bin/env python3
"""Fetch real Amazon product images for the OPU shop through the official Creators API.

Writes data/amazon_images.json = {ASIN: {url, width, height, fetched_at, title}}.
js/shop.js reads that file and swaps the drawn illustration on each shop card for the
image URL the API returned (hotlinked, never downloaded), still linked to the affiliate URL.

Standard library only. Credentials come ONLY from environment variables:
    AMAZON_CREATORS_CLIENT_ID          Credential ID   (Associates Central > Tools > Creators API)
    AMAZON_CREATORS_CLIENT_SECRET      Secret
    AMAZON_CREATORS_CREDENTIAL_VERSION Version, e.g. 3.1 (default 3.1 = North America)
    AMAZON_PARTNER_TAG                 store ID, default musicalgalaxi-20

Usage (from opu-website/):
    python3 scripts/fetch_amazon_images.py                 # fetch and write the JSON
    python3 scripts/fetch_amazon_images.py --purge-stale   # no network: drop entries older than 24 h
    python3 scripts/fetch_amazon_images.py --products ../_shop/products.json   # add ASINs from products.json

Exit codes: 0 written · 2 missing credentials · 3 API/token/network error (JSON left untouched)
            · 4 nothing usable came back (JSON left untouched).
On any error the previous JSON is NOT overwritten and the line ERROR_CODE=<code> is printed.

Docs this follows (read 2026-12-01):
  https://affiliate-program.amazon.com/creatorsapi/docs/en-us/get-started/using-curl
  https://affiliate-program.amazon.com/creatorsapi/docs/en-us/api-reference/operations/get-items
  https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/best-programming-practices
  https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/api-rates
  https://affiliate-program.amazon.com/creatorsapi/docs/en-us/troubleshooting/error-codes-and-messages
"""
import base64
import datetime as dt
import glob
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # opu-website/
OUT = os.path.join(HERE, "data", "amazon_images.json")

API_URL = "https://creatorsapi.amazon/catalog/v1/getItems"
MARKETPLACE = "www.amazon.com"
DEFAULT_TAG = "musicalgalaxi-20"
BATCH = 10                 # GetItems: "up to 10 ASINs in a single request"
MIN_GAP = 1.1              # seconds between calls: initial allowance is 1 TPS (8640 TPD)
MAX_AGE = 24 * 3600        # Associates IP License: an image link may be stored up to 24 hours
RESOURCES = ["images.primary.large", "images.primary.medium", "itemInfo.title"]

# Credential version -> token endpoint.
# 3.x (Login with Amazon) is documented on the official "Using cURL" page.
# 2.x (Cognito) is NOT on the official pages any more; these values come from a third-party
# write-up and are kept only as a fallback for older credentials - see docs/AMAZON_IMAGES_README.md.
TOKEN_V3 = {"3.1": "https://api.amazon.com/auth/o2/token",
            "3.2": "https://api.amazon.co.uk/auth/o2/token",
            "3.3": "https://api.amazon.co.jp/auth/o2/token"}
TOKEN_V2 = {"2.1": "https://creatorsapi.auth.us-east-1.amazoncognito.com/oauth2/token",
            "2.2": "https://creatorsapi.auth.eu-south-2.amazoncognito.com/oauth2/token",
            "2.3": "https://creatorsapi.auth.us-west-2.amazoncognito.com/oauth2/token"}

UA = "opu-shop-images/1.0"


class ApiError(Exception):
    def __init__(self, code, detail=""):
        super().__init__(code)
        self.code, self.detail = code, detail


def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def iso(t):
    return t.replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_iso(s):
    try:
        return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def fail(code, detail="", exit_code=3):
    # never echo request bodies or headers: they may carry the secret or the token
    print("ERROR_CODE=%s" % code)
    if detail:
        print("detail: %s" % detail[:300])
    print("data/amazon_images.json left untouched.")
    sys.exit(exit_code)


def collect_asins(products_path=None):
    asins = []
    seen = set()
    for f in sorted(glob.glob(os.path.join(HERE, "shop", "*.html"))):
        with open(f, encoding="utf-8") as fh:
            for a in re.findall(r'<a class="pimg"[^>]*?data-asin="([A-Z0-9]{10})"', fh.read()):
                if a not in seen:
                    seen.add(a); asins.append(a)
    if products_path and os.path.exists(products_path):
        with open(products_path, encoding="utf-8") as fh:
            for p in json.load(fh):
                a = str(p.get("asin", "")).strip()
                if re.fullmatch(r"[A-Z0-9]{10}", a) and a not in seen:
                    seen.add(a); asins.append(a)
    return asins


def _read_error(e):
    try:
        body = e.read().decode("utf-8", "replace")
    except Exception:
        body = ""
    try:
        j = json.loads(body)
    except ValueError:
        return None, body[:300]
    if isinstance(j, dict):
        code = j.get("reason") or j.get("type") or j.get("error") or j.get("code")
        msg = j.get("message") or j.get("error_description") or ""
        return code, msg
    return None, body[:300]


def get_token(cid, secret, version):
    if version in TOKEN_V3:
        req = urllib.request.Request(
            TOKEN_V3[version],
            data=json.dumps({"grant_type": "client_credentials", "client_id": cid,
                             "client_secret": secret, "scope": "creatorsapi::default"}).encode(),
            headers={"Content-Type": "application/json", "User-Agent": UA}, method="POST")
    elif version in TOKEN_V2:
        basic = base64.b64encode(("%s:%s" % (cid, secret)).encode()).decode()
        req = urllib.request.Request(
            TOKEN_V2[version],
            data=urllib.parse.urlencode({"grant_type": "client_credentials",
                                         "scope": "creatorsapi/default"}).encode(),
            headers={"Content-Type": "application/x-www-form-urlencoded",
                     "Authorization": "Basic " + basic, "User-Agent": UA}, method="POST")
    else:
        raise ApiError("UnknownCredentialVersion",
                       "version %r; expected one of %s" % (version, ", ".join(sorted(TOKEN_V3) + sorted(TOKEN_V2))))
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            j = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        code, msg = _read_error(e)
        raise ApiError(code or "TokenHTTP%d" % e.code, msg)
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise ApiError("TokenNetworkError", str(e))
    tok = j.get("access_token")
    if not tok:
        raise ApiError("NoAccessToken", "token endpoint answered without access_token")
    return tok


def get_items(token, version, tag, asins):
    auth = "Bearer " + token
    if version in TOKEN_V2:
        auth += ", Version " + version     # 2.x only (third-party source, see README)
    body = {"itemIds": asins, "itemIdType": "ASIN", "marketplace": MARKETPLACE,
            "partnerTag": tag, "resources": RESOURCES}
    req = urllib.request.Request(API_URL, data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": auth, "Content-Type": "application/json",
                                          "x-marketplace": MARKETPLACE, "User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            code, msg = _read_error(e)
            if e.code == 429 or e.code >= 500:
                if attempt < 3:
                    time.sleep(2 ** attempt * 2)
                    continue
            if e.code == 404:          # ResourceNotFoundException: none of these ASINs exist now
                return {"_not_found": True, "message": msg}
            raise ApiError(code or "HTTP%d" % e.code, msg)
        except (urllib.error.URLError, OSError, ValueError) as e:
            if attempt < 3:
                time.sleep(2 ** attempt * 2)
                continue
            raise ApiError("NetworkError", str(e))


def _pick(d, *keys):
    for k in keys:
        if isinstance(d, dict) and k in d:
            return d[k]
    return None


def parse_items(resp, stamp):
    out = {}
    res = _pick(resp, "itemResults", "itemsResult", "ItemsResult") or {}
    for it in _pick(res, "items", "Items") or []:
        asin = _pick(it, "asin", "ASIN")
        prim = _pick(_pick(it, "images", "Images") or {}, "primary", "Primary") or {}
        img = _pick(prim, "large", "Large") or _pick(prim, "medium", "Medium")
        if not asin or not isinstance(img, dict):
            continue
        url = _pick(img, "url", "URL")
        if not (isinstance(url, str) and url.startswith("https://")):
            continue
        t = _pick(_pick(it, "itemInfo", "ItemInfo") or {}, "title", "Title")
        title = _pick(t, "displayValue", "DisplayValue", "value") if isinstance(t, dict) else t
        out[asin] = {"url": url, "width": int(_pick(img, "width", "Width") or 0),
                     "height": int(_pick(img, "height", "Height") or 0), "fetched_at": stamp}
        if isinstance(title, str) and title.strip():
            out[asin]["title"] = title.strip()
    errs = [(_pick(e, "code", "Code"), _pick(e, "message", "Message")) for e in (_pick(resp, "errors", "Errors") or [])]
    return out, errs


def write_json(data):
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(dict(sorted(data.items())), fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, OUT)


def purge_stale():
    if not os.path.exists(OUT):
        print("no data/amazon_images.json - nothing to purge"); return 0
    with open(OUT, encoding="utf-8") as fh:
        data = json.load(fh)
    cutoff = now_utc() - dt.timedelta(seconds=MAX_AGE)
    keep = {a: v for a, v in data.items()
            if isinstance(v, dict) and (parse_iso(v.get("fetched_at")) or cutoff) > cutoff}
    if len(keep) == len(data):
        print("nothing older than 24 h"); return 0
    write_json(keep)
    print("PURGED=%d stale image link(s); %d kept" % (len(data) - len(keep), len(keep)))
    return 0


def main(argv):
    if "--purge-stale" in argv:
        return purge_stale()
    products = None
    if "--products" in argv:
        i = argv.index("--products")
        products = argv[i + 1] if i + 1 < len(argv) else None

    cid = os.environ.get("AMAZON_CREATORS_CLIENT_ID", "").strip()
    secret = os.environ.get("AMAZON_CREATORS_CLIENT_SECRET", "").strip()
    version = os.environ.get("AMAZON_CREATORS_CREDENTIAL_VERSION", "").strip() or "3.1"
    tag = os.environ.get("AMAZON_PARTNER_TAG", "").strip() or DEFAULT_TAG
    if not cid or not secret:
        fail("MissingCredentials",
             "set AMAZON_CREATORS_CLIENT_ID and AMAZON_CREATORS_CLIENT_SECRET", exit_code=2)

    asins = collect_asins(products)
    print("ASINs on shop cards: %d -> %d GetItems call(s)" % (len(asins), -(-len(asins) // BATCH)))
    if not asins:
        fail("NoAsins", "no product cards found in shop/*.html", exit_code=4)

    stamp = iso(now_utc())
    result, problems, missing = {}, {}, 0
    try:
        token = get_token(cid, secret, version)
        last = 0.0
        for i in range(0, len(asins), BATCH):
            gap = MIN_GAP - (time.time() - last)
            if gap > 0:
                time.sleep(gap)
            last = time.time()
            batch = asins[i:i + BATCH]
            resp = get_items(token, version, tag, batch)
            if resp.get("_not_found"):
                missing += len(batch); continue
            got, errs = parse_items(resp, stamp)
            result.update(got)
            for code, _msg in errs:
                problems[code or "Unknown"] = problems.get(code or "Unknown", 0) + 1
    except ApiError as e:
        fail(e.code, e.detail)

    if problems:
        print("per-item notices: " + ", ".join("%s x%d" % kv for kv in sorted(problems.items())))
    if missing:
        print("batches answered 'not found': %d ASIN(s)" % missing)
    if not result:
        fail("NoImagesReturned", "the API answered but returned no usable image", exit_code=4)
    write_json(result)
    print("WROTE=%d image(s) of %d ASIN(s) to data/amazon_images.json at %s" % (len(result), len(asins), stamp))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
