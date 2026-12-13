"""Writes the two Google Play documents for one release, from fastlane/metadata and the answers below:

    python -I tools/make-play-docs.py 49
    python -I tools/make-play-docs.py 49 --root D:\\Projects\\MindAttic\\TrekUI

  docs/STORE_LISTINGS.md      every text Play asks for, per app: listing, release notes, App content answers,
                              permission declarations, and every graphic with its absolute path and size
  docs/PLAY_CONSOLE_PROMPT.md the Claude in Chrome prompt that sets the four apps up in Play Console, with the
                              absolute path of every file it needs and what to do with Testers Community

The listing texts come from fastlane/metadata/<app>/android/en-US/ (title, short and full description,
changelogs/<version>.txt); edit them there and run this again. Paths are written for --root (default: this
checkout), so the documents can be followed on the machine that holds the repo.
"""
import argparse
import pathlib
import struct

REPO = pathlib.Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument('version')
ap.add_argument('--root', default=str(REPO), help='absolute path the documents should name (Windows style)')
args = ap.parse_args()
ver = args.version
WIN = args.root.rstrip('\\/').replace('/', '\\')

PRIVACY = 'https://mindattic.github.io/TrekUI/privacy.html'
SITE = 'https://mindattic.github.io/TrekUI/'
ISSUES = 'https://github.com/mindattic/TrekUI/issues'
PRICE = 'US$0.99'

APPS = [
    dict(key='launcher', name='TrekUI Launcher', pkg='com.mindattic.trekui.launcher', aab=f'TrekUI-{ver}-production-release.aab',
         category='Personalization', rating_cat='All Other App Types', interact='No',
         access='No login. Nest thermostat, Govee lights and Home Assistant controls need the user\'s own devices or accounts and are optional; everything else works without an account.',
         data_safety=[
             'Does the app collect or share any of the required user data types? YES.',
             'Is all user data encrypted in transit? YES. Can users request deletion? YES (there is no account or server: clearing the app\'s storage or uninstalling removes everything).',
             'Location > Approximate location: collected YES, shared NO, processed ephemerally YES, optional, purpose App functionality (only when the user picks "device location" for weather).',
             'App activity > Other user-generated content: collected YES, shared NO, ephemeral, optional, purpose App functionality (a city name typed into the weather search).',
             'Every other data type: not collected.'],
         declarations=[
             'Accessibility API (App content > Accessibility API, or the prompt after upload): the app is NOT an accessibility tool. Use: "Locks the screen when the user taps a launcher tile, element or gesture they assigned to LOCK SCREEN. The service cannot read screen content, observes no user actions, and collects, stores or shares no data." If Play asks for a video, stop: the owner records it.',
             'QUERY_ALL_PACKAGES: a home-screen launcher must list every installed app. If Play asks, choose the launcher use case ("Device search" / "launcher").']),
    dict(key='keyboard', name='TrekUI Keyboard', pkg='com.mindattic.trekui.keyboard', aab=f'TrekUI-Keyboard-{ver}-production-release.aab',
         category='Personalization (Tools if Personalization is not offered)', rating_cat='All Other App Types', interact='No',
         access='No login.',
         data_safety=[
             'Does the app collect or share any of the required user data types? NO. The app has no internet permission: nothing typed leaves the device. Learned words stay on the device and can be deleted in the app.',
             'If Play still asks: encryption in transit does not apply (nothing is transmitted); users delete data with FORGET LEARNED WORDS or by uninstalling.'],
         declarations=['None expected. Any declaration form that appears: stop and ask the owner.']),
    dict(key='lockscreen', name='TrekUI Lock Screen', pkg='com.mindattic.trekui.lockscreen', aab=f'TrekUI-LockScreen-{ver}-production-release.aab',
         category='Personalization', rating_cat='All Other App Types', interact='No',
         access='No login. To see the wake screen, turn on notification access when the app asks; unlocking always uses the phone\'s own PIN, pattern, password or biometric.',
         data_safety=[
             'Does the app collect or share any of the required user data types? NO. The app has no internet permission. Notifications, media details, battery and the clock are read on the device, held in memory while shown, and never stored or sent.',
             'If Play still asks: encryption in transit does not apply; deletion = uninstall (nothing is held on a server).'],
         declarations=['Notification access and "Display over other apps" are turned on by the user in Android settings; normally no Play declaration is needed. If Play asks, use: "TrekUI Lock Screen uses notification access to appear when the screen turns on and to show the user\'s notifications and media controls on its wake screen. Unlocking always uses the phone\'s own PIN, pattern, password or biometric. Nothing it reads leaves the device."']),
    dict(key='messages', name='TrekUI Messages', pkg='com.mindattic.trekui.messages', aab=f'TrekUI-Messages-{ver}-production-release.aab',
         category='Communication', rating_cat='Communication / messaging if offered, otherwise All Other App Types', interact='YES (person-to-person SMS/MMS through the user\'s carrier)',
         access='No login. To send and receive messages, choose TrekUI Messages as the default SMS app when it asks.',
         data_safety=[
             'Does the app collect or share any of the required user data types? YES.',
             'Messages > SMS or MMS: collected YES (sent and received through the user\'s mobile carrier, the app\'s core function), shared NO, NOT optional, purpose App functionality.',
             'Encrypted in transit: answer as Play\'s help text describes for SMS/MMS carried by the mobile network; if unsure, ask the owner. Users can request deletion: YES (messages are deleted in the app; there is no account or server).',
             'Every other data type (contacts, phone numbers, location, files, app activity, diagnostics, device IDs, purchase history): not collected. The app has no internet permission; contacts are only read on the device to show names.'],
         declarations=[
             'SMS permissions (App content > Sensitive app permissions, or the prompt after upload). Core functionality: "Default SMS handler". Description: "TrekUI Messages is a full SMS and MMS messaging app that users choose as their default SMS handler. It needs SEND_SMS, RECEIVE_SMS, READ_SMS, RECEIVE_MMS and RECEIVE_WAP_PUSH to send, receive, store and display the user\'s text and picture messages, which is its core functionality. It asks to become the default SMS app through Android\'s role request on first use and declares every component Android requires of a default SMS app (SMS_DELIVER and WAP_PUSH_DELIVER receivers, a RESPOND_VIA_MESSAGE service and a SENDTO activity). Messages stay on the device in the system SMS/MMS store; the app sends no message content, contacts or phone numbers to any server (it has no internet permission). READ_CONTACTS only shows contact names next to numbers; READ_PHONE_STATE only lists the SIM cards for choosing which SIM sends."',
             'Play will almost certainly ask for a VIDEO of the SMS features. Stop and tell the owner; they record it (install, the default-SMS prompt, sending and receiving an SMS and a picture message, inline reply). Do not send Messages for review until the declaration is complete.']),
]

