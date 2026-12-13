You are helping me publish FOUR Android apps (the "TrekUI" suite) to CLOSED TESTING on Google Play, in my own Google Play Console account, in this Chrome browser. I'm signed in already. Work in a new tab.

Each app is a separate app in Play Console, all under the same developer account. Set them up ONE AT A TIME in this order: (1) TrekUI Launcher, (2) TrekUI Keyboard, (3) TrekUI Lock Screen, (4) TrekUI Messages. For each app, do Steps 1-6 below using that app's values from the APP SHEETS further down. Finish one app before starting the next, and give me a short report after each app.

GROUND RULES
- Start at https://play.google.com/console . If there's more than one developer account, ask me which one to use.
- If an app already exists (check All apps for its name/package), open it and skip its Step 1.
- NEVER pay anything, accept any payment or merchant terms, change account or identity settings, or delete anything. If Play asks for any of that, stop and ask me.
- Whenever a native file picker opens and you can't attach the file yourself, stop and tell me the exact file(s) to choose (paths in the APP SHEETS). Wait until I say they're attached.
- Never click "Send for review" or "Publish" until I've confirmed that app's summary in Step 6.
- If Play shows an error, a policy warning, a required video, or a form not covered here, stop, quote it to me exactly, and ask. Then carry on with whatever else you can.
- Don't make up answers. If a question isn't covered here, ask me.
- When Play asks for a contact or developer email, ask me.

=====================================================================
STEPS (repeat for each app)
=====================================================================

