"""Net Dost advisor tests — realistic usage profiles + honesty rules.

Run:  python3 -m unittest test_advisor -v     (or: pytest test_advisor.py)
"""

import unittest

from advisor import UsageProfile, load_verified_bundles, recommend

BUNDLES = load_verified_bundles()


def names(results):
    return [(r.network, r.name) for r in results]


class TestDataset(unittest.TestCase):
    def test_verified_dataset_shape(self):
        self.assertEqual(len(BUNDLES), 42)
        counts = {}
        for b in BUNDLES:
            counts[b["network"]] = counts.get(b["network"], 0) + 1
        self.assertEqual(counts, {"Jazz": 6, "Zong": 22, "Ufone": 14})
        for b in BUNDLES:
            self.assertEqual(b["last_verified"], "2026-11-29")
            self.assertTrue(b["source_url"].startswith("http"))


class TestProfiles(unittest.TestCase):
    def test_light_social_user(self):
        # ~5 GB, light calls, budget Rs 1,500/month.
        profile = UsageProfile(data_gb=5, onnet_minutes=300, offnet_minutes=50,
                               sms=200, max_budget_pkr=1500)
        results = recommend(profile, BUNDLES)
        self.assertTrue(results)
        top = results[0]
        self.assertEqual((top.network, top.name), ("Ufone", "Super Card Max"))
        self.assertEqual(top.monthly_cost_pkr, 1399)
        # Every returned option must respect the budget.
        self.assertTrue(all(r.monthly_cost_pkr <= 1500 for r in results))

    def test_heavy_video_user(self):
        # ~80 GB/month, moderate calls, budget Rs 3,000.
        profile = UsageProfile(data_gb=80, onnet_minutes=1000,
                               offnet_minutes=200, sms=500, max_budget_pkr=3000)
        results = recommend(profile, BUNDLES)
        self.assertTrue(results)
        top = results[0]
        self.assertEqual((top.network, top.name), ("Ufone", "Monthly Prime Offer"))
        self.assertEqual(top.monthly_cost_pkr, 2400)
        self.assertGreaterEqual(top.monthly_data_gb, 80)

    def test_calls_heavy_user(self):
        # Small data, very heavy calling incl. off-net, budget Rs 2,500.
        profile = UsageProfile(data_gb=2, onnet_minutes=5000,
                               offnet_minutes=800, sms=1000, max_budget_pkr=2500)
        results = recommend(profile, BUNDLES)
        self.assertTrue(results)
        top = results[0]
        self.assertEqual((top.network, top.name), ("Ufone", "Super Card Gold"))
        self.assertEqual(top.monthly_cost_pkr, 1700)
        # Saving is measured against the most expensive matching option
        # (Ufone Monthly Grand Offer at Rs 2,500 in this profile).
        self.assertEqual(top.saving_vs_most_expensive_pkr, 800)
        self.assertEqual(results[-1].saving_vs_most_expensive_pkr, 0)

    def test_budget_student(self):
        # 10 GB + light calls; first with a workable budget, then a strict one.
        profile = UsageProfile(data_gb=10, onnet_minutes=500, offnet_minutes=30,
                               sms=100, max_budget_pkr=1500)
        results = recommend(profile, BUNDLES)
        self.assertTrue(results)
        self.assertEqual((results[0].network, results[0].name),
                         ("Ufone", "Super Card Max"))
        self.assertEqual(results[0].monthly_cost_pkr, 1399)

        strict = UsageProfile(data_gb=10, onnet_minutes=500, offnet_minutes=30,
                              sms=100, max_budget_pkr=700)
        # Honest empty result: no verified bundle covers this for Rs 700/month.
        self.assertEqual(recommend(strict, BUNDLES), [])


class TestHonestyRules(unittest.TestCase):
    def test_weekly_bundle_is_costed_per_month_not_per_week(self):
        # A weekly bundle must be bought 5x to cover 30 days; its sticker
        # price must never be compared directly to a monthly need.
        profile = UsageProfile(data_gb=25, onnet_minutes=3000,
                               offnet_minutes=400, sms=3000)
        results = recommend(profile, BUNDLES)
        power_max = next(r for r in results if r.name == "Weekly Power Max")
        self.assertEqual(power_max.purchases_per_month, 5)
        self.assertEqual(power_max.monthly_cost_pkr, 600 * 5)
        self.assertEqual(power_max.coverage_days, 35)
        for r in results:
            if r.bundle["validity_days"] < 30:
                self.assertGreater(r.monthly_cost_pkr, r.bundle["price_pkr"])

    def test_telenor_never_recommended(self):
        # Telenor data is UNVERIFIED (separate file) — the advisor must
        # return nothing for Telenor rather than invent a recommendation.
        profile = UsageProfile(data_gb=5, onnet_minutes=500, network="Telenor")
        self.assertEqual(recommend(profile, BUNDLES), [])
        any_network = recommend(UsageProfile(data_gb=5, onnet_minutes=500), BUNDLES)
        self.assertNotIn("Telenor", {r.network for r in any_network})

    def test_regional_offer_needs_matching_region(self):
        base = dict(data_gb=3, onnet_minutes=1000, offnet_minutes=30, sms=1000)
        in_sukkur = recommend(UsageProfile(region="Sukkur", **base), BUNDLES)
        self.assertEqual((in_sukkur[0].network, in_sukkur[0].name),
                         ("Jazz", "South Bemisaal Offer"))
        self.assertEqual(in_sukkur[0].monthly_cost_pkr, 209 * 5)

        no_region = recommend(UsageProfile(**base), BUNDLES)
        self.assertNotIn(("Jazz", "South Bemisaal Offer"), names(no_region))
        self.assertEqual((no_region[0].network, no_region[0].name),
                         ("Ufone", "Super Card Max"))

    def test_night_only_data_does_not_count_by_default(self):
        profile = UsageProfile(data_gb=50, network="Zong")
        default = recommend(profile, BUNDLES)
        self.assertNotIn(("Zong", "Weekly Mega Data Offer"), names(default))
        opted_in = recommend(
            UsageProfile(data_gb=50, network="Zong", accept_restricted_data=True),
            BUNDLES,
        )
        self.assertEqual((opted_in[0].network, opted_in[0].name),
                         ("Zong", "Weekly Mega Data Offer"))
        self.assertEqual(opted_in[0].monthly_cost_pkr, 370 * 5)

    def test_unlimited_and_shared_pool_minutes(self):
        # Zong Monthly Super Card: unlimited on-net + unlimited SMS, 300 off-net.
        profile = UsageProfile(data_gb=10, onnet_minutes=99999,
                               offnet_minutes=300, sms=99999, network="Zong")
        results = recommend(profile, BUNDLES)
        self.assertIn(("Zong", "Monthly Super Card"), names(results))
        # One minute over the off-net allowance and it must drop out.
        over = UsageProfile(data_gb=10, onnet_minutes=99999,
                            offnet_minutes=301, sms=99999, network="Zong")
        self.assertNotIn(("Zong", "Monthly Super Card"),
                         names(recommend(over, BUNDLES)))
        # Shared pool: Jazz Haftawar has 120 all-network minutes weekly ->
        # 600/month combined; 400 on-net + 300 off-net = 700 must NOT fit.
        shared = UsageProfile(data_gb=6, onnet_minutes=400, offnet_minutes=300,
                              region="Peshawar", network="Jazz")
        self.assertNotIn("Peshawar Chakwal Abbottabad Haftawar Offer",
                         [r.name for r in recommend(shared, BUNDLES)])


if __name__ == "__main__":
    unittest.main()