SHOT_KINDS = [('phoneScreenshots', 'Phone screenshots', 'Phone'), ('sevenInchScreenshots', '7-inch tablet screenshots', '7-inch tablet'),
              ('tenInchScreenshots', '10-inch tablet screenshots', '10-inch tablet'), ('foldableScreenshots', 'Foldable screenshots', 'Foldable')]


def png_size(p):
    with open(p, 'rb') as f:
        head = f.read(24)
    return struct.unpack('>II', head[16:24])


def meta(app, f):
    return (REPO / 'fastlane/metadata' / app / 'android/en-US' / f).read_text(encoding='utf-8').strip()


def win(rel):
    return WIN + '\\' + rel.replace('/', '\\')


def notes(app):
    p = REPO / 'fastlane/metadata' / app / 'android/en-US/changelogs' / f'{ver}.txt'
    return p.read_text(encoding='utf-8').strip() if p.exists() else f'(missing: fastlane/metadata/{app}/android/en-US/changelogs/{ver}.txt)'


def graphics(a):
    rel = f'fastlane/metadata/{a["key"]}/android/en-US/images'
    out = []
    for f, label in [('icon.png', 'App icon'), ('featureGraphic.png', 'Feature graphic')]:
        w, h = png_size(REPO / rel / f)
        out.append((label, win(f'{rel}/{f}'), f'{w} x {h} PNG', 1))
    for d, label, _ in SHOT_KINDS:
        files = sorted((REPO / rel / d).glob('*.png')) if (REPO / rel / d).exists() else []
        sizes = sorted({'%d x %d' % png_size(p) for p in files})
        out.append((label, win(f'{rel}/{d}') + '\\', f'{len(files)} PNG ({", ".join(sizes) or "none"}), upload in name order', len(files)))
    return out


