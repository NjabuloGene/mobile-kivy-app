[app]
title = Quiz Club
package.name = quizclub
package.domain = org.njabulogene
source.dir = .
source.include_exts = py,kv,atlas,png,jpg,ttf,otf
source.include_patterns = main.py,quiz_mobile.py,assets/*.png
version = 1.0.0
icon.filename = assets/quiz_icon.png
icon.adaptive_foreground.filename = assets/icon_foreground.png
icon.adaptive_background.filename = assets/icon_background.png
requirements = python3,kivy==2.3.1
orientation = portrait
fullscreen = 0
android.api = 36
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a,armeabi-v7a
android.permissions =
android.allow_backup = False
android.release_artifact = aab
android.debug_artifact = apk
android.numeric_version = 1

[buildozer]
log_level = 2
warn_on_root = 1