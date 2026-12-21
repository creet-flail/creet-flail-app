[app]
title = Creet Flail
package.name = creetflail
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,txt
version = 0.1
requirements = python3,kivy==2.3.0,kivymd,openssl,sqlite3,requests,plyer
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

[app:android]
android.permissions = INTERNET
android.api = 35
android.minapi = 24
android.ndk = 26b
android.build_tools_version = 35.0.0
android.accept_sdk_license = True
android.archs = arm64-v8a
p4a.branch = develop
