<#
.SYNOPSIS
  Captures the Google Play screenshots of the three companion apps (Messages, Keyboard, Lock Screen) on
  one emulator: phone, 7-inch tablet, 10-inch tablet or foldable.

.DESCRIPTION
    pwsh scripts/capture/store-shots.ps1 -Avd trekui_pixel_7_api37.0 -Kind phone
    pwsh scripts/capture/store-shots.ps1 -Avd trekui_tablet_7in_api37.0 -Kind tablet7
    pwsh scripts/capture/store-shots.ps1 -Avd trekui_pixel_tablet_api37.0 -Kind tablet10
    pwsh scripts/capture/store-shots.ps1 -Avd trekui_pixel_fold_api37.0 -Kind fold

  Steps:
  - Cold-boot the AVD headless with wiped data. It must be a google_apis image, because `adb root` writes
    the demo data and each app's settings.
  - Clean status bar (demo mode).
  - Install the PRODUCTION release APKs of the companions, so the screens show the store names, not
    "Dev". Build them first with `gradlew :messages:assembleProductionRelease :keyboard:... :lockscreen:...`.
  - Seed demo contacts and SMS history.
  - Make Messages the default SMS app, turn on the keyboard and give Lock Screen notification access.
  - Open each screen by intent (no coordinate taps, so every screen size works) and save the raw
    captures to <OutDir>/<app>/<NN>-<name>.png.
  - Fold only: also capture the folded outer screen.
  scripts/release/fill-store-shots.py then pads the captures to Play's aspect ratios and copies them into
  fastlane/metadata/<app>/android/en-US/images/. The demo people and messages are invented.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)] [string]$Avd,
    [Parameter(Mandatory)] [ValidateSet('phone', 'tablet7', 'tablet10', 'fold')] [string]$Kind,
    [string]$OutDir = '',
    [int]$Port = 5600,
    [string]$SdkRoot = $(if ($env:ANDROID_SDK_ROOT) { $env:ANDROID_SDK_ROOT } else { 'D:\Android\Sdk' }),
    [string]$Gpu = 'host',
    [switch]$KeepRunning
)
$ErrorActionPreference = 'Continue'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
if (-not $OutDir) { $OutDir = Join-Path $root "assets/store-shots/$Kind" }
$serial = "emulator-$Port"
$adb = Join-Path $SdkRoot 'platform-tools/adb.exe'
$emulator = Join-Path $SdkRoot 'emulator/emulator.exe'
$M = 'com.mindattic.trekui.messages'; $K = 'com.mindattic.trekui.keyboard'; $L = 'com.mindattic.trekui.lockscreen'

function Log($m) { Write-Host ("[{0:HH:mm:ss}] {1}" -f (Get-Date), $m) }
function A { & $adb -s $serial @args 2>&1 }
function Sh([string]$c) {
    $out = (& $adb -s $serial shell $c 2>&1) -join "`n"
    if ($script:Booted -and $out -match "device '$serial' not found|no devices/emulators found") { throw "the emulator went away ($serial)" }
    $out
}
function Pause-Ui([double]$s = 2.5) { Start-Sleep -Milliseconds ([int]($s * 1000)) }

<# A slow emulator can show "System UI isn't responding" over the app; this answers Wait until it is gone. #>
function Clear-NotResponding {
    for ($i = 0; $i -lt 4; $i++) {
        Sh 'uiautomator dump /data/local/tmp/anr.xml' | Out-Null
        $xml = Sh 'cat /data/local/tmp/anr.xml'
        if ($xml -notmatch "isn.t responding") { return }
        $m = [regex]::Match($xml, 'text="Wait"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"')
        if ($m.Success) {
            $x = ([int]$m.Groups[1].Value + [int]$m.Groups[3].Value) / 2; $y = ([int]$m.Groups[2].Value + [int]$m.Groups[4].Value) / 2
            Log '  answered Wait on a not-responding dialog'
            Sh "input tap $x $y" | Out-Null
        } else { Sh 'input keyevent 4' | Out-Null }
        Pause-Ui 3
        Enter-DemoMode
    }
}

