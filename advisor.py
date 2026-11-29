"""Net Dost — package advisor engine.

Given a monthly usage profile, find the cheapest VERIFIED bundle(s) that
cover it, ranked by true monthly cost, with the saving versus the most
expensive matching option.

Honesty rules baked in (from NET-DOST-RESEARCH-AND-PLAN.md):
  * Only data/bundles_verified.json is ever loaded. Telenor's third-party
    data lives in a separate UNVERIFIED file and is never recommended.
  * Validity is costed honestly: a bundle is bought
    ceil(30 / validity_days) times to cover a 30-day month, and its
    resources scale by the same factor. A 7-day bundle's price is NEVER
    compared directly against a monthly need. Every result states its
    purchase count and coverage days.
  * Restricted data (app-only / night-only GB) does not count toward a
    general data need unless the profile opts in. Partially restricted
    bundles count only their anytime portion.
  * Regional offers are recommended only when the profile's region matches.
  * Unlimited minutes/SMS are honoured; shared all-network minute pools are
    checked against on-net + off-net need combined.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "bundles_verified.json"
DAYS_IN_MONTH = 30
INF = float("inf")


@dataclass
class UsageProfile:
    """What a user needs per 30-day month."""

    data_gb: float = 0.0            # general-purpose data needed
    onnet_minutes: int = 0          # calls to the same network
    offnet_minutes: int = 0         # calls to other networks
    sms: int = 0
    max_budget_pkr: int | None = None   # monthly budget cap; None = no cap
    network: str | None = None          # "Jazz" / "Zong" / "Ufone"; None = any
    region: str | None = None           # e.g. "Sukkur" — unlocks regional offers
    accept_restricted_data: bool = False  # count app-only / night-only GB too


@dataclass
class Recommendation:
    bundle: dict
    purchases_per_month: int        # how many times the bundle is bought
    monthly_cost_pkr: int           # price * purchases_per_month
    coverage_days: int              # validity_days * purchases_per_month
    monthly_data_gb: float          # usable general data across the month
    monthly_onnet_minutes: float
    monthly_offnet_minutes: float
    monthly_sms: float
    saving_vs_most_expensive_pkr: int = 0   # filled in after ranking

    @property
    def network(self) -> str:
        return self.bundle["network"]

    @property
    def name(self) -> str:
        return self.bundle["name"]

    def explain_ur(self) -> str:
        """One-line Roman Urdu explanation, as the app will show it."""
        b = self.bundle
        validity_note = ""
        if self.purchases_per_month > 1:
            validity_note = (
                f" Ye {b['validity_days']} din wala bundle hai, is liye mahine "
                f"bhar ke liye {self.purchases_per_month} dafa lena parega "
                f"(kul Rs {self.monthly_cost_pkr})."
            )
        return (
            f"Aap ke istemal ke hisab se sab se sasta sahi package "
            f"{b['network']} {b['name']} hai — Rs {b['price_pkr']} ka bundle, "
            f"mahine ka kul kharcha Rs {self.monthly_cost_pkr}."
            f"{validity_note} Is mein aap ko mahine bhar "
            f"{_fmt_num(self.monthly_data_gb)} GB data milega."
        )


def _fmt_num(x: float) -> str:
    if x == INF:
        return "unlimited"
    return str(int(x)) if float(x).is_integer() else str(x)


def load_verified_bundles(path: Path | str = DATA_FILE) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    assert data["meta"]["verification_status"] == "verified", (
        "Refusing to load a dataset that is not marked verified."
    )
    return data["bundles"]


def _usable_data_gb(bundle: dict, profile: UsageProfile) -> float | None:
    """General-purpose data this bundle provides per purchase.

    Returns None when the volume is unknown (cannot be matched honestly).
    """
    total = bundle.get("data_gb")
    if total is None:
        return None
    restriction = bundle.get("data_restriction")
    if restriction in ("app_only", "night_only"):
        if profile.accept_restricted_data:
            return total
        return bundle.get("data_anytime_gb", 0) or 0
    if bundle.get("data_anytime_gb") is not None:
        # Partially restricted: only the anytime portion counts by default.
        if profile.accept_restricted_data:
            return total
        return bundle["data_anytime_gb"]
    return total


def _minutes(bundle: dict, key: str, unlimited_key: str) -> float:
    if bundle.get(unlimited_key):
        return INF
    value = bundle.get(key)
    return INF if value is None and bundle.get(unlimited_key) else (value or 0)


def _region_matches(bundle: dict, profile: UsageProfile) -> bool:
    if not bundle.get("regional"):
        return True
    if not profile.region:
        return False
    region = profile.region.strip().lower()
    return any(kw in region or region in kw for kw in bundle.get("region_keywords", []))


def evaluate_bundle(bundle: dict, profile: UsageProfile) -> Recommendation | None:
    """Return a Recommendation if this bundle covers the profile, else None."""
    price = bundle.get("price_pkr")
    validity = bundle.get("validity_days")
    if price is None or not validity:
        return None  # user-configured / unknown validity — cannot be ranked
    if profile.network and bundle["network"].lower() != profile.network.lower():
        return None
    if not _region_matches(bundle, profile):
        return None

    purchases = math.ceil(DAYS_IN_MONTH / validity)
    monthly_cost = price * purchases
    if profile.max_budget_pkr is not None and monthly_cost > profile.max_budget_pkr:
        return None

    usable = _usable_data_gb(bundle, profile)
    if profile.data_gb > 0 and (usable is None or usable * purchases < profile.data_gb):
        return None

    onnet = _minutes(bundle, "onnet_minutes", "onnet_unlimited")
    offnet = _minutes(bundle, "offnet_minutes", "offnet_unlimited")
    if bundle.get("minutes_shared_pool"):
        # One shared pool: combined need must fit the pool.
        pool = min(onnet, offnet) * purchases
        if profile.onnet_minutes + profile.offnet_minutes > pool:
            return None
        monthly_onnet, monthly_offnet = onnet * purchases, offnet * purchases
    else:
        if onnet * purchases < profile.onnet_minutes:
            return None
        if offnet * purchases < profile.offnet_minutes:
            return None
        monthly_onnet, monthly_offnet = onnet * purchases, offnet * purchases

    sms = INF if bundle.get("sms_unlimited") else (bundle.get("sms") or 0)
    if sms * purchases < profile.sms:
        return None

    return Recommendation(
        bundle=bundle,
        purchases_per_month=purchases,
        monthly_cost_pkr=monthly_cost,
        coverage_days=validity * purchases,
        monthly_data_gb=(usable or 0) * purchases,
        monthly_onnet_minutes=monthly_onnet,
        monthly_offnet_minutes=monthly_offnet,
        monthly_sms=sms * purchases,
    )


def recommend(
    profile: UsageProfile,
    bundles: list[dict] | None = None,
) -> list[Recommendation]:
    """All verified bundles covering the profile, cheapest monthly cost first.

    Each result's saving_vs_most_expensive_pkr is set relative to the most
    expensive matching option (0 for that option itself).
    """
    if bundles is None:
        bundles = load_verified_bundles()
    matches = [
        rec for b in bundles
        if (rec := evaluate_bundle(b, profile)) is not None
    ]
    matches.sort(key=lambda r: (r.monthly_cost_pkr, r.network, r.name))
    if matches:
        most_expensive = matches[-1].monthly_cost_pkr
        for rec in matches:
            rec.saving_vs_most_expensive_pkr = most_expensive - rec.monthly_cost_pkr
    return matches


def cheapest(profile: UsageProfile, bundles: list[dict] | None = None) -> Recommendation | None:
    results = recommend(profile, bundles)
    return results[0] if results else None


if __name__ == "__main__":  # tiny manual demo
    demo = UsageProfile(data_gb=20, onnet_minutes=1000, offnet_minutes=200,
                        sms=500, max_budget_pkr=2500)
    for rec in recommend(demo)[:3]:
        print(f"{rec.network} {rec.name}: Rs {rec.monthly_cost_pkr}/month "
              f"(x{rec.purchases_per_month} purchases, "
              f"saves Rs {rec.saving_vs_most_expensive_pkr} vs most expensive match)")
        print("  ", rec.explain_ur())