# ---------------------------------------------------------------------------------------------------------
# docs/STORE_LISTINGS.md
# ---------------------------------------------------------------------------------------------------------
L = []
w = L.append
w(f'# Google Play store listings (release {ver})\n')
w('Everything Google Play asks for, per app, in one place. Generated by `python -I tools/make-play-docs.py '
  f'{ver}` from `fastlane/metadata/` and the answers in that script; edit those, not this file. The Claude in '
  'Chrome prompt that enters it all is [PLAY_CONSOLE_PROMPT.md](PLAY_CONSOLE_PROMPT.md); the general how-to is '
  '[PLAY_STORE_RELEASE_GUIDE.md](PLAY_STORE_RELEASE_GUIDE.md).\n')
w('## Shared by all four apps\n')
w('| Field | Value |\n|---|---|')
for k, v in [('Developer', 'MindAttic LLC (TrekUI is a collaboration with its creator, GunGreenEyes; see [AUTHORS.md](../AUTHORS.md))'),
             ('Price', f'Paid, {PRICE}, no in-app products, no ads'), ('Privacy policy', PRIVACY), ('Website', SITE),
             ('Tester feedback', ISSUES), ('Ads', 'No'), ('Target audience', '18 and over'),
             ('Content rating answers', 'No to violence, sexuality, nudity, profanity, drugs, gambling, digital purchases, unrestricted web, location sharing'),
             ('News / government / financial / health / COVID apps', 'No'), ('Contact email', 'the owner supplies it in Play Console')]:
    w(f'| {k} | {v} |')
w('')
for a in APPS:
    k = a['key']
    w(f'## {a["name"]} (`{a["pkg"]}`)\n')
    w('| Field | Value |\n|---|---|')
    w(f'| App bundle | `{win("dist/" + ver + "/" + a["aab"])}` |')
    w(f'| Category | {a["category"]} |')
    w(f'| Content rating category | {a["rating_cat"]}; users interact: {a["interact"]} |')
    w(f'| App access | {a["access"]} |')
    w('')
    t, s, f = meta(k, 'title.txt'), meta(k, 'short_description.txt'), meta(k, 'full_description.txt')
    w(f'**App name** ({len(t)}/30): {t}\n')
    w(f'**Short description** ({len(s)}/80): {s}\n')
    w(f'**Full description** ({len(f)}/4000):\n')
    w('```text\n' + f + '\n```\n')
    n = notes(k)
    w(f'**Release notes for {ver}** ({len(n)}/500):\n')
    w('```text\n' + n + '\n```\n')
    w('**Data safety**\n')
    for d in a['data_safety']:
        w(f'- {d}')
    w('\n**Permission declarations**\n')
    for d in a['declarations']:
        w(f'- {d}')
    w('\n**Graphics** (all PNG)\n')
    w('| Asset | Path | Size |\n|---|---|---|')
    for label, path, size, _ in graphics(a):
        w(f'| {label} | `{path}` | {size} |')
    w('')
(REPO / 'docs/STORE_LISTINGS.md').write_text('\n'.join(L) + '\n', encoding='utf-8', newline='\n')

# ---------------------------------------------------------------------------------------------------------
# docs/PLAY_CONSOLE_PROMPT.md
# ---------------------------------------------------------------------------------------------------------
P = []
p = P.append
p(f'# Claude in Chrome prompt: put TrekUI {ver} on Google Play\n')
p(f'Generated by `python -I tools/make-play-docs.py {ver}`. Copy everything inside the box below into Claude in '
  'Chrome. It does the typing and clicking; you attach the files it asks for (it names each one with its full '
  'path, and they are also listed in [STORE_LISTINGS.md](STORE_LISTINGS.md)).\n')
p('````text')
p(f'''You are helping me publish FOUR Android apps, the "TrekUI" suite version {ver} by MindAttic LLC, on Google Play, in my own Play Console account, in this Chrome browser. I am signed in. Work in a new tab. All the files are on my PC under {WIN}\\ .

THE FOUR APPS (each is a separate, NEW app in Play Console; set them up one at a time in this order, finish one, report to me, then start the next):
''')
for i, a in enumerate(APPS, 1):
    p(f'  {i}. {a["name"]}  package {a["pkg"]}  bundle {win("dist/" + ver + "/" + a["aab"])}')