<# Saves the screen as <OutDir>/<app>/<name>.png. #>
function Shot([string]$app, [string]$name) {
    $dir = Join-Path $OutDir $app
    New-Item -ItemType Directory -Force $dir | Out-Null
    Clear-NotResponding
    Sh 'screencap -p /data/local/tmp/shot.png' | Out-Null
    A pull /data/local/tmp/shot.png (Join-Path $dir "$name.png") | Out-Null
    Log "  shot $app/$name"
}

<# Taps the centre of the first or last text field on screen (uiautomator), so the keyboard opens. #>
function Tap-Field([switch]$First) {
    Sh 'uiautomator dump /data/local/tmp/ui.xml' | Out-Null
    $xml = Sh 'cat /data/local/tmp/ui.xml'
    $m = [regex]::Matches($xml, 'class="android\.widget\.EditText"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"')
    if ($m.Count -eq 0) { Log '  no text field found'; return }
    $g = if ($First) { $m[0].Groups } else { $m[$m.Count - 1].Groups }
    $x = ([int]$g[1].Value + [int]$g[3].Value) / 2; $y = ([int]$g[2].Value + [int]$g[4].Value) / 2
    Sh "input tap $x $y" | Out-Null
    Pause-Ui 2
}

<# Writes an app's look settings ("trekui" SharedPreferences) as root; the app is stopped first. #>
function Enter-DemoMode {
    # A clean status bar (10:47, full battery and signal); re-sent per phase in case SystemUI was not ready yet.
    foreach ($c in @('am broadcast -a com.android.systemui.demo -e command enter',
            'am broadcast -a com.android.systemui.demo -e command clock -e hhmm 1047',
            'am broadcast -a com.android.systemui.demo -e command battery -e level 100 -e plugged false',
            'am broadcast -a com.android.systemui.demo -e command network -e mobile show -e level 4 -e datatype lte',
            'am broadcast -a com.android.systemui.demo -e command network -e wifi show -e level 4',
            'am broadcast -a com.android.systemui.demo -e command notifications -e visible false')) { Sh $c | Out-Null }
}
function Unlock { Enter-DemoMode;Sh 'locksettings set-disabled true' | Out-Null; Sh 'input keyevent 224' | Out-Null; Sh 'input keyevent 82' | Out-Null; Sh 'wm dismiss-keyguard' | Out-Null; Pause-Ui 1.5 }
function Hide-SystemNotices {
    # Only TrekUI's own notifications on the wake screen: Android's and SystemUI's notices (serial console,
    # physical keyboard, virtual SD card) are snoozed.
    foreach ($key in ((Sh 'cmd notification list') -split "`n" | Where-Object { $_ -match '^\s*-?\d+\|' -and $_ -notmatch 'com\.mindattic' })) {
        Sh "cmd notification snooze --for 36000000 '$($key.Trim())'" | Out-Null
    }
}
function Set-Look([string]$pkg, [int]$faction, [int]$theme = 0) {
    $key = if ($faction -eq 0) { 'theme' } else { "theme$faction" }
    $xml = "<?xml version='1.0' encoding='utf-8' standalone='yes' ?><map><int name=`"faction`" value=`"$faction`" /><int name=`"$key`" value=`"$theme`" /></map>"
    $tmp = Join-Path $env:TEMP 'trekui-look.xml'
    [IO.File]::WriteAllText($tmp, $xml)
    A push $tmp /data/local/tmp/trekui.xml | Out-Null
    Sh "am force-stop $pkg" | Out-Null
    $d = "/data/data/$pkg"
    Sh "mkdir -p $d/shared_prefs && cp /data/local/tmp/trekui.xml $d/shared_prefs/trekui.xml && chown -R `$(stat -c %u:%g $d) $d/shared_prefs && chmod 660 $d/shared_prefs/trekui.xml && restorecon -R $d/shared_prefs" | Out-Null
}

