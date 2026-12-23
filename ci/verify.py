"""Reject IPAs with a mismatched bundle, architecture or deployment target."""
import plistlib
import struct
import sys
import zipfile

root = "Payload/EightFin.app/"
with zipfile.ZipFile(sys.argv[1]) as ipa:
    info = plistlib.loads(ipa.read(root + "Info.plist"))
    assert info["CFBundleIdentifier"] == "org.eightfin.client"
    assert info["MinimumOSVersion"] == "8.0"
    assert info["CFBundleExecutable"] == "EightFin"
    binary = ipa.read(root + "EightFin")

magic, cpu, subtype, kind, count = struct.unpack_from("<5I", binary)
assert (magic, cpu, subtype & 0xffffff, kind) == (0xfeedface, 12, 9, 2), "Expected ARMv7 executable"
offset = 28
versions = []
for _ in range(count):
    command, size = struct.unpack_from("<II", binary, offset)
    assert size >= 8 and offset + size <= len(binary)
    if command == 0x25:  # LC_VERSION_MIN_IPHONEOS
        versions.append(struct.unpack_from("<I", binary, offset + 8)[0])
    offset += size
assert versions == [8 << 16], f"Unexpected iOS deployment target {versions}"
print("Verified EightFin ARMv7 executable and iOS 8.0 minimum")
