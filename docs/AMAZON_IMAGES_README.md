# Real Amazon product images in the shop

Built 2026-12-01. Shows Amazon's own product photo on every shop card, using only
Amazon's official **Creators API** (the successor to PA-API 5).

## What it does

1. `scripts/fetch_amazon_images.py` collects every ASIN that has a product card
   (`<a class="pimg" ... data-asin="...">` in `shop/*.html`; optionally also
   `--products ../_shop/products.json`), calls **GetItems** in batches of 10 at no
   more than 1 request per second, asks only for `images.primary.large`,
   `images.primary.medium` and `itemInfo.title`, and writes
   `data/amazon_images.json`:

   ```json
   {"B01DZXE9NC": {"url": "https://m.media-amazon.com/...", "width": 500, "height": 375,
                   "fetched_at": "2026-12-01T13:05:12Z", "title": "..."}}
   ```

2. `js/shop.js` (already loaded on every shop page) fetches `/data/amazon_images.json`
   and, for each card whose ASIN has an entry **fetched less than 24 hours ago**,
   replaces the drawn illustration with an `<img>` whose `src` is the URL the API
   returned (hotlinked, never downloaded or re-hosted), `alt` = product title,
   `loading="lazy"`, `width`/`height` from the API. The image stays inside the
   existing affiliate link (`https://www.amazon.com/dp/ASIN?tag=musicalgalaxi-20`),
   so the `affiliate_click` GA4 event is unchanged. If there is no entry, the entry is
   stale, the host is not an Amazon image host, or the image fails to load, the card
   keeps its illustration.

3. `.github/workflows/amazon-images.yml` runs at 13:05 and 01:05 UTC (and by hand),
   runs the script with the secrets, and commits `data/amazon_images.json` only if it
   changed. If the API refuses, the old file is kept and then any entry older than
   24 hours is removed (`--purge-stale`), so the site never keeps an expired link.

**No prices are requested or shown.**

## Secrets (GitHub → opu-website → Settings → Secrets and variables → Actions)

| Secret name | Value (from the Creators API credentials) |
|---|---|
| `AMAZON_CREATORS_CLIENT_ID` | Credential ID (Client ID) |
| `AMAZON_CREATORS_CLIENT_SECRET` | Secret (Client Secret) |
| `AMAZON_CREATORS_CREDENTIAL_VERSION` | Version, e.g. `3.1` (optional; default `3.1`) |

The partner tag `musicalgalaxi-20` is set in the workflow (not secret). The marketplace
is fixed to `www.amazon.com`.

## Run it by hand

- GitHub: **Actions → Amazon images → Run workflow**.
- Locally (from `opu-website/`), with the three variables exported in your own shell:
  `python3 scripts/fetch_amazon_images.py`. Never put the secret in a file in this repo.
- `python3 scripts/fetch_amazon_images.py --purge-stale` — no network; drops entries
  older than 24 hours.

Exit codes: `0` written · `2` missing credentials · `3` token/API/network error ·
`4` nothing usable returned. On every error the script prints `ERROR_CODE=<code>` and
leaves `data/amazon_images.json` untouched.

Common codes (official error page): `AssociateNotEligible` (403 — the account needs
**10 qualified sales in the trailing 30 days**), `InvalidToken` (401), `InvalidPartnerTag`
(400 — tag not mapped to the store of these credentials), `ThrottleException` (429 —
retried with back-off), `ResourceNotFoundException` (404 — that batch is skipped).

## The request, as documented

- Token (credential version 3.1, North America): `POST https://api.amazon.com/auth/o2/token`,
  `Content-Type: application/json`, body
  `{"grant_type":"client_credentials","client_id":…,"client_secret":…,"scope":"creatorsapi::default"}`.
  Token valid 3600 s; the script fetches one per run and reuses it. (3.2 → api.amazon.co.uk,
  3.3 → api.amazon.co.jp.)
- Call: `POST https://creatorsapi.amazon/catalog/v1/getItems` with headers
  `Authorization: Bearer <token>`, `Content-Type: application/json`,
  `x-marketplace: www.amazon.com`; body `itemIds` (≤10), `itemIdType: "ASIN"`,
  `marketplace`, `partnerTag`, `resources`.
- Response: `itemResults.items[]` each with `asin` and `images.primary.<size>.{url,height,width}`;
  matched by `asin` because order can change. Partial failures arrive in `errors[]`.

## The rules this follows

- Associates Program IP License §2(b): product content may be obtained through the
  Creators API or PA API. §2(h): "You will not store or cache Product Advertising Content
  consisting of an image", but you "may store a link to Product Advertising Content
  consisting of an image for up to 24 hours". §2(c)(iii): link each use to the relevant
  page of an Amazon Site. Hence: hotlink only, refresh twice a day, ignore/purge anything
  older than 24 h, image always inside the product's affiliate link.
- Creators API Best Programming Practices: Images (and ItemInfo) have a 1-day cache TTL;
  Offers (prices) 1 hour. §2(i) of the IP License requires a date/time stamp next to any
  price that is refreshed less often than hourly — this pipeline requests no price and
  the pages show none. Keep it that way.

## Uncertain — check on the first real run

- **Credential version 2.x.** The official pages now document only 3.x (Login with Amazon).
  If the CSV says 2.1/2.2/2.3, the script uses the Cognito token endpoint
  (`https://creatorsapi.auth.us-east-1.amazoncognito.com/oauth2/token` for 2.1, form-encoded,
  HTTP Basic, scope `creatorsapi/default`) and `Authorization: Bearer <token>, Version 2.1`.
  Those values come from a third-party write-up (dev.to, "Amazon PA-API v5 is shutting down…"),
  not from Amazon. If a 2.x credential fails, create a new credential in the same app
  (each app may hold two) — new ones are 3.x.
- **Title field name.** The docs name the resource `itemInfo.title` but this script reads
  `itemInfo.title.displayValue` (PA-API 5 shape) and falls back to the card's own name.
- **Eligibility.** The API answers `AssociateNotEligible` until the account has 10 qualified
  sales in the last 30 days; until then the cards keep the illustrations, which is the
  correct, compliant fallback.

## Docs used (read 2026-12-01)

- https://affiliate-program.amazon.com/creatorsapi/docs/en-us/onboarding/register-for-creators-api
- https://affiliate-program.amazon.com/creatorsapi/docs/en-us/get-started/using-curl
- https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/common-request-headers-and-parameters
- https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/understanding-versions
- https://affiliate-program.amazon.com/creatorsapi/docs/en-us/api-reference/operations/get-items
- https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/best-programming-practices
- https://affiliate-program.amazon.com/creatorsapi/docs/en-us/concepts/api-rates
- https://affiliate-program.amazon.com/creatorsapi/docs/en-us/troubleshooting/error-codes-and-messages
- https://affiliate-program.amazon.com/help/operating/policies (Associates Program IP License)
