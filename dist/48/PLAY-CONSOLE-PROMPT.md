You are helping me publish FOUR Android apps (the "TrekUI" suite, version 48) to CLOSED TESTING on Google Play, in my own Google Play Console account, in this Chrome browser. I'm already signed in. Work in a new tab.

All four apps are PAID apps at US$0.99 with no in-app products. Each is a separate app in Play Console under the same developer account. Set them up ONE AT A TIME in this order: (1) TrekUI Launcher, (2) TrekUI Keyboard, (3) TrekUI Lock Screen, (4) TrekUI Messages. For each app, go through Steps 1-7 using that app's APP SHEET below, finish it, and give me a short report before starting the next.

CURRENT STATE: an earlier session already created "TrekUI Launcher" as a FREE app and started its store listing. No app bundle has been uploaded to it yet. Step 1 explains what to do about that.

GROUND RULES
- Start at https://play.google.com/console . If there's more than one developer account, ask me which one to use.
- NEVER pay anything, accept payment or merchant terms, change account, identity or payments settings, or delete anything without asking me first.
- You can't attach local files. Whenever a file picker is needed, stop and tell me the exact file(s) or folder to pick (paths on the app sheet). Wait until I say they're attached, then check they appear.
- Never click "Send for review", "Publish" or "Start rollout" until I've said "go" for that app (Step 7).
- If Play shows an error, a policy warning, a required video, or a form not covered here, stop, quote it to me exactly, and ask. Meanwhile carry on with anything else you can.
- Don't make up answers. If a question isn't covered here, ask me. When Play asks for an email (contact, content rating), ask me.
- Save after every page.

=====================================================================
STEPS (repeat for each app)
=====================================================================

STEP 1 - THE APP AND ITS PRICE
- Look in "All apps" for the app (name or package on the app sheet).
- If it doesn't exist: Create app. App name from the sheet, Default language English (United States) - en-US, App, PAID, tick the Developer Program Policies and US export laws declarations, Create app.
- If it exists (TrekUI Launcher does): open Monetize > App pricing (or the pricing item on the Dashboard). If you can choose Paid there, set it (Step 4). If Play says a free app can't be made paid, STOP and tell me: since the app has never been published, I'll decide whether to delete the draft and recreate it as Paid. Don't delete it yourself.

STEP 2 - APP CONTENT (Policy and programs > App content, or "Set up your app" on the Dashboard)
Common answers for all four apps:
- Privacy policy: https://gungreeneyes.github.io/TrekUI/privacy.html
- Ads: No, my app does not contain ads.
- App access: All functionality is available without special access. Add the note from the app sheet if there's a box for one.
- Target audience: 18 and over ONLY. Unintended appeal to children: No.
- News app: No. COVID-19 contact tracing/status: No. Government app: No. Financial features: none. Health: none.
- Content rating questionnaire (ask me for the email): category from the app sheet. Answer NO to violence, sexuality, nudity, profanity, controlled substances, gambling, digital purchases (the app is paid up front and sells nothing inside it), unrestricted web browsing, and sharing location with other users. "Users can interact or exchange content" is on the app sheet. Accept whatever rating results.
- Data safety and sensitive permissions: from the app sheet.

STEP 3 - STORE LISTING (Grow users > Store presence > Main store listing)
- App name, short description and full description: copy them EXACTLY from the app sheet.
- Graphics: ask me to attach the icon, feature graphic and screenshots listed on the app sheet.
- Save.
- Store settings (Store presence > Store settings): App category from the app sheet. Contact email: ask me. Website: https://gungreeneyes.github.io/TrekUI/

STEP 4 - PRICE (Monetize > App pricing)
- Paid, US$0.99; accept Play's converted local prices. Do NOT create any in-app products or subscriptions.
- If Play says a payments (merchant) profile is needed, stop and tell me: I'll set that up myself.

STEP 5 - CLOSED TESTING TRACK (Test and release > Testing > Closed testing)
- Use the "Closed testing - Alpha" track, or Create track if there is none.
- Testers tab: choose Google Groups and add testers-community@googlegroups.com . Feedback URL or email: https://github.com/GunGreenEyes/TrekUI/issues . Save.
- Countries/regions: Add countries/regions > select ALL > Save.

