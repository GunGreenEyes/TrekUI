// Google's mirror of Maven Central comes before Central itself: Central answers CI's bursts of downloads with
// 429 Too Many Requests, and Gradle fails on that instead of trying the next repository.
pluginManagement {
    // Convention plugins (trekui.android.application, trekui.android.library, trekui.quality): docs/BUILD.md.
    includeBuild("build-logic")
    repositories {
        google()
        maven("https://maven-central.storage-download.googleapis.com/maven2/") { name = "MavenCentralGoogleMirror" }
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        maven("https://maven-central.storage-download.googleapis.com/maven2/") { name = "MavenCentralGoogleMirror" }
        mavenCentral()
    }
}
rootProject.name = "TrekUI"
include(":core")
include(":app")
include(":messages")
include(":keyboard")
include(":lockscreen")
