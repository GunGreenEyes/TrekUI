package com.gungreeneyes.trekui.lockscreen

import android.app.Application

/**
 * TrekUI Lock Screen's Application: applies the launcher's last known interface before the first frame
 * draws.
 */
class LockApp : Application() {
    override fun onCreate() {
        super.onCreate()
        LockTheme.applyCached(this)
    }
}