p(f'''
All four are PAID apps at {PRICE}, with no in-app products and no ads. Their full answers are in {win("docs/STORE_LISTINGS.md")} (I can open it if you need anything not written here).

GROUND RULES
- Start at https://play.google.com/console . If there is more than one developer account, ask me which one.
- NEVER pay anything, accept payment or merchant terms, change account, identity or payments settings, or delete anything, without asking me first.
- NEVER choose "Make your app free" or set a price of 0 in Monetize > App pricing: a free app can never become paid again. (A temporary $0 SALE is different; see STEP 8.)
- You cannot attach files. Whenever a file picker is needed, stop and tell me exactly which file(s) or folder, using the full paths below. I attach them and say "done"; then check that they appear.
- Never click "Send for review", "Publish", "Start rollout" or "Save and publish" until I say "go" for that app.
- If Play shows an error, a policy warning, a required video or a form not covered here, stop, quote it to me exactly, and ask. Carry on with anything else meanwhile.
- Don't invent answers. Anything not covered here: ask me. Emails (contact, content rating): ask me.
- Save after every page.

OLD DRAFT: an earlier draft app "TrekUI Launcher" with package com.gungreeneyes.trekui may exist from a previous attempt. It is abandoned (nothing was uploaded to it). Do not use it. If its name blocks the new app's name, tell me; I decide whether to delete it.

STEP 1 - CREATE THE APP
- All apps > Create app. App name (exact, from the app sheet), Default language English (United States) - en-US, App, PAID, tick the Developer Program Policies and US export laws declarations, Create app.

STEP 2 - APP CONTENT (Policy and programs > App content, or the Dashboard's "Set up your app")
- Privacy policy: {PRIVACY}
- Ads: No, my app does not contain ads.
- App access: All functionality is available without special access; paste the app sheet's note if there is a box.
- Target audience: 18 and over ONLY. Appeals to children: No.
- News app: No. COVID-19 contact tracing/status: No. Government app: No. Financial features: none. Health: none.
- Content rating questionnaire (ask me for the email): category from the app sheet. Answer NO to violence, sexuality, nudity, profanity, controlled substances, gambling, digital purchases (it is paid up front and sells nothing inside), unrestricted web browsing and sharing location with other users. "Users can interact or exchange content" is on the app sheet. Accept the resulting rating.
- Data safety and permission declarations: exactly as on the app sheet.

STEP 3 - STORE LISTING (Grow users > Store presence > Main store listing)
- App name, short description and full description: copy them EXACTLY from the app sheet (the full description is between the ===== lines).
- Graphics: ask me to attach each asset listed on the app sheet, one group at a time (icon, feature graphic, phone, 7-inch tablet, 10-inch tablet, foldable). Upload screenshots in file-name order (01, 02, ...). Play wants all of them as PNG, the icon 512 x 512 and the feature graphic 1024 x 500; the files already are.
- Save. Then Store settings: category from the app sheet, contact email (ask me), website {SITE}

STEP 4 - PRICE (Monetize with Play > Products > App pricing)
- Set the price: {PRICE} in the default currency; accept Play's converted local prices. Create NO in-app products or subscriptions.
- If Play says a payments (merchant) profile is needed, stop and tell me: I set that up myself.

STEP 5 - CLOSED TESTING TRACK (Test and release > Testing > Closed testing)
- Use "Closed testing - Alpha" (or Create track).
- Countries/regions: Add countries/regions > select ALL > Save.
- Testers: choose Google Groups. Add the Testers Community group address. Get it from my Testers Community dashboard (https://www.testerscommunity.com/ , I am signed in; it is shown in the dashboard and its Instructions tab). Copy the address exactly as the dashboard shows it; if it shows none yet, stop and ask me (never guess an address). Feedback URL or email: {ISSUES} . Save.

STEP 6 - THE RELEASE (same closed track > Create new release)
- Play App Signing: accept the default (Google manages the app signing key). The bundle is signed with my upload key.
- Ask me to attach the app bundle (path on the app sheet). When it is processed, check: package name = the app sheet's package, version code = {ver}. If either differs, STOP.
- Release name: {ver}
- Release notes: exactly the app sheet's, in the form
  <en-US>
  (notes)
  </en-US>
- Next. Read me every error and warning (warnings are usually fine; errors are not).

STEP 7 - REVIEW
- Open Publishing overview. Tell me what is still incomplete, the errors and warnings, and what is about to go out. WAIT for my "go", then "Send changes for review". If Managed publishing is on, tell me.

STEP 8 - TESTERS COMMUNITY (only once Play shows the closed test as available, after review)
- Closed testing > Testers: copy the opt-in link ("Join on the web") and the Play Store link https://play.google.com/store/apps/details?id=<package>.
- In my Testers Community dashboard: start a test for this app (use my existing credits/plan; if the balance does not cover all four apps, tell me what it has and ask how to split it). Give it the app name, package name, opt-in link and Play link, and anything else its form asks that is on the app sheet. Do not pay for anything new without asking me.
- Paid apps: Google makes closed testers BUY a paid app. So the testers can install it free, run a $0 SALE timed to the test start: Monetize with Play > Products > App pricing > Sales tab > Create sale; name "Testers Community {ver}", sale price 0 in the default currency, ALL countries, start now, the longest duration allowed (7 days). A sale is temporary; the price goes back to {PRICE} by itself. Never use "Make your app free" instead. If Play will not allow a sale yet (for example before the app is in production), stop and tell me.
- Tell me the date the test started. The 14 days run from when the 12th tester opted in; leave them opted in, and do not remove the group.

APP SHEETS
''')
for i, a in enumerate(APPS, 1):
    k = a['key']
    p('=' * 100)
    p(f'APP {i} - {a["name"]}' + ('   (do this one LAST: its SMS declaration needs a video)' if k == 'messages' else ''))
    p('=' * 100)
    p(f'- App name: {meta(k, "title.txt")}')
    p(f'- Package: {a["pkg"]}')
    p(f'- App bundle (I attach it): {win("dist/" + ver + "/" + a["aab"])}')
    p(f'- Category: {a["category"]}')
    p(f'- Content rating category: {a["rating_cat"]}. Users can interact or exchange content: {a["interact"]}.')
    p(f'- App access note: {a["access"]}')
    p('- Graphics (I attach them; full paths):')
    for label, path, size, count in graphics(a):
        p(f'    {label}: {path}  [{size}]')
    p(f'- Short description:\n{meta(k, "short_description.txt")}')
    p('- Full description (copy everything between the ===== lines):\n=====\n' + meta(k, 'full_description.txt') + '\n=====')
    p('- Data safety:')
    for d in a['data_safety']:
        p(f'    - {d}')
    p('- Permission declarations:')
    for d in a['declarations']:
        p(f'    - {d}')
    p(f'- Release notes:\n{notes(k)}\n')
