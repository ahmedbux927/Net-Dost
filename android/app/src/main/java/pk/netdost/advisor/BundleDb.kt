package pk.netdost.advisor

import android.content.Context
import org.json.JSONObject
import kotlin.math.ceil

/**
 * Kotlin port of the Net Dost advisor logic (see ../../advisor.py).
 * Same honesty rules:
 *  - only the VERIFIED dataset (assets/bundles.json) is loaded;
 *  - a bundle is bought ceil(30 / validity) times to cover a 30-day month,
 *    and its resources scale by the same factor — a weekly sticker price is
 *    never compared directly against a monthly need;
 *  - app-only / night-only data counts only via its anytime portion;
 *  - regional offers are skipped in the MVP (no region question yet);
 *  - unlimited minutes/SMS honoured; shared minute pools checked combined.
 */
data class Bundle(
    val network: String,
    val name: String,
    val pricePkr: Int?,
    val dataGb: Double?,
    val dataAnytimeGb: Double?,
    val onnetMinutes: Int?,
    val offnetMinutes: Int?,
    val onnetUnlimited: Boolean,
    val sms: Int?,
    val smsUnlimited: Boolean,
    val validityDays: Int?,
    val minutesSharedPool: Boolean,
    val regional: Boolean
)

data class Recommendation(
    val bundle: Bundle,
    val purchasesPerMonth: Int,
    val monthlyCostPkr: Int,
    val monthlyDataGb: Double,
    val savingVsMostExpensivePkr: Int
)

object BundleDb {

    fun loadVerified(context: Context): List<Bundle> {
        val text = context.assets.open("bundles.json").bufferedReader().use { it.readText() }
        val root = JSONObject(text)
        check(root.getJSONObject("meta").getString("verification_status") == "verified") {
            "Refusing to load a dataset that is not marked verified."
        }
        val arr = root.getJSONArray("bundles")
        val out = ArrayList<Bundle>(arr.length())
        for (i in 0 until arr.length()) {
            val o = arr.getJSONObject(i)
            out.add(
                Bundle(
                    network = o.getString("network"),
                    name = o.getString("name"),
                    pricePkr = if (o.isNull("price_pkr")) null else o.getInt("price_pkr"),
                    dataGb = if (o.isNull("data_gb")) null else o.getDouble("data_gb"),
                    dataAnytimeGb = if (o.isNull("data_anytime_gb")) null else o.getDouble("data_anytime_gb"),
                    onnetMinutes = if (o.isNull("onnet_minutes")) null else o.getInt("onnet_minutes"),
                    offnetMinutes = if (o.isNull("offnet_minutes")) null else o.getInt("offnet_minutes"),
                    onnetUnlimited = o.optBoolean("onnet_unlimited", false),
                    sms = if (o.isNull("sms")) null else o.getInt("sms"),
                    smsUnlimited = o.optBoolean("sms_unlimited", false),
                    validityDays = if (o.isNull("validity_days")) null else o.getInt("validity_days"),
                    minutesSharedPool = o.optBoolean("minutes_shared_pool", false),
                    regional = o.optBoolean("regional", false)
                )
            )
        }
        return out
    }

    /**
     * @param dataGbNeeded general data needed per month
     * @param callMinutesNeeded total call minutes needed per month; matched
     *        against on-net + off-net combined capacity (simplification for
     *        the MVP's single "minutes" question — the Python engine splits
     *        on-net/off-net when the profile provides both)
     * @param network null = any verified network
     */
    fun recommend(
        bundles: List<Bundle>,
        dataGbNeeded: Double,
        callMinutesNeeded: Int,
        maxBudgetPkr: Int?,
        network: String?
    ): List<Recommendation> {
        val matches = ArrayList<Recommendation>()
        for (b in bundles) {
            val price = b.pricePkr ?: continue
            val validity = b.validityDays ?: continue
            if (b.regional) continue
            if (network != null && !b.network.equals(network, ignoreCase = true)) continue

            val purchases = ceil(30.0 / validity).toInt()
            val monthlyCost = price * purchases
            if (maxBudgetPkr != null && monthlyCost > maxBudgetPkr) continue

            // Usable general data per purchase: anytime portion when the
            // volume is partly restricted, 0 when fully app/night restricted.
            val usablePerPurchase = when {
                b.dataGb == null -> null
                b.dataAnytimeGb != null -> b.dataAnytimeGb
                else -> b.dataGb
            }
            if (dataGbNeeded > 0) {
                if (usablePerPurchase == null || usablePerPurchase * purchases < dataGbNeeded) continue
            }

            val onnet = if (b.onnetUnlimited) Int.MAX_VALUE else (b.onnetMinutes ?: 0)
            val offnet = b.offnetMinutes ?: 0
            val minutesOk = if (b.minutesSharedPool) {
                minOf(onnet, offnet).toLong() * purchases >= callMinutesNeeded
            } else {
                (onnet.toLong() + offnet.toLong()) * purchases >= callMinutesNeeded
            }
            if (!minutesOk) continue

            matches.add(
                Recommendation(
                    bundle = b,
                    purchasesPerMonth = purchases,
                    monthlyCostPkr = monthlyCost,
                    monthlyDataGb = (usablePerPurchase ?: 0.0) * purchases,
                    savingVsMostExpensivePkr = 0
                )
            )
        }
        matches.sortBy { it.monthlyCostPkr }
        if (matches.isNotEmpty()) {
            val mostExpensive = matches.last().monthlyCostPkr
            return matches.map {
                it.copy(savingVsMostExpensivePkr = mostExpensive - it.monthlyCostPkr)
            }
        }
        return matches
    }
}
