"""Shaplum 1.7.1: retain game/ads behaviour while removing broad app inventory access."""
from pathlib import Path
import re

manifest = Path("app/src/main/AndroidManifest.xml")
source = manifest.read_text()
if "xmlns:tools=" not in source:
    source = source.replace("<manifest", '<manifest xmlns:tools="http://schemas.android.com/tools"', 1)
# Lint reports even a removal directive. Suppress only this marker; CI checks the final APK has no such permission.
marker = '<uses-permission android:name="android.permission.QUERY_ALL_PACKAGES" tools:node="remove" tools:ignore="QueryAllPackagesPermission" />'
if marker not in source:
    source = source.replace("<application", marker + "\n    <application", 1)
assert marker in source
manifest.write_text(source)
gradle = Path("app/build.gradle.kts")
source = gradle.read_text()
source = re.sub(r"versionCode\s*=\s*\d+", "versionCode = 9", source, count=1)
source = re.sub(r'versionName\s*=\s*"[^"]+"', 'versionName = "1.7.1"', source, count=1)
gradle.write_text(source)
