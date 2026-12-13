# Privacy Policy: TrekUI apps

*Effective: 13 December 2026. Applies to the four TrekUI apps for Android and their test (`.dev`) builds:*

- *TrekUI Launcher (`com.gungreeneyes.trekui`), covered by every section up to "Companion apps";*
- *TrekUI Messages (`com.gungreeneyes.trekui.messages`), TrekUI Keyboard (`com.gungreeneyes.trekui.keyboard`) and TrekUI Lock Screen (`com.gungreeneyes.trekui.lockscreen`), covered in "[Companion apps](#companion-apps)" and by "Children", "Changes" and "Contact".*

TrekUI Launcher is a home-screen app. It was built to keep your data on your phone.

- **We do not collect, store or sell personal data.** There is no developer server that receives data from the app, no user account, no analytics, no advertising, no crash-reporting SDK and no tracking identifier. The one developer address the app reads from is a static folder of the app's own sounds (below).
- **Your settings stay on your device.** Your layout, settings and sounds live in the app's private storage on your device.
- **Every network request is listed below, and all but one are ones you turned on.** The exception is a check, at most once a day, for updated versions of the app's own sounds. All of them use encrypted HTTPS, except commands to Govee lights on your own Wi-Fi and, if you choose an `http://…local` address, your own Home Assistant on your home network.
- **Sounds.** The app downloads its own sound files from mindattic.com and, only if you opt in (DOWNLOAD SOUND LIBRARY), recordings from the public sources listed in the app. No personal data is sent: each download is a plain HTTPS GET, so the server sees your IP address as with any web request.

## What the app reads on your device, and why

The app reads the following on your phone to show it to you. **None of it is transmitted anywhere.**

