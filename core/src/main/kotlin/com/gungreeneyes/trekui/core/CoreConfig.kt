package com.gungreeneyes.trekui.core

/**
 * Build-wide values :core shares with every TrekUI app.
 *
 * The apps are sold up front on Google Play, so there is no trial, licence or purchase state to configure
 * (the old per-app config with session length and unlock product went with the in-app unlock, TUK-T42).
 */
object CoreConfig {
    /**
     * The sound update channel (docs/SOUNDS.md): `manifest.json` and the project's own sound files live
     * here. The one place this address is written; [com.gungreeneyes.trekui.SoundCatalog] and
     * [com.gungreeneyes.trekui.SoundUpdate] read it from here, and tools/sounds/publish-sfx.py parses it
     * from this line. The bare host: the site redirects www to it, and the HTTPS helper follows no
     * redirects.
     */
    const val SFX_BASE_URL = "https://mindattic.com/gungreeneyes/trekui/sfx/"
}
