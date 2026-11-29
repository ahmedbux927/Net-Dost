package pk.netdost.advisor

import android.Manifest
import android.app.AlarmManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.widget.ArrayAdapter
import android.widget.Button
import android.widget.EditText
import android.widget.Spinner
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import java.util.Calendar

class MainActivity : AppCompatActivity() {

    private lateinit var bundles: List<Bundle>
    private var currentRecommendation: Recommendation? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        bundles = BundleDb.loadVerified(this)

        val spinner = findViewById<Spinner>(R.id.spinnerNetwork)
        spinner.adapter = ArrayAdapter(
            this,
            android.R.layout.simple_spinner_dropdown_item,
            listOf("Sab networks", "Jazz", "Zong", "Ufone")
        )

        val editData = findViewById<EditText>(R.id.editDataGb)
        val editMinutes = findViewById<EditText>(R.id.editMinutes)
        val editBudget = findViewById<EditText>(R.id.editBudget)
        val textResult = findViewById<TextView>(R.id.textResult)
        val buttonReminder = findViewById<Button>(R.id.buttonReminder)

        findViewById<Button>(R.id.buttonRecommend).setOnClickListener {
            val dataGb = editData.text.toString().toDoubleOrNull() ?: 0.0
            val minutes = editMinutes.text.toString().toIntOrNull() ?: 0
            val budget = editBudget.text.toString().toIntOrNull()
            val network = spinner.selectedItem.toString()
                .takeIf { it != "Sab networks" }

            val results = BundleDb.recommend(bundles, dataGb, minutes, budget, network)
            if (results.isEmpty()) {
                currentRecommendation = null
                buttonReminder.isEnabled = false
                textResult.text =
                    "Is budget aur istemal par koi verified bundle nahi mila. " +
                    "Budget barha kar ya data kam kar ke dobara koshish karein. " +
                    "(Telenor ke bundles abhi verify nahi hue, is liye woh nahi dikhaye jate.)"
                return@setOnClickListener
            }

            val top = results.first()
            currentRecommendation = top
            buttonReminder.isEnabled = true
            val validityNote = if (top.purchasesPerMonth > 1) {
                "\nYe ${top.bundle.validityDays} din wala bundle hai — mahine bhar ke liye " +
                    "${top.purchasesPerMonth} dafa lena parega, kul Rs ${top.monthlyCostPkr}."
            } else {
                "\nYe mahine bhar chalega — kul Rs ${top.monthlyCostPkr}."
            }
            val savingNote = if (top.savingVsMostExpensivePkr > 0) {
                "\nSab se mehenga matching package Rs " +
                    "${top.monthlyCostPkr + top.savingVsMostExpensivePkr} ka tha — " +
                    "aap ke Rs ${top.savingVsMostExpensivePkr} bachein ge."
            } else {
                ""
            }
            textResult.text =
                "Sab se sasta sahi package:\n" +
                    "${top.bundle.network} ${top.bundle.name} — Rs ${top.bundle.pricePkr}" +
                    validityNote + savingNote +
                    "\n\n(Prices official websites se 29 Nov 2026 ko verify ki gayi hain.)"
        }

        buttonReminder.setOnClickListener {
            val rec = currentRecommendation ?: return@setOnClickListener
            scheduleExpiryReminder(rec)
        }

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
            checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) !=
            PackageManager.PERMISSION_GRANTED
        ) {
            ActivityCompat.requestPermissions(
                this, arrayOf(Manifest.permission.POST_NOTIFICATIONS), 1001
            )
        }
    }

    /**
     * Schedules a reminder for 9:00 AM on the day BEFORE the bundle expires,
     * assuming the bundle is activated today. The warning text is Roman Urdu —
     * the approved product language for Net Dost's public users.
     */
    private fun scheduleExpiryReminder(rec: Recommendation) {
        val validity = rec.bundle.validityDays ?: 30
        val trigger = Calendar.getInstance().apply {
            add(Calendar.DAY_OF_YEAR, (validity - 1).coerceAtLeast(0))
            set(Calendar.HOUR_OF_DAY, 9)
            set(Calendar.MINUTE, 0)
            set(Calendar.SECOND, 0)
            if (timeInMillis <= System.currentTimeMillis()) {
                add(Calendar.DAY_OF_YEAR, 1)
            }
        }
        val intent = Intent(this, ReminderReceiver::class.java).apply {
            putExtra(ReminderReceiver.EXTRA_BUNDLE_NAME, "${rec.bundle.network} ${rec.bundle.name}")
        }
        val pending = PendingIntent.getBroadcast(
            this, 42, intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        val alarm = getSystemService(Context.ALARM_SERVICE) as AlarmManager
        // setAndAllowWhileIdle (not setExact) keeps the MVP free of the
        // SCHEDULE_EXACT_ALARM permission; the reminder may arrive a few
        // minutes late under Doze, which is acceptable for a 1-day warning.
        alarm.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, trigger.timeInMillis, pending)
        Toast.makeText(
            this,
            "Reminder lag gaya hai — bundle khatam hone se aik din pehle khabar mil jayegi.",
            Toast.LENGTH_LONG
        ).show()
    }
}
