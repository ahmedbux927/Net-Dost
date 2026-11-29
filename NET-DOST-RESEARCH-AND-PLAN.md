# Net Dost — Research and Draft Plan

**Research date:** 2026-11-29 (Sunday)
**Status:** Research + planning only. No code, no build. Ahmed ne 2026-11-29 ko Net Dost ko sirf **package advisor** wale differentiator par aage barhane ki approval di hai — data-saver wala hissa is plan ka hissa nahi hai, kyun ke woh pehle se market mein hai (DripNet, Net Data Protector, NetMaster waghera).

---

## 1. Naming Verdict — "Net Dost"

### What was checked
- Google Play Store search for the exact name "Net Dost"
- Google/web search for "Net Dost" as a Pakistani app, company ya startup
- One-word form "NetDost" aur netdost.pk domain ki search

### Findings
- **Exact name "Net Dost" ki koi app Play Store par nahi mili.** Koi Pakistani company ya startup bhi is exact naam se nahi mili.
- **Lekin "Dost" lafz Pakistan ki tech duniya mein bohat crowded hai — ye asal risk hai:**
  - **"Dost: The Everything App"** — Pakistani super app (ride, food, grocery, pharmacy, delivery), VOH Technologies (SMC-Private) Ltd, Lahore, founded 2025. Play Store par live hai, is ke "Dost Partner" app bhi hai. Naam bilkul qareeb hai — user confuse ho sakta hai.
  - **Mobilink Microfinance Bank ki "Dost" app** — Jazz ke apne group ka digital banking app. "Dost" banking/fintech space mein bhi occupied hai.
  - **"Internet Dost / Internet Zabardast"** — NRSP + Google ka digital literacy project (2023–2025), 52 districts, 132,951 beneficiaries. Media coverage (Dawn, Geo) mein "Internet Dost" naam pehle se mashhoor hai.
  - **netdost.com** — aik unrelated content/services website pehle se is naam par chal rahi hai (.com domain hamara nahi ho sakta as-is).
  - **NETDOST NEWS** — UK se chhapne wala community newspaper bhi isi naam ka hai.
  - **"Dostt"** — Indian social networking app (alag cheez, lekin Play Store search mein qareeb aata hai).

### Verdict
**Public search ke hisab se exact naam "Net Dost" khaali lagta hai, lekin risk MEDIUM hai** — "Dost" word akela bohat si jagah istemal ho raha hai, khaas tor par aik Pakistani super app aur aik bank app ke sath, is liye user confusion aur Play Store search mein gum ho jane ka khatra hai.

**Saaf note: ye sirf public web/Play search hai — ye legal ya trademark clearance NAHI hai.** Build ya launch se pehle ye checks lazmi hain (is research mein nahi hue):
1. IPO Pakistan trademark database search
2. SECP company name availability (agar company register karni ho)
3. netdost.pk domain ki asal availability registrar se confirm karna

---

## 2. Tariff Research — Prepaid Bundles (checked 2026-11-29)

**Rule jo follow hua:** sirf official sources (operator ki apni website) ka data "verified" likha gaya hai. Jahan official page parha nahi ja saka, wahan data alag "Unverified" section mein hai — usay fact ki tarah istemal na karein.

**Price basis note:** Jazz apni prices "Incl. Tax" likhta hai. Zong "Consumer Price" likhta hai (is ki MBB page par "All prices are inclusive of Taxes" bhi likha hai; recharge par 15% Advance Income Tax aur usage par 19.5% GST ke notes bhi official pages par hain). Ufone "Load" price likhta hai aur is ki terms kehti hain "All prices are inclusive of Taxes." Har table mein price waisa hi likha hai jaisa official page par dikha.

### 2.1 Jazz — Verified from jazz.com.pk (official pages read on 2026-11-29)

