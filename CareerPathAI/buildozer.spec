[app]
title = CareerPath AI
package.name = careerpathai
package.domain = org.student
source.dir = .
source.include_exts = py,json
source.exclude_patterns = train_model.py
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 0