| Data | Why | Permission |
|---|---|---|
| Installed apps | App drawer, search, home tiles | none (Android's launcher API) |
| Contacts | console dialer: contact matching and the CONTACTS tab | Contacts, optional, asked for on first use |
| Call history | console dialer RECENTS tab, in builds that include it | Call logs, optional, asked for on first use |
| Calendar events (next 7 days) | Schedule panel | Calendar, optional, asked for when you tap Grant |
| Approximate location | Weather for where you are, if you choose "device location" | Approximate location, optional |
| Media sessions and notifications | Track title and artwork in the media panel; the notification list in the console shade (with REPLY, which sends your text only to the app that posted the notification); unread counts on home tiles | Notification access, optional, you turn it on in Android settings. Nothing is stored or logged; counts are kept in memory only. |
| Battery, CPU, memory, storage, network rate | Power and Systems panels | none |

Placing calls: if you allow "make phone calls", the console dialer places calls directly. Otherwise it hands the number to your phone app. Emergency numbers always go through your phone app.

## Network connections

| When | Where to | What is sent | Why |
|---|---|---|---|
| Weather panel is on: at most every 30 minutes while the home screen is visible, or when you tap REFRESH NOW | **Open-Meteo**: `api.open-meteo.com` | Latitude and longitude: your approximate location or the city you chose. Nothing that identifies you. | Current weather and forecast |
| You search for a city in weather settings | **Open-Meteo Geocoding**: `geocoding-api.open-meteo.com` | The city name you typed, and your language | Find the city's coordinates |
| You set up and use Govee lights | Your Govee lights on your **local Wi-Fi** (UDP multicast, LAN API) and, if you entered a Govee API key, **Govee's cloud API** (`openapi.api.govee.com`) | On/off commands and device IDs; your Govee API key, sent to Govee only | Turn your lights on and off |
| You set up and use Home Assistant | **Your own Home Assistant** at the address you enter (HTTPS, or plain HTTP only to a `.local` / `.home.arpa` name on your home network) | Your long-lived access token; entity lists, states and commands | Control your lights, switches, climate, scenes and scripts |
| You link and use a Nest thermostat | **Google** (`www.googleapis.com` OAuth, `smartdevicemanagement.googleapis.com`) | The OAuth authorisation code and tokens from your own Google Device Access project; thermostat readings and commands | Read and set your thermostat |
| Automatically, at most once a day while the home screen is used, and when you open settings | **mindattic.com** (`mindattic.com/gungreeneyes/trekui/sfx/`), a static file folder run by the developer | A plain HTTPS GET for `manifest.json` and any changed sound file: no identifier, no account, no analytics. Like any web server, it sees your IP address in its access log. | Fix or add the app's own (synthesized) sounds without an app update |
| You tap DOWNLOAD SOUND LIBRARY | The public web pages listed in the app's sound catalogue and GitHub | Ordinary HTTPS downloads; no personal data | Fetch sound clips, which are then processed and kept on your device |
| You buy or restore the unlock | **Google Play** (Play Billing) | Handled by Google Play under [Google's privacy policy](https://policies.google.com/privacy). The app receives only whether you own the unlock. | One-time $0.99 unlock |
| You tap a web search or a link | Your browser | Whatever you search for, handled by your browser | Web search hand-off |

The Govee API key, the Nest tokens and the Home Assistant token are stored only in the app's private storage on your device (the Home Assistant address and token are also excluded from Android backup and layout export). They are sent only to Govee or Google respectively, when you use those devices.

Open-Meteo, Govee and Google have their own privacy policies: [Open-Meteo](https://open-meteo.com/en/terms), [Govee](https://www.govee.com/policies/privacy-policy) and [Google](https://policies.google.com/privacy).

## Storage, backup and deletion

- **On your device.** Your settings, layout and licence state are stored in the app's private storage.
- **Android backup.** If you have Android backup turned on, Android may include the settings in your device backup to your Google account, encrypted by Android. Downloaded and imported sound files are excluded from backup and device transfer.
- **Deleting your data.** Clear the app's storage (**Settings › Apps › TrekUI › Storage › Clear data**) or uninstall the app. Because there is no account or server, there is nothing else to delete and nothing for us to hand over.
- **Exported files.** If you export your layout or app art, the file goes where you save it, and you control it.

## Companion apps

None of the companion apps has a developer server, account, analytics, advertising, crash-reporting SDK or tracking identifier. Each one stores its settings in its own private storage, with Android backup turned off. Uninstalling an app deletes everything it stored. The one-time unlock is bought through **Google Play** (Play Billing), handled under [Google's privacy policy](https://policies.google.com/privacy); one purchase unlocks every TrekUI app, which the apps check with each other on the device through a permission only apps signed by the same developer can hold.

### TrekUI Messages

TrekUI Messages is an SMS and MMS app that you choose as your default messaging app.

| Data | Why | Where it goes |
|---|---|---|
| Your text and picture messages (SMS/MMS) | Send, receive, store and show your conversations, which is what the app is for | Kept in Android's own message store on your device. Messages travel only through your mobile carrier, as with any messaging app; picture messages use your carrier's MMS service over mobile data. Never sent to the developer or anyone else. |
| Contacts | Show names next to phone numbers and pick recipients | Read on the device only |
| Phone state (your SIM cards) | Choose which SIM sends a message | Read on the device only |
| Notifications | Show incoming messages, with inline reply | On the device only |

Message content, contacts and phone numbers are never sent to any server. Apart from your carrier, the app's only network use is Google Play Billing. To delete your messages, delete them in the app (or any messaging app) or clear the system message store; uninstalling the app removes its own settings.

### TrekUI Keyboard

TrekUI Keyboard is an on-screen keyboard. **It has no internet permission, so nothing you type can leave your device through it.**

- Keystrokes go straight to the app you are typing in; they are not logged.
- To suggest words, it keeps a list of words you type often (the word and a use count only, no context or times, at most 3000 words) in its private storage, excluded from backup. Nothing is learned in password fields, incognito or private fields, or fields that ask for no suggestions. **FORGET LEARNED WORDS** in its settings deletes the list.
- It can read your personal dictionary on the device to improve suggestions, only while it is your current keyboard, and never changes it.
- Android shows a standard notice when you turn on any keyboard, saying it "may be able to collect all the text you type"; this keyboard cannot send it anywhere.
- Buying or restoring the unlock goes through the Google Play Store app on your device.

### TrekUI Lock Screen

TrekUI Lock Screen shows a console "wake screen" over your lock screen. Unlocking always uses your phone's own PIN, pattern, password or biometric.

| Data | Why | Where it goes |
|---|---|---|
| Notifications (with notification access, which you turn on) | Notice when the screen turns on, and list your notifications on the wake screen; private notifications show only the app name unless you choose otherwise | Read on the device only, held in memory while shown, never stored or sent |
| Media sessions | Show what is playing, with play/pause and skip | On the device only |
| Battery level and the time | Shown on the wake screen | On the device only |

"Display over other apps", if you allow it, only lets the wake screen appear when the screen turns on. The app's only network use is Google Play Billing.

## Children

The TrekUI apps are not directed at children. They are intended for adults (18+). We do not knowingly collect any information from anyone, including children.

## Changes

If this policy changes, the new version will be published at this address with a new effective date. The history is in the project's [Git repository](https://github.com/GunGreenEyes/TrekUI/commits/main/PRIVACY.md).

## Contact

For questions about privacy, open an issue at <https://github.com/GunGreenEyes/TrekUI/issues>, or use the developer contact email shown on the Google Play listing.

*The TrekUI apps are independent apps with no third-party sponsors.*