| Bundle | Price (Rs, incl. tax as shown) | Data | On-net mins | Off-net mins | SMS | Validity | Code | Source |
|---|---|---|---|---|---|---|---|---|
| Weekly Super Max | 608 | 30 GB | 1,000 Jazz | 150 | 1,000 | 7 days | *506# | jazz.com.pk/prepaid/weekly-super-max |
| South Bemisaal Offer (regional — Sindh/Balochistan cities) | 209 | 3 GB + 10 GB WhatsApp | 1,000 Jazz | 30 | 1,000 | 7 days | *927# | jazz.com.pk/prepaid/south-bemisaal-offer |
| Peshawar Chakwal Abbottabad Haftawar (regional) | 304 | 6 GB | 120 (all network) | incl. in 120 | — | 7 days | *109# | jazz.com.pk/prepaid/peshawar-chakwal-abbottabad-haftawar-offer |
| Peshawar Nowshera Kohat Plus (regional) | 391 | 12 GB | 1,000 Jazz | 120 | — | 7 days | *4466# | jazz.com.pk/prepaid/peshawar-nowshera-and-kohat-plus-offer |
| Attock Taxila Offer (regional) | 347 | 10 GB | 500 Jazz | 50 | — | 7 days | *598# | jazz.com.pk/prepaid/attock-taxila-offer |
| Make Your Own Bundle | User khud banata hai — price selection ke baad | Any value | Any value (Jazz) | Any value | Any value | 1 / 7 / 30 days | *303# | jazz.com.pk/prepaid/make-your-own-bundle |

**Jazz verified count: 6 offers** (in mein 4 regional hain — ye is liye bhi zaroori hai ke Net Dost ko regional offers ka bhi khayal rakhna hoga, sirf nationwide ka nahi).

### 2.2 Jazz — Corroborated by third-party trackers, NOT directly read on jazz.com.pk

Ye bundles kai independent trackers (csinfo.pk, sekho.com.pk, janopk.com, urduinbox.com — sab ne Nov 2026 mein "checked against jazz.com.pk" likha hai) par aik jaise milte hain, lekin is research mein in ke official Jazz pages direct nahi parhe ja sake, is liye ye **unverified** hain:

| Bundle | Price (Rs, incl. tax per trackers) | Data | On-net | Off-net | SMS | Validity | Code |
|---|---|---|---|---|---|---|---|
| Weekly Super Plus | 521 | 10 GB | 1,000 | 120 | 1,000 | 7 days | *505# |
| Weekly Freedom | 652 | 50 GB | 1,000 | 300 | 1,000 | 7 days | *737# (kuch trackers *711# bhi likhte hain) |
| Weekly X Plus | 695 | 100 GB | 2,000 | 600 | 2,000 | 7 days | *852# |
| 3 Day Max Offer | 103 | 1 GB | 1,000 | 10 | 1,000 | 3 days | *631# |
| Monthly YouTube & Social | 608 | 10 GB (YouTube/FB/WhatsApp) | 300 | 50 | 300 | 30 days | *620# |
| Monthly Max | 1,913 | 50 GB | 3,000 | 500 | 3,000 | 30 days | *708# |
| Monthly Freedom | 2,608 | 100 GB | 3,000 | 750 | 3,000 | 30 days | *733# |
| Monthly X Plus | 2,695 | 200 GB | 5,000 | 1,500 | 5,000 | 30 days | *872# |
| Monthly GupShup Basic (voice only) | 565 | — | 1,000 | — | 1,000 | 30 days | *713# |
| New Monthly GupShup (voice only) | 868 | — | 2,000 | 100 | 2,000 | 30 days | *716# |

### 2.3 Zong — Verified from zong.com.pk (official online shop pages read on 2026-11-29)

Source: https://www.zong.com.pk/onlineshop/hot-bundles aur https://www.zong.com.pk/onlineshop/hybrid — prices "Consumer Price" jaisa ke page par likha hai.

| Bundle | Price (Rs, Consumer Price) | Data | On-net mins | Off-net mins | SMS | Validity |
|---|---|---|---|---|---|---|
| Weekly Social Offer | 350 | 5 GB | 500 Zong | 20 | 200 | 7 days |
| Weekly AIO | 400 | 4 GB | 5,000 Zong | 60 | — | 7 days |
| Weekly HLO | 600 | 15 GB | 5,000 Zong | 100 | 5,000 | 7 days |
| Weekly Pro | 670 | 40 GB | 5,000 Zong | 250 | 5,000 | 7 days |
| Weekly Pro Plus | 730 | 60 GB | 6,000 Zong | 600 | 6,000 | 7 days |
| Weekly Mega Data Offer | 370 | 100 GB (1 AM – 9 AM) | — | — | — | 7 days |
| Monthly Super Card | 1,700 | 10 GB | Unlimited Zong | 300 | Unlimited | 30 days |
| Monthly Supreme | 2,000 | 30 GB | 5,000 Zong | 600 | 5,000 | 30 days |
| Monthly Pro | 2,300 | 50 GB | 10,000 Zong | 600 | 10,000 | 30 days |
| Monthly Digital Max Basic | 2,600 | 100 GB | 10,000 Zong | 1,000 | 10,000 | 30 days |
| My5 | 6,000 | 200 GB | 20,000 Zong | 2,000 | 20,000 | 30 days |
| Maheena Bhar Mouj | 800 | — (data listed nahi) | 3,000 (all net) | incl. | 3,000 | 30 days |
| Daily Social Offer | 69 | 2 GB (TikTok/YouTube/FB/WhatsApp/IMO) | — | — | — | 1 day |
| Weekly Video | 330 | 8 GB (YouTube + TikTok) | — | — | — | 7 days |
| Weekly TikTok Offer | 280 | 5 GB (TikTok) | — | — | — | 7 days |
| Monthly WhatsApp | 280 | 4 GB (WhatsApp) | — | — | — | 30 days |
| Monthly Social Mini | 380 | 6 GB (Facebook + WhatsApp) | — | — | — | 30 days |
| IMO Offer | 280 | 2.5 GB (IMO) | — | — | — | 30 days |
| Monthly WhatsApp Plus | 430 | WhatsApp (volume page par wazeh nahi) | — | — | — | 30 days |
| Monthly 5GB | 850 | 5 GB | — | — | — | 30 days |
| Monthly 20GB | 1,250 | 20 GB (incl. 10 GB 1–9 AM) | — | — | — | 30 days |
| Monthly Max 40GB | 1,450 | 40 GB (incl. 20 GB 1–9 AM) | — | — | — | 30 days |

