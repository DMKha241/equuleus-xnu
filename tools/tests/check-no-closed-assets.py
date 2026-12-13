#!/usr/bin/env python3
"""Refuse tracked Apple-proprietary binaries or firmware: IPSW/DMG/KDK, kexts, raw images."""
import re, subprocess, sys

FORBIDDEN = re.compile(
    r"(\.(ipsw|dmg|aea|dmg\.aea|img|bin|kext|kernelcache)$"
    r"|(^|/)(KDK|Kernel_Debug_Kit|AppleKeyStore|DriverKit|\.?firmware)(/|$)"
    r"|(^|/)(bootloader/|boot\.img$|vendor/.*\.(so|bin)$))",
    re.I,
)
# Binary artifacts this repository legitimately vendors are not Apple-proprietary.
ALLOW = re.compile(r"^(bootloader/|system/|patches/)", re.I)

files = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
bad = [f for f in files if FORBIDDEN.search(f) and not ALLOW.search(f)]
if bad:
    print("closed/proprietary-looking assets tracked; remove them:", *bad, sep="\n  ")
    sys.exit(1)
print("ok: no tracked IPSW/DMG/KDK/kext/firmware images")