STEP 6 - THE RELEASE (same closed track > Create new release)
- If asked about Play App Signing, accept the default (Google manages the app signing key). The bundle is signed with my upload key.
- Upload the app bundle from the app sheet (ask me to pick it). Wait for processing, then check: package name = the sheet's package, version code = 48. If either is different, STOP.
- Release name: 48
- Release notes, exactly as on the app sheet, in this form:
  <en-US>
  (notes)
  </en-US>
- Next. Read me the errors and warnings. Warnings are usually fine; errors are not.

STEP 7 - CONFIRM, THEN SEND FOR REVIEW
- Open Publishing overview. Tell me: what's still incomplete (App content, listing, pricing), the errors and warnings, and what's about to go out.
- WAIT for me to say "go". Then click "Send changes for review". If "Managed publishing" is on, tell me.

=====================================================================
APP SHEETS
=====================================================================

---------------------------------------------------------------------
APP 1 - TrekUI Launcher
---------------------------------------------------------------------
- App name: TrekUI Launcher
- Package: com.gungreeneyes.trekui
- App bundle: D:\Projects\GunGreenEyes\TrekUI\dist\48\TrekUI-48-production-release.aab
- Store category: Personalization
- App access note: No login. Nest thermostat and Govee light controls need the user's own devices or accounts and are optional; everything else works without an account.
- Content rating category: All Other App Types. Users can interact or exchange content: No.
- Graphics (I attach them):
  - App icon (512 x 512): D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\launcher\android\en-US\images\icon.png
  - Feature graphic (1024 x 500): D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\launcher\android\en-US\images\featureGraphic.png
  - Phone screenshots: the 8 .png files in D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\launcher\android\en-US\images\phoneScreenshots\ (01.png first)
  - 7-inch tablet screenshots: the 8 .png files in D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\launcher\android\en-US\images\sevenInchScreenshots\ (01.png first)
  - 10-inch tablet screenshots: the 8 .png files in D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\launcher\android\en-US\images\tenInchScreenshots\ (01.png first)
- Short description:
A starship-console home screen: five drawn interfaces, live panels, no ads.
- Full description (copy everything between the lines):
_____
TrekUI Launcher replaces your whole home screen with a starship console. Tiles, dock, app drawer, live panels and dialer are all drawn live on screen in five complete interfaces, and every function works the same in each one.

STARSHIP INTERFACES
• Command: curved elbows, solid colour keys and condensed lettering on black. One ACCESS key unfolds into a cascade of app keys.
• Classic Console and Next Console: the Command layouts redrawn as chunky lamp-lit keys or thin layered glass.
• Imperial Tactical: hollow double-lined octagons, triangle lattices and blood-red brackets, lettered in Warrior Blade, a typeface drawn for this launcher.
• Collective: luminous nodes on circuit traces. HUB AND SPOKE arranges every app in orbits around a central hub that always fits the screen.

LIVE PANELS
• Chronometer with stardate, next alarm and battery
• Power systems: charge, source, temperature, health, time to full
• Weather and 3-day forecast (Open-Meteo, no account; city search or optional location)
• Schedule: your next appointments (optional, read-only calendar access)
• Audio systems: control your media apps without opening them
• Ship systems: CPU, memory, storage and live network traffic

AND MORE
• Console communications screen: keypad with contact matching, recents and contacts. Emergency numbers always go through your phone's own dialer.
• A swipe-down shade with torch, Wi-Fi, Bluetooth and volume keys
• Animated start-up sequence for each interface
• Six toy bridge-station consoles, clearly marked SIMULATION
• Assign any sound to any key or event, import your own clips, or stay silent
• Search, categories and work-profile apps in the drawer
• Portrait and landscape, phone to tablet, folded or unfolded, multi-window

PRIVATE BY DESIGN
No accounts, no ads, no analytics, no tracking. Nothing is sent to the developer. The app only goes online for features you turn on: weather, optional smart-home lights and thermostats on your own network or account, and the optional sound library, which you download from public sound sites yourself. Every permission is optional and asked for only when you use the feature that needs it.

