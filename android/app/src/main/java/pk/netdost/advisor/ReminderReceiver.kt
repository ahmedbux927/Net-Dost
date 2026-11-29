package pk.netdost.advisor

import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build
import androidx.core.app.NotificationCompat

class ReminderReceiver : BroadcastReceiver() {

    override fun onReceive(context: Context, intent: Intent) {
        val bundleName = intent.getStringExtra(EXTRA_BUNDLE_NAME) ?: "Aap ka bundle"

        val manager =
            context.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val channel = NotificationChannel(
                CHANNEL_ID, "Bundle expiry reminders", NotificationManager.IMPORTANCE_HIGH
            )
            manager.createNotificationChannel(channel)
        }

        val openApp = PendingIntent.getActivity(
            context, 0,
            Intent(context, MainActivity::class.java),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )

        // Roman Urdu warning text — Net Dost's approved product language
        // for its public Pakistani users.
        val notification = NotificationCompat.Builder(context, CHANNEL_ID)
            .setSmallIcon(android.R.drawable.ic_dialog_alert)
            .setContentTitle("Net Dost — Bundle khatam hone wala hai!")
            .setContentText(
                "Khayal rakhein! Aap ka $bundleName kal khatam ho raha hai. " +
                    "Waqt par naya bundle lagayein taake balance base rate par zaya na ho."
            )
            .setStyle(
                NotificationCompat.BigTextStyle().bigText(
                    "Khayal rakhein! Aap ka $bundleName kal khatam ho raha hai. " +
                        "Waqt par naya bundle lagayein taake balance base rate par zaya na ho. " +
                        "Net Dost kholein aur apne istemal ke hisab se sab se sasta package dekhein."
                )
            )
            .setContentIntent(openApp)
            .setAutoCancel(true)
            .build()

        manager.notify(1001, notification)
    }

    companion object {
        const val EXTRA_BUNDLE_NAME = "bundle_name"
        private const val CHANNEL_ID = "bundle_expiry"
    }
}
