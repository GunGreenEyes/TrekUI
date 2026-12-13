# The launcher instantiates its own classes from the manifest only; framework reflection is limited to
# these entry points. Keep them and their names so crash reports stay readable.
-keep class com.mindattic.trekui.MainActivity { *; }
-keep class com.mindattic.trekui.SettingsActivity { *; }
-keep class com.mindattic.trekui.MediaListener { *; }
-keep class com.mindattic.trekui.*Widget { *; }
-keep class com.mindattic.trekui.Cloak$Receiver { *; }
-keepattributes SourceFile,LineNumberTable
-renamesourcefileattribute SourceFile
