# Net Dost — Pakistan Mobile Package Advisor

**Free for the public. Honest by design.**

Net Dost tells Pakistani mobile users the one thing no operator app tells them plainly: **which Jazz, Zong, Telenor or Ufone bundle is actually the cheapest for *their* usage** — and warns them before their bundle expires.

## Why it exists

Most users buy bundles by habit or by advertisement, not by their real usage. They overpay every month, lose remaining data at expiry without warning, and get misled by "big GB" offers that are night-only or app-only. Net Dost fixes that with verified data and honest maths.

## Honesty principles (the product's identity)

- **Verified data only.** Every recommended bundle comes from the operator's official source, with a visible *last verified* date. Unverified data is never used for recommendations.
- **True monthly cost.** A 7-day bundle is costed as a monthly purchase (× its real purchase count) — never sticker-compared against a monthly bundle.
- **No fake "big data".** Night-only and app-only GB are never counted as general data.
- **No answer is better than a wrong answer.** If nothing fits the budget, Net Dost says so instead of pushing a bad bundle.
- **No pay-to-rank.** Recommendations are ranked by the user's cost saving only.

## Current status — MVP (November 2026)

| Part | Status |
|---|---|
| Verified bundle database | **42 bundles** verified from official sources on 2026-11-29 (Jazz 6, Zong 22, Ufone 14) |
| Telenor | Data currently **unverified** (operator site blocks automated reading) — excluded from recommendations until verified |
| Advisor engine (Python) | Working — **10/10 tests pass**, including honesty-rule tests |
| Android app (Kotlin) | MVP scaffold complete — first compile/device test pending in Android Studio |
| Play Store | Not yet published |

## How the advisor works

Give it a usage profile — monthly data (GB), call minutes, SMS, budget, network — and it returns the cheapest matching verified bundles ranked by true monthly cost, each with its purchase count, coverage days, and the saving versus the most expensive match. Every result carries a plain-language explanation.

## Repository structure

- `data/` — the verified bundle database (JSON) and the separately-marked unverified file
- `advisor.py` / `test_advisor.py` — the recommendation engine and its tests
- `android/` — the Android MVP (Kotlin)
- `NET-DOST-RESEARCH-AND-PLAN.md` — market research, naming check, tariff tables and the product plan

## Roadmap

1. First Android build + real-device test
2. Weekly bundle re-verification cycle
3. Telenor verification route
4. Expiry reminders and usage-based recommendations on-device

## License

Proprietary — © 2026 Ahmed Bux. All rights reserved. See [LICENSE](LICENSE).

---

*Built in Pakistan, for Pakistan's mobile users.*
