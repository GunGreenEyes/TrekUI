"""Builds dist/<version>/PLAY-CONSOLE-PROMPT.md: one Claude in Chrome prompt that sets up all four TrekUI apps
on Google Play (paid, closed testing), with every listing text embedded from fastlane/metadata."""
import sys, pathlib

root = pathlib.Path(sys.argv[1])
ver = sys.argv[2]
win = str(root).replace('/', '\\')
dist = f'{win}\\dist\\{ver}'

apps = [
    dict(key='launcher', name='TrekUI Launcher', pkg='com.gungreeneyes.trekui', aab=f'TrekUI-{ver}-production-release.aab',
         category='Personalization', rating_cat='All Other App Types', interact='No',
         access_note='No login. Nest thermostat and Govee light controls need the user\'s own devices or accounts and are optional; everything else works without an account.',
         data_safety='''  - Does the app collect or share any required user data types? YES.
  - Is all user data encrypted in transit? YES. Can users request deletion? YES (no account or server; clearing the app's storage or uninstalling removes everything).
  - Location > Approximate location: Collected = Yes, Shared = No, Processed ephemerally = Yes, Optional, Purpose = App functionality. (Only if the user picks "device location" for weather.)
  - App info and performance > Other (or "Other user-generated content"): Collected = Yes, Shared = No, ephemeral, optional, Purpose = App functionality. (A city name typed into weather search.)
  - Every other data type: NOT collected.''',
         sensitive='''  The app declares an AccessibilityService for its optional LOCK SCREEN key and is NOT an accessibility tool. If Play asks (App content > Accessibility API, or a sensitive-permissions prompt), declare it with:
  "Locks the screen when the user taps a launcher tile, element or gesture they assigned to LOCK SCREEN. The service cannot read screen content, observes no user actions, and collects, stores or shares no data."
  If Play REQUIRES a video, stop and tell me (I'll record it). Any other declaration form: ask me.''',
         notes=f'TrekUI Launcher {ver}: a starship-console home screen with five drawn interfaces and live panels. One price, every feature included: no trial, no in-app purchases, no ads.'),
    dict(key='keyboard', name='TrekUI Keyboard', pkg='com.gungreeneyes.trekui.keyboard', aab=f'TrekUI-Keyboard-{ver}-production-release.aab',
         category='Personalization (or Tools if Personalization is not offered)', rating_cat='All Other App Types', interact='No',
         access_note='No login.',
         data_safety='''  - Does the app collect or share any required user data types? NO. (No internet permission: nothing typed leaves the device. Learned words stay on the device and can be deleted in the app.)
  - If Play still asks: encryption in transit does not apply (no data transmitted); users can delete data (FORGET LEARNED WORDS in the app, or uninstall).''',
         sensitive='  None expected. If any declaration form appears, ask me.',
         notes=f'TrekUI Keyboard {ver}: a starship-console keyboard with four languages and word suggestions. No internet access. One price, every feature included: no trial, no in-app purchases, no ads.'),
    dict(key='lockscreen', name='TrekUI Lock Screen', pkg='com.gungreeneyes.trekui.lockscreen', aab=f'TrekUI-LockScreen-{ver}-production-release.aab',
         category='Personalization', rating_cat='All Other App Types', interact='No',
         access_note='No login. To see the wake screen, turn on notification access when the app asks; unlocking always uses the phone\'s own PIN, pattern, password or biometric.',
         data_safety='''  - Does the app collect or share any required user data types? NO. (No internet permission. Notifications, media info, battery and the clock are read on the device only, held in memory while shown, never stored or sent.)
  - If Play still asks: encryption in transit does not apply; deletion = uninstall (nothing server-side).''',
         sensitive='''  It uses notification access and "Display over other apps", both turned on by the user in Android settings; normally no Play declaration is needed. If Play asks, use:
  "TrekUI Lock Screen uses notification access to appear when the screen turns on and to show the user's notifications and media controls on its wake screen. Unlocking always uses the phone's own PIN, pattern, password or biometric. Nothing it reads leaves the device." Then tell me.''',
         notes=f'TrekUI Lock Screen {ver}: a starship-console wake screen over your lock screen with clock, notifications and media controls. Unlocking always uses your phone\'s own security. One price, every feature included: no trial, no in-app purchases, no ads.'),
    dict(key='messages', name='TrekUI Messages', pkg='com.gungreeneyes.trekui.messages', aab=f'TrekUI-Messages-{ver}-production-release.aab',
         category='Communication', rating_cat='the communication / messaging category if offered, otherwise "All Other App Types"', interact='YES (person-to-person SMS/MMS through the user\'s carrier)',
         access_note='No login. To send and receive messages, choose TrekUI Messages as the default SMS app when it asks.',
         data_safety='''  - Does the app collect or share any required user data types? YES.
  - Messages > SMS or MMS: Collected = Yes (sent and received through the user's mobile carrier, which is the app's core function), Shared = No, NOT optional, Purpose = App functionality.
  - Encrypted in transit: answer as Play's help text describes for SMS/MMS carried by the mobile network; if unsure, ask me. Users can request deletion: YES (messages are deleted in the app; no account or server).
  - Every other data type (contacts, phone numbers, location, files, app activity, diagnostics, device IDs, purchase history): NOT collected. The app has no internet permission; contacts are only read on the device to show names.''',
         sensitive='''  SMS permissions declaration (App content > Sensitive app permissions, or the prompt after the upload). Core functionality: "Default SMS handler". Description:
  "TrekUI Messages is a full SMS and MMS messaging app that users choose as their default SMS handler. It needs SEND_SMS, RECEIVE_SMS, READ_SMS, RECEIVE_MMS and RECEIVE_WAP_PUSH to send, receive, store and display the user's text and picture messages, which is its core functionality. The app asks to become the default SMS app through Android's role request on first use; it declares every component Android requires of a default SMS app (SMS_DELIVER and WAP_PUSH_DELIVER receivers, a RESPOND_VIA_MESSAGE service and a SENDTO activity). Messages stay on the device in the system SMS/MMS store; the app sends no message content, contacts or phone numbers to any server (it has no internet permission). READ_CONTACTS only shows contact names next to numbers; READ_PHONE_STATE only lists the SIM cards for choosing which SIM sends."
  Play will almost certainly require a VIDEO. When it does, stop and tell me (I'll record: install, the default-SMS prompt, sending and receiving an SMS and a picture message, inline reply). Fill in everything else, but do NOT send Messages for review until the declaration is complete.''',
         notes=f'TrekUI Messages {ver}: SMS and MMS conversations, groups and picture messages, drawn as a starship console. One price, every feature included: no trial, no in-app purchases, no ads.'),
]