**Zong verified count: 22 offers.**

### 2.4 Ufone — Verified from ufone.com (official pages read on 2026-11-29)

Sources: https://www.ufone.com/internet-offers/ aur https://www.ufone.com/all-in-one-offers/ — prices "Load" jaisa ke page par likha hai; Ufone ki terms: "All prices are inclusive of Taxes." Note: Ufone par "on-net" ka matlab **Ufone + Telenor + PTCL** minutes hai (PTCL group merger ke baad).

| Bundle | Price (Rs, Load) | Data | On-net mins (Ufone/Telenor/PTCL) | Off-net mins | SMS | Validity | Code |
|---|---|---|---|---|---|---|---|
| Weekly Power Lite | 380 | 3 GB | 1,000 | 150 | 1,000 | 7 days | *7777# menu |
| Weekly Power Pro | 500 | 15 GB | 5,000 | 300 | — | 7 days | *7777# menu |
| Weekly Power Max | 600 | 25 GB | 3,000 | 450 | 3,000 | 7 days | *7777*5# |
| Weekly Power Prime | 630 | 50 GB | 5,000 | 500 | 5,000 | 7 days | *7777# |
| Weekly Power Grand | 700 | 100 GB | 10,000 | 1,200 | 7,000 | 7 days | *7777# menu |
| Weekly all-in-one (name page par wazeh nahi) | 750 | 150 GB (100 GB generic + 50 GB social) | 10,000 | 1,500 | 10,000 | 7 days | — |
| Mahanna Awaaz | 750 | — | 4,000 | 400 | — | 30 days | *510# |
| Super Card Basic | 1,700 | 5 GB | 2,000 | 250 | 2,000 | 30 days | — |
| Super Card Gold (Super Card recharge Rs 1,700 par) | 1,700 | 60 GB | 10,500 | 1,200 | 10,000 | 30 days | Super Card recharge |
| Super Card Lite | 1,800 | 10 GB | 2,000 | 200 | 2,000 | 30 days | — |
| Super Card Max (Super Card recharge Rs 1,399 par) | 1,399 | 20 GB | 5,500 | 700 | 5,000 | 30 days | Super Card recharge |
| Super Card Premium | 2,200 | 50 GB | 6,000 | 700 | 6,000 | 30 days | *9111# |
| Monthly Prime Offer | 2,400 | 100 GB | 10,000 | 1,000 | 10,000 | 30 days | *900# |
| Monthly Grand Offer | 2,500 | 200 GB | 20,000 | 2,000 | 20,000 | 30 days | *9080# |

**Ufone verified count: 14 offers.**

### 2.5 Telenor — Official page NOT readable (0 verified)

**Imandari se:** telenor.com.pk is research mein parha nahi ja saka. Kai independent sources (chargero.pk waghera) khud likhte hain ke "Telenor's website blocks automated checks." Sirf aik official cheez mili: Telenor ka **Make Your Own Bundle (MYOB)** tool page (telenor.com.pk/myob-ep-mini-app) — jahan user validity (7/30 days), internet MBs, Telenor minutes, all-network minutes aur SMS khud select karta hai. Fixed bundle table official site se verify nahi ho saki.

