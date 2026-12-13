package com.mindattic.trekui.keyboard

import android.app.Application
import com.mindattic.trekui.KeyboardLook

/**
 * TrekUI Keyboard's Application: applies the launcher's last known interface before the keyboard first
 * draws, and sets the keyboard's own sound defaults (synthesized clicks).
 */
class KeyboardApp : Application() {
    override fun onCreate() {
        super.onCreate()
        KeyboardTheme.applyCached(this)
        KeyboardLook.ensureSoundDefaults(this)
    }
}
