package com.gungreeneyes.trekui.core

import android.content.Context
import android.content.pm.PackageManager
import android.net.Uri

/**
 * Reads the launcher's [SuiteProvider]: its interface / sub-theme / sound-set choice and its LOCK SCREEN
 * switch, which the companion apps follow. The launcher only counts when it is signed with this app's key
 * and actually owns the provider authority, so a look-alike package installed from elsewhere is never read.
 * Every call blocks; callers run it off the main thread.
 */
object SuiteClient {
    /** The launcher's published theme choice, or null (not installed, untrusted, or no answer). Blocking. */
    @JvmStatic
    fun launcherTheme(context: Context): SuiteTheme? {
        val launcher = SuiteContract.launcherPackage(context.packageName)
        if (launcher == context.packageName) return null
        return SuiteContract.parseTheme(query(context, launcher, SuiteContract.PATH_THEME))
    }

    /**
     * The launcher's SUITE › LOCK SCREEN switch: TRUE / FALSE, or null when the launcher is absent,
     * untrusted or too old to publish it (the wake screen then follows its own setting). Blocking.
     */
    @JvmStatic
    fun launcherLockscreenEnabled(context: Context): Boolean? {
        val launcher = SuiteContract.launcherPackage(context.packageName)
        if (launcher == context.packageName) return null
        return SuiteContract.parseLockscreen(query(context, launcher, SuiteContract.PATH_LOCKSCREEN))
    }

    /** One row of `pkg`'s suite provider at `path`, or null when it can't be trusted or read. */
    @JvmStatic
    internal fun query(context: Context, pkg: String, path: String): Map<String, String?>? {
        if (!trusted(context, pkg)) return null
        return try {
            context.contentResolver.query(
                Uri.parse(SuiteContract.uriString(pkg, path)), null, null, null, null,
            )?.use { c ->
                if (!c.moveToFirst()) return null
                HashMap<String, String?>().apply {
                    for (i in 0 until c.columnCount) put(c.getColumnName(i), c.getString(i))
                }
            }
        } catch (e: RuntimeException) {
            null // permission denied, provider crashed or went away: no answer
        }
    }

    /** True if `pkg` is installed, signed with our key, and is the one serving its suite authority. */
    private fun trusted(context: Context, pkg: String): Boolean {
        val pm = context.packageManager
        return try {
            if (pm.checkSignatures(context.packageName, pkg) != PackageManager.SIGNATURE_MATCH) return false
            val info = pm.resolveContentProvider(SuiteContract.authority(pkg), 0)
            info != null && pkg == info.packageName
        } catch (e: RuntimeException) {
            false
        }
    }
}