p('''WHEN ALL FOUR ARE DONE
Give me a table: app, created as Paid?, price set?, App content complete?, listing complete (with screenshot counts)?, bundle uploaded (version code)?, sent for review?, Testers Community started?, $0 sale running (end date)?, and what is waiting on me (videos, emails, payments profile, errors).''')
p('````')
p('')
p('## What only you can do\n')
p('- **Attach files** when Chrome asks. Every path is above and in [STORE_LISTINGS.md](STORE_LISTINGS.md).')
p('- **Payments profile** (Play Console > Setup > Payments profile): needed before a paid app can be published.')
p('- **Videos** Play may ask for: the Messages SMS declaration, possibly the launcher\'s accessibility (LOCK SCREEN) use.')
p('- **Emails** for the contact address and the content rating questionnaire.')
p('- **"go"** before each app is sent for review.')
p('')
p('## After the 14-day test\n')
p('Play Console > Dashboard > "Apply for production" asks about the test (who tested, what feedback, what changed). '
  'Testers Community provides draft answers in its dashboard. Then ship to production with '
  '`scripts/release/ship.sh --track production` (the owner must say "production"; see [RELEASE.md](RELEASE.md)).')
(REPO / 'docs/PLAY_CONSOLE_PROMPT.md').write_text('\n'.join(P) + '\n', encoding='utf-8', newline='\n')
print('wrote docs/STORE_LISTINGS.md and docs/PLAY_CONSOLE_PROMPT.md')