def read(app, f):
    return (root / 'fastlane' / 'metadata' / app / 'android' / 'en-US' / f).read_text(encoding='utf-8').strip()

out = []
w = out.append
w(f'''You are helping me publish FOUR Android apps (the "TrekUI" suite, version {ver}) to CLOSED TESTING on Google Play, in my own Google Play Console account, in this Chrome browser. I'm already signed in. Work in a new tab.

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
- Upload the app bundle from the app sheet (ask me to pick it). Wait for processing, then check: package name = the sheet's package, version code = {ver}. If either is different, STOP.
- Release name: {ver}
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
=====================================================================''')

for n, a in enumerate(apps, 1):
    d = f'{win}\\fastlane\\metadata\\{a["key"]}\\android\\en-US\\images'
    shots = sorted(p.name for p in (root / 'fastlane' / 'metadata' / a['key'] / 'android' / 'en-US' / 'images').iterdir() if p.is_dir())
    counts = {s: len(list((root / 'fastlane' / 'metadata' / a['key'] / 'android' / 'en-US' / 'images' / s).glob('*.png'))) for s in shots}
    label = {'phoneScreenshots': 'Phone screenshots', 'sevenInchScreenshots': '7-inch tablet screenshots', 'tenInchScreenshots': '10-inch tablet screenshots'}
    w(f'''
---------------------------------------------------------------------
APP {n} - {a["name"]}{"  (do this one LAST: it needs an SMS declaration)" if a["key"] == "messages" else ""}
---------------------------------------------------------------------
- App name: {read(a["key"], "title.txt")}
- Package: {a["pkg"]}
- App bundle: {dist}\\{a["aab"]}
- Store category: {a["category"]}
- App access note: {a["access_note"]}
- Content rating category: {a["rating_cat"]}. Users can interact or exchange content: {a["interact"]}.
- Graphics (I attach them):
  - App icon (512 x 512): {d}\\icon.png
  - Feature graphic (1024 x 500): {d}\\featureGraphic.png''')
    for s in shots:
        w(f'  - {label.get(s, s)}: the {counts[s]} .png files in {d}\\{s}\\ (01.png first)')
    w(f'''- Short description:
{read(a["key"], "short_description.txt")}
- Full description (copy everything between the lines):
_____
{read(a["key"], "full_description.txt")}
_____
- Data safety:
{a["data_safety"]}
- Sensitive permissions:
{a["sensitive"]}
- Release notes: {a["notes"]}''')

w('''
=====================================================================
WHEN ALL FOUR ARE DONE
=====================================================================
Give me a table: app, created as Paid?, price set?, App content complete?, listing complete?, bundle uploaded?, sent for review?, waiting on me (videos, emails, payments profile, errors).
Then remind me (don't act on these):
- New personal developer accounts need 12+ testers opted in to a closed test for 14 continuous days before applying for production access.
- Licence testers (Setup > License testing) can install the paid test builds without being charged.''')

target = root / 'dist' / ver / 'PLAY-CONSOLE-PROMPT.md'
target.write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(target, len('\n'.join(out)))