Neeche wala data **third-party hai, UNVERIFIED** (source: chargero.pk, last checked 13 Nov 2026 un ke mutabiq; propakistani.pk se bhi cross-match hota hai). Net Dost ke liye isay sirf ishara samjhein, fact nahi:

| Bundle (UNVERIFIED) | Price (Rs, load) | Data | On-net | Off-net | SMS | Validity |
|---|---|---|---|---|---|---|
| Weekly EasyCard | 200 | 500 MB | 1,500 Telenor | 50 | 2,000 | 7 days |
| Weekly EasyCard Max | 287 | 3 GB | 2,500 Telenor | 125 | 2,500 | 7 days |
| Weekly AIO | 409 | 8 GB | 3,000 Telenor | 180 | 3,000 | 7 days |
| Weekly Prime Offer | 539 | 100 GB | Unlimited Telenor | 600 | 15,000 | 7 days |
| Monthly EasyCard | 1,217 | 5 GB | 5,000 Telenor | 400 | 2,500 | 30 days |
| Monthly Super Plus | 1,304 | 30 GB | 500 Telenor | 100 | — | 30 days |
| Monthly Extreme Offer | 1,391 | 15 GB | 7,500 Telenor | 600 | 5,000 | 30 days |
| Monthly YouTube & Social | 434 | 10 GB (app data) | 400 Telenor | 80 | — | 30 days |

**Verified totals (official sources se): Jazz 6 + Zong 22 + Ufone 14 + Telenor 0 = 42 bundles.**

---

## 3. Draft Concept Plan

### 3.1 Problem
Pakistan ke sheher/qasba ke mobile users har mahine load karte hain lekin unhein nahi pata ke un ke asal istemal ke hisab se sab se sasta package kaun sa hai. Har network ke darjanon bundles hain — weekly, monthly, regional, social-only, raat-wale GB — aur prices tax ke sath badalte rehte hain. Nateeja: log mehenga ya ghalat bundle le lete hain, ya bundle khatam hone ke baad base rate (masalan Jazz par Rs 5/MB) par balance zaya hota hai. Koi maujooda app ye kaam nahi karti ke **user ke asal usage ko dekh kar sab se sasta sahi package** bataye.

### 3.2 Solution
Net Dost — aik free Android app jo:
1. User ka network pehchane aur us ka usage profile le (kitne GB, kitni calls on-net/off-net, kitne din ke liye chahiye — Android usage stats se auto + manual confirm).
2. Us profile par chaaron networks ke maujooda verified bundles chala kar **sab se sasta package** recommend kare, wajah ke sath Roman Urdu mein: "Aap mahine mein ~20 GB use karte hain — aap ke liye Zong Monthly Supreme (30 GB, Rs 2,000) sab se sasta parega."
3. **Bundle expiry warning:** user apna active bundle register kare, aur expiry se 1 din pehle Roman Urdu mein alert aaye — taake base-rate par paisa zaya na ho aur waqt par sahi bundle dobara lage.

### 3.3 The Differentiator (jo naya hai)
- Data-saver apps (DripNet, Net Data Protector, NetMaster) sirf data rokna/batana karti hain — **koi bhi usage-based sab-se-sasta-package recommendation nahi deti, aur koi bhi Jazz/Zong/Telenor/Ufone ke bundles compare nahi karti.**
- Operators ki apni apps (Jazz World/SIMOSA, My Zong, My Telenor, U ptcl) sirf **apne** network ke bundles dikhati hain — cross-network sasta option kabhi nahi batati.
- Net Dost ka core: **usage → sab se sasta sahi bundle, chaaron networks, Roman Urdu mein, expiry warning ke sath.** Yehi aik cheez hai jo isay naya banati hai. Is ke ilawa koi feature "naya" keh kar pitch nahi hoga.

