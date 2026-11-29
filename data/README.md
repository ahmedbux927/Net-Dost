# Net Dost — Bundle Database

## Format choice: JSON (not SQLite)

The verified dataset is **42 rows**. At this size JSON is the right tool:

- **Human-auditable:** every price change shows up as a readable diff in version
  control, which matters because the plan's core promise is "prices only ever
  change after an official re-check" — a reviewer must be able to *see* what
  changed.
- **Zero tooling:** Python reads it with the standard library, and the Android
  app ships the exact same file as an asset — one source of truth, no export
  step, no schema migrations.
- **SQLite would earn its place** only when the dataset grows to thousands of
  rows or needs on-device queries; neither is true for v1.

## Files

| File | Contents | Trust level |
|---|---|---|
| `bundles_verified.json` | 42 bundles (Jazz 6, Zong 22, Ufone 14) read from official operator websites on 2026-11-29 | ✅ Verified — the ONLY file the advisor may load |
| `bundles_telenor_UNVERIFIED.json` | 8 Telenor bundles from third-party trackers (chargero.pk / propakistani.pk) | ⛔ UNVERIFIED — never used for recommendations; kept separate so it can never leak into results |

## Fields (per bundle)

`network`, `name`, `price_pkr`, `data_gb`, `onnet_minutes`, `offnet_minutes`,
`sms`, `validity_days`, `source_url`, `last_verified` — plus honesty fields:

- `data_anytime_gb` — when part of the data is time-restricted (e.g. extra GB
  usable 1 AM–9 AM only), only this portion counts toward a general data need.
- `data_restriction` / `data_apps` — `app_only` or `night_only` data never
  counts toward a general data need unless the user opts in.
- `onnet_unlimited` / `sms_unlimited` — `true` where the operator lists
  "Unlimited" (the minute/SMS field is then `null`).
- `minutes_shared_pool` — `true` where on-net and off-net draw from one shared
  all-network pool (value stored in both minute fields).
- `regional` / `region_keywords` — regional offers are only recommended when
  the user's region matches. A wrong-city recommendation is a trust bug.
- `price_pkr: null` — user-configured offers (Jazz Make Your Own Bundle):
  listed for completeness, never ranked by the advisor.
- `data_gb: null` — volume not stated on the official page; the bundle cannot
  be matched against a data need.

Prices are recorded exactly as shown officially: Jazz "Incl. Tax", Zong
"Consumer Price", Ufone "Load" (Ufone terms state prices are tax-inclusive).
On Ufone, "on-net" minutes officially cover Ufone + Telenor + PTCL numbers.

## Update rule

A bundle's price/volumes change in this file **only** after re-reading the
operator's official page, and `last_verified` is updated at the same time.
Third-party tracker data is never copied into the verified file.
