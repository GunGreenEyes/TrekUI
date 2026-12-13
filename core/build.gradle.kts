// :core - the shared TrekUI library every TrekUI app (launcher, Messages, Keyboard, Lock Screen) builds on:
// interface/theme model (Skin, Palette, Era, TrekPrefs), Canvas drawing helpers (Ui, ConsoleFrame/Card/Dialog,
// Imperial/Collective/Era draw code), ScreenMetrics, fonts and glyphs, Sfx + synth sounds + the
// downloadable sound library and the suite contract (SuiteContract / SuiteClient / SuiteProvider). No
// product flavors and no licensing: every TrekUI app is sold up front on Google Play. The shared setup is the
// trekui.android.library convention in build-logic/.
plugins {
    alias(libs.plugins.trekui.android.library)
}

android {
    namespace = "com.gungreeneyes.trekui.core"

    defaultConfig {
        consumerProguardFiles("consumer-rules.pro")
    }

    testOptions {
        unitTests.isIncludeAndroidResources = true
    }
}

dependencies {
    // api: apps call ScreenMetrics (androidx.window) types directly.
    api(libs.androidx.window)

    testImplementation(libs.junit)
    testImplementation(libs.truth)
    testImplementation(libs.orgjson) // real org.json on the JVM (android.jar only stubs it)
}
