[app]
title = Stark Ecosystem
package.name = stark
package.domain = com.stark
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,java,xml
requirements = python3,kivy,pyjnius
android.permissions = INTERNET, BIND_ACCESSIBILITY_SERVICE
android.add_manifest_services = com.stark.StarkAccessibilityService:src/main/java/com/stark/StarkAccessibilityService.java
android.api = 34
android.minapi = 21
android.sdk = 34
android.ndk = 25b
android.enable_androidx = True
[buildozer]
log_level = 2