### 3.4 Key Risk — Prices live aur accurate kaise rahein ge
Ye is poore project ka sab se bara risk hai, aur is research ne usay aankhon se dikha diya hai:
- **Operators prices aur bundles aksar badalte hain** — is aik research mein hi trackers ke darmiyan purani/new prices ke farq mile (masalan Weekly Freedom ka code *711# vs *737#, Monthly YouTube & Social Rs 565 vs 608).
- **Koi official public API nahi hai** chaaron operators ki taraf se jo bundle prices de.
- **Telenor ki website automated reading ko block karti hai** — scraping har network par reliable nahi hoga.
- Ghalat price batana = user ka nuqsan + trust khatam. Aik ghalat recommendation poori app ki saakh khatam kar sakti hai.

**Mitigation plan (planning mein lazmi shamil ho):**
1. **Single source of truth:** bundles ka aik apna database jo sirf official pages se update ho — kabhi blogs se auto-copy nahi.
2. **Har bundle ke sath "last verified" date** app mein dikhe, taake user ko pata ho data kitna purana hai.
3. **Scheduled re-verification:** haftawar schedule par official pages dobara check hon; jo bundle verify na ho sake us par "confirm karein" ka label lage, chhupaya na jaye.
4. **Telenor ke liye manual route:** jab tak official automated read mumkin nahi, Telenor data manual verification se aaye ga aur app mein wazeh "last manually verified" date ke sath hoga.
5. **User report button:** "Price ghalat hai" report se crowd-correction queue bane, lekin change sirf official re-check ke baad lage.
6. **Regional offers alag handle hon:** Jazz ke regional bundles (Bemisaal, Haftawar waghera) city ke hisab se dikhen — ghalat sheher ke user ko regional offer recommend na ho.

### 3.5 Earning Model (free for the public)
Ahmed ke standing usool ke mutabiq: **public ke liye free, kamai doosri taraf se.**
- **Ads:** halki, ghair-mudakhlat (non-intrusive) ads — recommendation screen par kabhi nahi, taake trust na toote.
- **Commissions/affiliate:** aage chal kar load/easyload ya SIM/port-in partners se commission — sirf tab jab transparent ho aur recommendation commission se mutasir na ho (ye usool pehle din se likha jaye: "hamari recommendation kabhi commission par nahi bikti").
- **B2B side (baad mein):** chhoti dukano/mobile shops ke liye "package advisor counter" version — dukandaar customer ko sahi bundle bata kar load beche. Ye sirf aik khayal hai, v1 ka hissa nahi.
- **Kabhi nahi:** user se paise, paywall on recommendation, ya paid placement ko "sab se sasta" kehna.

### 3.6 Target Users
- Sheher aur qasba (city/town) ke prepaid Android users — **gaon (village) target nahi** hai (Ahmed ka faisla: wahan mobile/study culture is model ke liye kamzor hai).
- Students, naujawan, chhote dukandaar, rozana load karne wale users jin ka mahana mobile kharcha Rs 500–2,500 hai aur jo har rupay ka hisab rakhte hain.
- Roman Urdu pehli zuban hai — English sirf headings/labels mein.

### 3.7 First 3 Build Steps (SIRF agar Ahmed planning approve kare)
1. **Data foundation:** chaaron networks ke bundles ka verified database banana (is file ke 42 verified bundles se shuru), har bundle ke sath source URL + last-verified date; Telenor ke liye manual verification routine; haftawar re-verification ka schedule aur zimmedari tay karna.
2. **Advisor engine (pehle bina app ke test):** usage profile (GB, on-net/off-net minutes, SMS, validity) → sab se sasta bundle nikalne wala logic, asal misalon par test — masalan 20 GB/month user, sirf-WhatsApp user, heavy caller — aur har recommendation ke sath wajah (Roman Urdu explanation) generate karna.
3. **Android MVP:** aik simple app — network select, usage ke 4 sawal (ya auto usage stats), recommendation screen wajah ke sath, aur bundle expiry reminder (user apna bundle + date register kare, 1 din pehle Roman Urdu alert). Ads aur earning baad mein; pehle trust aur accuracy.

---

## Sources (all accessed 2026-11-29)
- Jazz official: jazz.com.pk/prepaid/weekly-super-max, /prepaid/south-bemisaal-offer, /prepaid/peshawar-chakwal-abbottabad-haftawar-offer, /prepaid/peshawar-nowshera-and-kohat-plus-offer, /prepaid/attock-taxila-offer, /prepaid/make-your-own-bundle
- Zong official: zong.com.pk/onlineshop/hot-bundles, zong.com.pk/onlineshop/hybrid
- Ufone official: ufone.com/internet-offers/, ufone.com/all-in-one-offers/
- Telenor official (sirf MYOB tool mila, bundle table nahi): telenor.com.pk/myob-ep-mini-app
- Naming: Play Store (Dost: The Everything App — app.dostservices.customer; Dost Partner), CB Insights (Dost Services, Lahore, founded 2025), Dawn/Geo (Internet Dost — NRSP + Google), siteprice/sitelike (netdost.com)
- Unverified sections ke sources: csinfo.pk, sekho.com.pk, janopk.com, urduinbox.com, insightpakistan.pk (Jazz); chargero.pk, propakistani.pk (Telenor)