STEP 1 - CREATE THE APP (Home > Create app)
- App name: [from the app sheet]
- Default language: English (United States) - en-US
- App or game: App
- Free or paid: PAID. (A free app can never become paid. If an app was already created as Free, check its Monetize > App pricing page: if it can't be set to Paid and the app has never been published, ask me before deleting that draft app and creating it again as Paid.)
- Tick the Developer Program Policies and US export laws declarations, then Create app.

STEP 2 - APP CONTENT (Policy and programs > App content, or "Set up your app" on the Dashboard)
Common answers for ALL four apps:
- Privacy policy: https://gungreeneyes.github.io/TrekUI/privacy.html
- Ads: No, my app does not contain ads.
- App access: All functionality is available without special access (there is no login).
- Target audience: 18 and over only. Unintended appeal to children: No.
- News app: No. COVID-19 contact tracing/status: No. Government app: No. Financial features: none. Health: none.
- Content rating: give my email when asked (ask me). Answer NO to violence, sexuality, nudity, profanity, controlled substances and gambling. Answer NO to digital purchases (the app is paid up front and sells nothing inside it). Answer NO to unrestricted web browsing. The category and the "users can interact/communicate" answer are on each app sheet. Accept whatever rating results.
- Data safety and sensitive permissions: see the app sheet.

STEP 3 - STORE LISTING (Grow users > Store presence > Main store listing)
- App name, short description and full description: from the app sheet.
- Upload the app icon, the feature graphic and every phone screenshot listed on the app sheet. Upload the tablet screenshots too, where the sheet has them.
- Save.
- Store settings (Store presence > Store settings): category from the app sheet. Contact email: ask me. Website: https://gungreeneyes.github.io/TrekUI/

STEP 3b - PRICE (Monetize > App pricing, or "Pricing" in the app's setup)
- Set the price to US$0.99 and accept Play's converted local prices. There are NO in-app products: don't create any.
- If Play says a payments (merchant) profile is needed, stop and tell me: I have to set that up myself.

STEP 4 - CLOSED TESTING TRACK (Test and release > Testing > Closed testing)
- Use the default "Closed testing - Alpha" track, or Create track if there isn't one.
- Testers tab: choose "Google Groups" and add: testers-community@googlegroups.com . If it asks for a feedback URL or email, ask me. Save.
- Countries/regions tab: Add countries/regions > select ALL > Save.

STEP 5 - CREATE THE RELEASE (same closed track: Create new release)
- If asked about Play App Signing, accept the default (Google manages and protects the app signing key). The AAB is signed with my upload key.
- Upload the app's .aab (path on the app sheet). Wait for processing and check the package name and version code 48 match the app sheet. If the package name is different, STOP.
- Release name: 48
- Release notes (en-US): from the app sheet, wrapped like:
  <en-US>
  ...notes...
  </en-US>
- Next. Read me the list of errors and warnings. Warnings are usually OK, errors are not.

STEP 6 - CONFIRM, THEN SEND FOR REVIEW
- Go to Publishing overview. Summarise for me: anything still incomplete in App content or Store listing, the errors and warnings, and what's about to be sent.
- WAIT for me to say "go". Then click "Send changes for review". If "Managed publishing" is on, tell me.

=====================================================================
APP SHEETS
=====================================================================
Base folder for listing files: D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\
(Each app's text files are title.txt, short_description.txt and full_description.txt in its en-US folder. If you can't read local files, ask me to paste the full description.)

---------------------------------------------------------------------
APP 1 - TrekUI Launcher
---------------------------------------------------------------------
- App name: TrekUI Launcher
- Package: com.gungreeneyes.trekui
- AAB: D:\Projects\GunGreenEyes\TrekUI\dist\48\TrekUI-48-production-release.aab
- Listing folder: D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\launcher\android\en-US\
  - Short description: A starship-console home screen: five drawn interfaces, live panels, no ads.
  - Full description: full_description.txt
  - images\icon.png, images\featureGraphic.png, images\phoneScreenshots\ (8), images\sevenInchScreenshots\ (8), images\tenInchScreenshots\ (8)
- Store category: Personalization
- App access note (optional): "No login. Nest thermostat and Govee light controls need the user's own devices/accounts and are optional; everything else works without an account."
- Content rating category: "All Other App Types". Users can interact or exchange content: No. Shares location with other users: No.
- Data safety:
  - Collects or shares required user data: Yes. Encrypted in transit: Yes. Users can request deletion: Yes (no account or server; clearing app storage or uninstalling removes everything).
  - Location > Approximate location: Collected Yes, Shared No, processed ephemerally Yes, optional, purpose App functionality (weather for the user's area, only if they choose device location).
  - App info and performance > Other (or "Other user-generated content"): Collected Yes, Shared No, ephemeral, optional, purpose App functionality (a city name typed into weather search).
  - Everything else: NOT collected.
- Sensitive permissions: the app uses an AccessibilityService and is NOT an accessibility tool. Declaration text: "Locks the screen when the user taps a launcher tile, element or gesture they assigned to LOCK SCREEN. The service cannot read screen content, observes no user actions, and collects, stores or shares no data." If Play REQUIRES a video, stop and tell me. Any other permission declaration: ask me.
- Release notes: First test release of TrekUI Launcher: a starship-console home screen with five drawn interfaces and live panels. One price, every feature included: no trial, no in-app purchases, no ads.

---------------------------------------------------------------------
APP 2 - TrekUI Keyboard
---------------------------------------------------------------------
- App name: TrekUI Keyboard
- Package: com.gungreeneyes.trekui.keyboard
- AAB: D:\Projects\GunGreenEyes\TrekUI\dist\48\TrekUI-Keyboard-48-production-release.aab
- Listing folder: D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\keyboard\android\en-US\
  - Short description: A starship-console keyboard: four languages, suggestions, no internet access.
  - Full description: full_description.txt
  - images\icon.png, images\featureGraphic.png, images\phoneScreenshots\ (5)
- Store category: Personalization (or Tools if Personalization isn't offered)
- Content rating category: "All Other App Types". Users can interact or exchange content: No.
- Data safety:
  - Collects or shares required user data: NO. (The keyboard has no internet permission, so nothing it handles leaves the device. Learned words stay on the device and can be deleted in the app.)
  - If it still asks: encryption in transit isn't applicable (no data transmitted); users can delete data (FORGET LEARNED WORDS, or uninstall).
- Sensitive permissions: none expected. Ask me about any form that appears.
- Release notes: First test release of TrekUI Keyboard: a starship-console keyboard with four languages and word suggestions. No internet access. One price, every feature included: no trial, no in-app purchases, no ads.

---------------------------------------------------------------------
APP 3 - TrekUI Lock Screen
---------------------------------------------------------------------
- App name: TrekUI Lock Screen
- Package: com.gungreeneyes.trekui.lockscreen
- AAB: D:\Projects\GunGreenEyes\TrekUI\dist\48\TrekUI-LockScreen-48-production-release.aab
- Listing folder: D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\lockscreen\android\en-US\
  - Short description: A starship-console wake screen over your lock screen: clock, alerts, media.
  - Full description: full_description.txt
  - images\icon.png, images\featureGraphic.png, images\phoneScreenshots\ (4)
- Store category: Personalization
- Content rating category: "All Other App Types". Users can interact or exchange content: No.
- Data safety:
  - Collects or shares required user data: NO. (Notifications, media info, battery and clock are read on the device only, kept in memory while shown, never stored or sent. The app has no internet permission.)
  - If it still asks: encryption in transit isn't applicable; deletion = uninstall (nothing server-side).
- Sensitive permissions: it uses notification access and "Display over other apps", which the user turns on in Android settings. Neither normally needs a Play declaration. If Play asks for one, use: "TrekUI Lock Screen uses notification access to appear when the screen turns on and to show the user's notifications and media controls on its wake screen. Unlocking always uses the phone's own PIN, pattern, password or biometric. Nothing it reads leaves the device." Then tell me.
- Release notes: First test release of TrekUI Lock Screen: a starship-console wake screen over your lock screen with clock, notifications and media controls. Unlocking always uses your phone's own security. One price, every feature included: no trial, no in-app purchases, no ads.

---------------------------------------------------------------------
APP 4 - TrekUI Messages (do this one LAST: it needs an SMS permissions declaration)
---------------------------------------------------------------------
- App name: TrekUI Messages
- Package: com.gungreeneyes.trekui.messages
- AAB: D:\Projects\GunGreenEyes\TrekUI\dist\48\TrekUI-Messages-48-production-release.aab
- Listing folder: D:\Projects\GunGreenEyes\TrekUI\fastlane\metadata\messages\android\en-US\
  - Short description: Text messages drawn as a starship console: SMS, MMS, groups, no ads.
  - Full description: full_description.txt
  - images\icon.png, images\featureGraphic.png, images\phoneScreenshots\ (4)
- Store category: Communication
- Content rating category: choose the communication/messaging category if offered (otherwise "All Other App Types"). Users can interact or exchange content: YES (person-to-person SMS/MMS through the user's carrier). Shares location with other users: No.
- Data safety:
  - Collects or shares required user data: Yes. Encrypted in transit: answer as Play's help text describes for SMS/MMS sent through the mobile carrier. If unsure, ask me. Users can request deletion: Yes (messages are deleted in the app; there is no account or server).
  - Messages > SMS or MMS: Collected Yes (sent and received through the user's carrier, which is the app's core function), Shared No, NOT optional, purpose App functionality.
  - Everything else (contacts, phone numbers, location, files, app activity, diagnostics, device IDs, purchase history): NOT collected. The app has no internet permission; messages only go through the carrier. Contacts are only read on the device to show names.
- Sensitive permissions: SMS permissions declaration (App content > Sensitive app permissions, or the prompt after uploading). Core functionality: "Default SMS handler". Description:
  "TrekUI Messages is a full SMS and MMS messaging app that users choose as their default SMS handler. It needs SEND_SMS, RECEIVE_SMS, READ_SMS, RECEIVE_MMS and RECEIVE_WAP_PUSH to send, receive, store and display the user's text and picture messages, which is its core functionality. The app asks to become the default SMS app through Android's role request on first use; it declares every component Android requires of a default SMS app (SMS_DELIVER and WAP_PUSH_DELIVER receivers, a RESPOND_VIA_MESSAGE service and a SENDTO activity). Messages stay on the device in the system SMS/MMS store; the app sends no message content, contacts or phone numbers to any server (it has no internet permission). READ_CONTACTS only shows contact names next to numbers; READ_PHONE_STATE only lists the SIM cards for choosing which SIM sends."
  Play will almost certainly require a VIDEO here. When it does, stop and tell me. I'll record it (install, the default-SMS prompt, sending and receiving an SMS and a picture message, inline reply). Fill in everything else meanwhile, but don't send Messages for review until the declaration is complete.
- Release notes: First test release of TrekUI Messages: SMS and MMS conversations, groups and picture messages, drawn as a starship console. One price, every feature included: no trial, no in-app purchases, no ads.

=====================================================================
WHEN ALL FOUR ARE DONE
=====================================================================
Give me a table: app, created?, App content complete?, listing complete?, release uploaded?, sent for review?, anything waiting on me (videos, emails, errors).
Also remind me (don't act on these):
- New personal developer accounts need 12+ testers opted in for 14 continuous days on a closed test before applying for production.
- Each app is Paid at $0.99 with no in-app products. Licence testers (Setup > License testing) can install paid test builds without being charged.