# ---- boot ------------------------------------------------------------------------------------------------
$apks = @{
    $M = Join-Path $root 'messages/build/outputs/apk/production/release/messages-production-release.apk'
    $K = Join-Path $root 'keyboard/build/outputs/apk/production/release/keyboard-production-release.apk'
    $L = Join-Path $root 'lockscreen/build/outputs/apk/production/release/lockscreen-production-release.apk'
}
foreach ($p in $apks.Values) { if (-not (Test-Path $p)) { throw "missing $p - build the production release APKs first" } }

# Only one emulator per port: two on the same port take turns answering adb, and each run sees the other vanish.
Get-CimInstance Win32_Process -Filter "Name='emulator.exe'" | Where-Object { $_.CommandLine -match "-port $Port\b" } |
    ForEach-Object { Log "stopping an emulator already on port $Port"; Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
Start-Sleep 3
$script:Booted = $false
Log "booting $Avd on $serial"
$emu = Start-Process -FilePath $emulator -PassThru -WindowStyle Hidden -ArgumentList @(
    '-avd', $Avd, '-port', "$Port", '-no-window', '-no-audio', '-no-boot-anim', '-no-snapshot', '-wipe-data',
    '-gpu', $Gpu, '-memory', '3072')
$deadline = (Get-Date).AddMinutes(12)
do {
    Start-Sleep 5
    if ($emu.HasExited) { throw "emulator exited ($($emu.ExitCode))" }
    $b = (Sh 'getprop sys.boot_completed').Trim()
} until ($b -eq '1' -or (Get-Date) -gt $deadline)
if ($b -ne '1') { throw 'boot timed out' }
A root | Out-Null; Start-Sleep 4; A wait-for-device | Out-Null
Log 'booted, rooted'
$script:Booted = $true
# Whatever fails from here on, the emulator does not outlive the run (unless -KeepRunning).
trap {
    if (-not $KeepRunning -and $emu -and -not $emu.HasExited) { & $adb -s $serial emu kill 2>&1 | Out-Null; Start-Sleep 3; Stop-Process -Id $emu.Id -Force -ErrorAction SilentlyContinue }
    break
}

foreach ($c in @('settings put global window_animation_scale 0', 'settings put global transition_animation_scale 0',
        'settings put global animator_duration_scale 0', 'svc power stayon true',
        'settings put system screen_off_timeout 1800000', 'settings put secure show_ime_with_hard_keyboard 1',
        'settings put global sysui_demo_allowed 1', 'settings put global hide_error_dialogs 1', 'settings put global heads_up_notifications_enabled 0',
        'settings put secure lock_screen_lock_after_timeout 0', 'locksettings set-disabled true',
        'am broadcast -a com.android.systemui.demo -e command enter',
        'am broadcast -a com.android.systemui.demo -e command clock -e hhmm 1047',
        'am broadcast -a com.android.systemui.demo -e command battery -e level 100 -e plugged false',
        'am broadcast -a com.android.systemui.demo -e command network -e mobile show -e level 4 -e datatype lte',
        'am broadcast -a com.android.systemui.demo -e command network -e wifi show -e level 4',
        'am broadcast -a com.android.systemui.demo -e command notifications -e visible false',
        'input keyevent 224', 'wm dismiss-keyguard')) { Sh $c | Out-Null }

foreach ($p in $apks.Keys) { Log "install $p"; A install -r -g $apks[$p] | Out-Null }

# ---- demo data -------------------------------------------------------------------------------------------
$people = [ordered]@{ '5550142' = 'Vela Okoro'; '5550111' = 'Dr. Isa Marlow'; '5550123' = 'Engineering Bay'; '5550177' = 'Teo Raines' }
foreach ($num in $people.Keys) {
    Sh "content insert --uri content://com.android.contacts/raw_contacts --bind account_type:n: --bind account_name:n:" | Out-Null
    $rid = ((Sh "content query --uri content://com.android.contacts/raw_contacts --projection _id --sort '_id DESC'") -split "`n" | Select-Object -First 1) -replace '.*_id=(\d+).*', '$1'
    Sh "content insert --uri content://com.android.contacts/data --bind raw_contact_id:i:$rid --bind mimetype:s:vnd.android.cursor.item/name --bind data1:s:'$($people[$num])'" | Out-Null
    Sh "content insert --uri content://com.android.contacts/data --bind raw_contact_id:i:$rid --bind mimetype:s:vnd.android.cursor.item/phone_v2 --bind data1:s:$num --bind data2:i:2" | Out-Null
}
$now = [DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()
# type 1 = received, 2 = sent (status 0 = delivered); oldest first
$thread = @(
    @(1, '5550142', 'Sensor sweep of the nebula is complete. Sending the readings to your console now.', 26),
    @(2, '5550142', 'Thanks. Anything unusual in the readings?', 20),
    @(1, '5550142', 'A faint signal near the inner ring, repeating every 42 seconds.', 19),
    @(2, '5550142', 'Log it and keep the array pointed there. I will be on the bridge in ten.', 18),
    @(1, '5550142', 'Copy that. I will have the plot ready when you arrive.', 17),
    @(1, '5550177', 'Dinner at the observation lounge tonight? The rings should be out.', 9),
    @(1, '5550123', 'Reactor diagnostics finished. All systems nominal, coolant flow steady.', 6),
    @(1, '5550111', 'Your yearly checkup is due this week. Medical bay is open from 0800.', 4))
foreach ($t in $thread) {
    $date = $now - [int64]$t[3] * 60000
    $body = $t[2] -replace "'", ''
    Sh "content insert --uri content://sms --bind address:s:$($t[1]) --bind body:s:'$body' --bind type:i:$($t[0]) --bind date:l:$date --bind read:i:1 --bind status:i:0" | Out-Null
}
Sh "content insert --uri content://com.android.blockednumber/blocked --bind original_number:s:5550199" | Out-Null

Sh "cmd role add-role-holder android.app.role.SMS $M 0" | Out-Null
$ime = ((Sh 'ime list -a -s') -split "`n" | Where-Object { $_ -like "$K/*" } | Select-Object -First 1).Trim()
Log "keyboard id: $ime"
Sh "ime enable $ime" | Out-Null
Sh "ime set $ime" | Out-Null
function Use-TrekKeyboard {
    # `ime set` alone does not always stick on new Android versions; the secure settings make it the default.
    $enabled = (Sh 'settings get secure enabled_input_methods').Trim()
    if ($enabled -notlike "*$ime*") { Sh "settings put secure enabled_input_methods '$(if ($enabled -and $enabled -ne 'null') { "$enabled`:$ime" } else { $ime })'" | Out-Null }
    Sh "settings put secure default_input_method $ime" | Out-Null
    Sh "ime set $ime" | Out-Null
    Log "input method: $((Sh 'settings get secure default_input_method').Trim())"
}
Use-TrekKeyboard
Sh "cmd notification allow_listener $L/$L.LockListener" | Out-Null
Sh "appops set $L SYSTEM_ALERT_WINDOW allow" | Out-Null
foreach ($p in $M, $K, $L) { Set-Look $p 0 0 }

# Two live incoming texts: unread badges in the list and notifications for the wake screen.
A emu sms send 5550199 'Congratulations, you have won a free trip to the outer colonies. Reply YES.' | Out-Null
Pause-Ui 2
A emu sms send 5550142 'Signal source located. Meet me in the astrometrics lab.' | Out-Null
Pause-Ui 4

Unlock
# ---- Messages --------------------------------------------------------------------------------------------
Log 'Messages'
Sh "am start -W -n $M/.ConversationListActivity" | Out-Null; Pause-Ui 3; Shot messages '01-list'
Sh "am start -W -a android.intent.action.SENDTO -d smsto:5550142 -p $M" | Out-Null; Pause-Ui 3
Sh 'input keyevent 111' | Out-Null; Pause-Ui 1.5; Shot messages '02-thread'
Sh "am start -W -n $M/.BlockedActivity" | Out-Null; Pause-Ui 3; Shot messages '03-blocked'
Sh "am force-stop $M" | Out-Null
Sh "am start -W -a android.intent.action.SENDTO -d smsto:5550187 --es sms_body 'On my way. Save me a seat by the viewport.' -p $M" | Out-Null
Use-TrekKeyboard; Pause-Ui 3; Tap-Field; Shot messages '04-new-message'

# ---- Keyboard --------------------------------------------------------------------------------------------
Log 'Keyboard'; Use-TrekKeyboard
Sh "am force-stop $M" | Out-Null
Sh "am start -W -a android.intent.action.SENDTO -d smsto:5550142 --es sms_body 'Great work. Forward it to the science te' -p $M" | Out-Null
Pause-Ui 4; Tap-Field; Pause-Ui 2; Shot keyboard '01-typing'   # the thread can still be drawing when the keyboard opens
Sh "am force-stop $M" | Out-Null
Sh "am start -W -a android.intent.action.SENDTO -d smsto: -p $M" | Out-Null; Pause-Ui 3; Tap-Field -First; Shot keyboard '02-phone-pad'
Sh "am start -W -n $K/.KeyboardSettingsActivity" | Out-Null; Pause-Ui 3; Tap-Field -First; Shot keyboard '03-settings'
Set-Look $K 1 0; Set-Look $M 1 0; Use-TrekKeyboard
Sh "am start -W -a android.intent.action.SENDTO -d smsto:5550142 --es sms_body 'Hailing frequencies open' -p $M" | Out-Null
Pause-Ui 3; Tap-Field; Pause-Ui 2; Sh 'input keyevent 111' | Out-Null; Pause-Ui 1; Tap-Field; Shot keyboard '04-imperial'   # the restyled keyboard restarts, so a second tap brings it up
Set-Look $K 0 0; Set-Look $M 0 0
Sh "am force-stop $M" | Out-Null

# ---- Lock Screen -----------------------------------------------------------------------------------------
Log 'Lock Screen'
Unlock; Sh "am start -W -n $L/.SettingsActivity" | Out-Null; Pause-Ui 6; Shot lockscreen '04-settings'
Sh "am force-stop $L" | Out-Null
Hide-SystemNotices
A emu sms send 5550142 'Signal source located. Meet me in the astrometrics lab.' | Out-Null; Pause-Ui 3; Enter-DemoMode
Sh 'locksettings set-disabled false' | Out-Null
$looks = @(@(0, 0, '01-wake-command'), @(0, 1, '02-wake-command-blue'), @(1, 0, '03-wake-imperial'))
foreach ($look in $looks) {
    Set-Look $L $look[0] $look[1]
    Sh 'input keyevent 26' | Out-Null; Pause-Ui 3       # power: the screen goes off and the phone locks
    Sh 'input keyevent 26' | Out-Null; Pause-Ui 5       # power again: the wake screen comes up over the keyguard
    Shot lockscreen $look[2]
}
Unlock

# ---- Folded outer screen (fold only) ---------------------------------------------------------------------
if ($Kind -eq 'fold') {
    Log 'folding'
    A emu fold | Out-Null; Pause-Ui 5
    Unlock   # folding turns the screen off and locks the phone
    Sh "am start -W -n $M/.ConversationListActivity" | Out-Null; Pause-Ui 3; Shot messages '90-outer'
    Sh "am force-stop $M" | Out-Null
    Use-TrekKeyboard   # folding can bring the system keyboard back
    Sh "am start -W -a android.intent.action.SENDTO -d smsto:5550142 --es sms_body 'Great work' -p $M" | Out-Null
    Pause-Ui 3; Tap-Field; Shot keyboard '90-outer'
    Sh "am force-stop $M" | Out-Null; Sh 'input keyevent 3' | Out-Null; Pause-Ui 2   # an open thread would swallow the new message's notification
    Hide-SystemNotices
    A emu sms send 5550142 'Signal source located. Meet me in the astrometrics lab.' | Out-Null; Pause-Ui 3
    Sh 'locksettings set-disabled false' | Out-Null
    Sh 'input keyevent 26' | Out-Null; Pause-Ui 3; Sh 'input keyevent 26' | Out-Null; Pause-Ui 5
    Shot lockscreen '90-outer'
    A emu unfold | Out-Null
}

if (-not $KeepRunning) { Log 'stopping emulator'; A emu kill | Out-Null }
Log "done: $OutDir"
