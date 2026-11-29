# Net Dost — Android MVP Scaffold

Minimal Kotlin Android app for the Net Dost package advisor.

## What it does
- Asks 4 simple questions: network (spinner), monthly data GB, monthly call
  minutes, monthly budget Rs (optional).
- Loads the **verified** bundle database from `assets/bundles.json` (a copy of
  `../../data/bundles_verified.json` — the exact same file, so the app and the
  Python engine can never disagree).
- Shows the cheapest matching bundle with its true monthly cost (weekly
  bundles costed × purchases needed for 30 days), the saving versus the most
  expensive matching option, and the data-verification date.
- "Expiry reminder" button: schedules an AlarmManager reminder for 9:00 AM on
  the day before the chosen bundle expires (assuming activation today). The
  notification text is Roman Urdu — the approved product language for Net
  Dost's public Pakistani users.

## Deliberate MVP simplifications (honest list)
- The app asks for **total** call minutes and matches them against a bundle's
  combined on-net + off-net capacity. The Python engine (`../../advisor.py`)
  splits on-net/off-net when the profile provides both, and is the reference
  implementation.
- Regional offers are **not** shown in the app yet (no region question);
  they are skipped, never mis-recommended.
- Restricted data (app-only / night-only GB) counts only via its anytime
  portion, same as the Python engine.
- Telenor is absent: its data is unverified, so the app says so instead of
  guessing.
- The reminder uses `setAndAllowWhileIdle` (no exact-alarm permission); under
  Doze it may arrive a few minutes late — acceptable for a 1-day warning.
- No ads, no accounts, no network calls. Nothing is published anywhere.

## Build status — READ THIS
**A Gradle build was NOT run for this scaffold.** The environment it was
authored in has no Java, no Android SDK and no Gradle, so compilation could
not be verified here. The project is complete and structured to open in
Android Studio (Ladybug or newer):

1. Open this `android/` folder in Android Studio.
2. Android Studio will offer to generate the Gradle wrapper
   (`gradle/wrapper/gradle-wrapper.jar` is the one file that cannot be
   authored by hand — `gradle-wrapper.properties` is already in place).
3. Sync (AGP 8.5.2, Kotlin 2.0.20, compileSdk 34, minSdk 26) and Run on a
   device/emulator.

First real-device check should confirm: questions render, a recommendation
appears for a sample profile (e.g. 20 GB / 1000 min / Rs 2000 → Ufone Super
Card Max at Rs 1,399), and the expiry reminder notification fires.
