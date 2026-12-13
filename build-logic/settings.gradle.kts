// build-logic: the convention plugins every TrekUI module applies (see docs/BUILD.md). An included build
// (settings.gradle.kts: pluginManagement { includeBuild("build-logic") }), so the conventions compile with
// the build and share the root version catalog.
// `kotlin-dsl` and its Kotlin artifacts resolve from Maven Central first, the plugin portal only as a fallback,
// so one flaky portal download no longer fails the build.
pluginManagement {
    repositories {
        mavenCentral()
        google()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
    versionCatalogs {
        create("libs") { from(files("../gradle/libs.versions.toml")) }
    }
}

rootProject.name = "build-logic"
include(":convention")