ONE PRICE, NO EXTRAS
A one-time purchase on Google Play. Every feature is included: no trial, no in-app purchases, no ads, no subscription.

TrekUI Launcher is an independent, original design. It ships no third-party recordings or artwork.
_____
- Data safety:
  - Does the app collect or share any required user data types? YES.
  - Is all user data encrypted in transit? YES. Can users request deletion? YES (no account or server; clearing the app's storage or uninstalling removes everything).
  - Location > Approximate location: Collected = Yes, Shared = No, Processed ephemerally = Yes, Optional, Purpose = App functionality. (Only if the user picks "device location" for weather.)
  - App info and performance > Other (or "Other user-generated content"): Collected = Yes, Shared = No, ephemeral, optional, Purpose = App functionality. (A city name typed into weather search.)
  - Every other data type: NOT collected.
- Sensitive permissions:
  The app declares an AccessibilityService for its optional LOCK SCREEN key and is NOT an accessibility tool. If Play asks (App content > Accessibility API, or a sensitive-permissions prompt), declare it with:
  "Locks the screen when the user taps a launcher tile, element or gesture they assigned to LOCK SCREEN. The service cannot read screen content, observes no user actions, and collects, stores or shares no data."
  If Play REQUIRES a video, stop and tell me (I'll record it). Any other declaration form: ask me.
- Release notes: TrekUI Launcher 48: a starship-console home screen with five drawn interfaces and live panels. One price, every feature included: no trial, no in-app purchases, no ads.

---------------------------------------------------------------------
APP 2 - TrekUI Keyboard
---------------------------------------------------------------------
- App name: TrekUI Keyboard
- Package: com.gungreeneyes.trekui.keyboard
- App bundle: D:\Projects\GunGreenEyes\TrekUI\dist\48\TrekUI-Keyboard-48-production-release.aab
- Store category: Personalization (or Tools if Personalization is not offered)
- App access note: No login.
- Content rating category: All Other App Types. Users can interact or exchange content: No.
- Graphics (I attach them):
  - App icon (512 x 512): D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\keyboard\android\en-US\images\icon.png
  - Feature graphic (1024 x 500): D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\keyboard\android\en-US\images\featureGraphic.png
  - Phone screenshots: the 5 .png files in D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\keyboard\android\en-US\images\phoneScreenshots\ (01.png first)
- Short description:
A starship-console keyboard: four languages, suggestions, no internet access.
- Full description (copy everything between the lines):
_____
TrekUI Keyboard is an on-screen keyboard drawn in every TrekUI interface. The keys look like the launcher's own controls, in whichever starship console you use, in the colour theme you chose.

TYPING
• English QWERTY, German QWERTZ, French AZERTY and Spanish layouts, switched with the globe key or a long press on the space bar
• Two symbol pages, plus number and dial pads for number and phone fields
• Shift and caps lock, long-press accents and digits
• Slide along the space bar to move the cursor; swipe left from delete to remove whole words
• The enter key shows GO, SEARCH, SEND, NEXT or DONE for the field you are in
• Suggestions from your personal dictionary and the words you type
• Key clicks, vibration, adjustable key heights, one-handed mode and a number row

ONE SUITE
Follows the TrekUI Launcher's interface and colour theme when it is installed, and offers its own interface picker when it is not.

PRIVATE BY DESIGN
The keyboard has no internet permission: nothing you type ever leaves your phone. It never learns words in password or incognito fields, and the words it learns stay on the device. No accounts, no ads, no analytics.

ONE PRICE, NO EXTRAS
A one-time purchase on Google Play. Every feature is included: no trial, no in-app purchases, no ads, no subscription.

TrekUI Keyboard is an independent, original design. It ships no third-party recordings or artwork.
_____
- Data safety:
  - Does the app collect or share any required user data types? NO. (No internet permission: nothing typed leaves the device. Learned words stay on the device and can be deleted in the app.)
  - If Play still asks: encryption in transit does not apply (no data transmitted); users can delete data (FORGET LEARNED WORDS in the app, or uninstall).
- Sensitive permissions:
  None expected. If any declaration form appears, ask me.
- Release notes: TrekUI Keyboard 48: a starship-console keyboard with four languages and word suggestions. No internet access. One price, every feature included: no trial, no in-app purchases, no ads.

---------------------------------------------------------------------
APP 3 - TrekUI Lock Screen
---------------------------------------------------------------------
- App name: TrekUI Lock Screen
- Package: com.gungreeneyes.trekui.lockscreen
- App bundle: D:\Projects\GunGreenEyes\TrekUI\dist\48\TrekUI-LockScreen-48-production-release.aab
- Store category: Personalization
- App access note: No login. To see the wake screen, turn on notification access when the app asks; unlocking always uses the phone's own PIN, pattern, password or biometric.
- Content rating category: All Other App Types. Users can interact or exchange content: No.
- Graphics (I attach them):
  - App icon (512 x 512): D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\lockscreen\android\en-US\images\icon.png
  - Feature graphic (1024 x 500): D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\lockscreen\android\en-US\images\featureGraphic.png
  - Phone screenshots: the 4 .png files in D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\lockscreen\android\en-US\images\phoneScreenshots\ (01.png first)
- Short description:
A starship-console wake screen over your lock screen: clock, alerts, media.
- Full description (copy everything between the lines):
_____
TrekUI Lock Screen shows a console drawn in your TrekUI interface whenever you wake a locked phone: a starship console in the colour theme you chose.

AT A GLANCE
• A big clock, the date and a decimal date
• Your next alarm and the battery level
• Media controls for whatever is playing
• Your notifications, with sensitive content hidden unless you allow it
• CAMERA and TORCH keys

A LOOK, NOT A LOCK
Swipe up or tap UNLOCK to go to your phone's own lock screen. Your PIN, pattern, fingerprint or face unlock always does the unlocking: TrekUI Lock Screen never replaces, bypasses or weakens it. It stays out of the way during calls and closes as soon as the phone is unlocked another way.

ONE SUITE
Follows the TrekUI Launcher's interface and colour theme when it is installed, and offers its own interface picker when it is not. Turn it on or off from the launcher or from the app itself.

PRIVATE BY DESIGN
No accounts, no ads, no analytics, no tracking. Notifications are read only to draw them on the wake screen and are kept in memory only. Nothing is sent to the developer.

ONE PRICE, NO EXTRAS
A one-time purchase on Google Play. Every feature is included: no trial, no in-app purchases, no ads, no subscription.

TrekUI Lock Screen is an independent, original design. It ships no third-party recordings or artwork.
_____
- Data safety:
  - Does the app collect or share any required user data types? NO. (No internet permission. Notifications, media info, battery and the clock are read on the device only, held in memory while shown, never stored or sent.)
  - If Play still asks: encryption in transit does not apply; deletion = uninstall (nothing server-side).
- Sensitive permissions:
  It uses notification access and "Display over other apps", both turned on by the user in Android settings; normally no Play declaration is needed. If Play asks, use:
  "TrekUI Lock Screen uses notification access to appear when the screen turns on and to show the user's notifications and media controls on its wake screen. Unlocking always uses the phone's own PIN, pattern, password or biometric. Nothing it reads leaves the device." Then tell me.
- Release notes: TrekUI Lock Screen 48: a starship-console wake screen over your lock screen with clock, notifications and media controls. Unlocking always uses your phone's own security. One price, every feature included: no trial, no in-app purchases, no ads.

---------------------------------------------------------------------
APP 4 - TrekUI Messages  (do this one LAST: it needs an SMS declaration)
---------------------------------------------------------------------
- App name: TrekUI Messages
- Package: com.gungreeneyes.trekui.messages
- App bundle: D:\Projects\GunGreenEyes\TrekUI\dist\48\TrekUI-Messages-48-production-release.aab
- Store category: Communication
- App access note: No login. To send and receive messages, choose TrekUI Messages as the default SMS app when it asks.
- Content rating category: the communication / messaging category if offered, otherwise "All Other App Types". Users can interact or exchange content: YES (person-to-person SMS/MMS through the user's carrier).
- Graphics (I attach them):
  - App icon (512 x 512): D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\messages\android\en-US\images\icon.png
  - Feature graphic (1024 x 500): D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\messages\android\en-US\images\featureGraphic.png
  - Phone screenshots: the 4 .png files in D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\messages\android\en-US\images\phoneScreenshots\ (01.png first)
- Short description:
Text messages drawn as a starship console: SMS, MMS, groups, no ads.
- Full description (copy everything between the lines):
_____
TrekUI Messages is a complete text messaging app drawn in the TrekUI interfaces. Conversations, threads and the compose bar are all drawn live on screen as a starship console, and every function works the same in each one.

MESSAGING
• Default SMS and MMS app: conversations newest first, threads with sent, delivered and not-sent state
• Picture messages through the system photo picker, and group messages to several people
• Search across names, numbers and message text
• Drafts are kept per conversation
• Dual SIM: pick the SIM per conversation
• Blocking: the system block list plus your own number-prefix rules
• Per-conversation notifications with inline REPLY and MARK READ, and quick replies from the incoming-call screen

ONE SUITE
Follows the TrekUI Launcher's interface and colour theme when it is installed, and offers its own interface picker when it is not.

PRIVATE BY DESIGN
No accounts, no ads, no analytics, no tracking. Your messages stay in your phone's own message store and go only to the people you send them to. Nothing is sent to the developer.

ONE PRICE, NO EXTRAS
A one-time purchase on Google Play. Every feature is included: no trial, no in-app purchases, no ads, no subscription.

TrekUI Messages is an independent, original design. It ships no third-party recordings or artwork.
_____
- Data safety:
  - Does the app collect or share any required user data types? YES.
  - Messages > SMS or MMS: Collected = Yes (sent and received through the user's mobile carrier, which is the app's core function), Shared = No, NOT optional, Purpose = App functionality.
  - Encrypted in transit: answer as Play's help text describes for SMS/MMS carried by the mobile network; if unsure, ask me. Users can request deletion: YES (messages are deleted in the app; no account or server).
  - Every other data type (contacts, phone numbers, location, files, app activity, diagnostics, device IDs, purchase history): NOT collected. The app has no internet permission; contacts are only read on the device to show names.
- Sensitive permissions:
  SMS permissions declaration (App content > Sensitive app permissions, or the prompt after the upload). Core functionality: "Default SMS handler". Description:
  "TrekUI Messages is a full SMS and MMS messaging app that users choose as their default SMS handler. It needs SEND_SMS, RECEIVE_SMS, READ_SMS, RECEIVE_MMS and RECEIVE_WAP_PUSH to send, receive, store and display the user's text and picture messages, which is its core functionality. The app asks to become the default SMS app through Android's role request on first use; it declares every component Android requires of a default SMS app (SMS_DELIVER and WAP_PUSH_DELIVER receivers, a RESPOND_VIA_MESSAGE service and a SENDTO activity). Messages stay on the device in the system SMS/MMS store; the app sends no message content, contacts or phone numbers to any server (it has no internet permission). READ_CONTACTS only shows contact names next to numbers; READ_PHONE_STATE only lists the SIM cards for choosing which SIM sends."
  Play will almost certainly require a VIDEO. When it does, stop and tell me (I'll record: install, the default-SMS prompt, sending and receiving an SMS and a picture message, inline reply). Fill in everything else, but do NOT send Messages for review until the declaration is complete.
- Release notes: TrekUI Messages 48: SMS and MMS conversations, groups and picture messages, drawn as a starship console. One price, every feature included: no trial, no in-app purchases, no ads.

=====================================================================
WHEN ALL FOUR ARE DONE
=====================================================================
Give me a table: app, created as Paid?, price set?, App content complete?, listing complete?, bundle uploaded?, sent for review?, waiting on me (videos, emails, payments profile, errors).
Then remind me (don't act on these):
- New personal developer accounts need 12+ testers opted in to a closed test for 14 continuous days before applying for production access.
- Licence testers (Setup > License testing) can install the paid test builds without being charged.
