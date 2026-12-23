"""Reject IPAs with a mismatched bundle, architecture or deployment target."""
import hashlib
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
    resources = ipa.read(root + "_CodeSignature/CodeResources")
    assert plistlib.loads(resources).get("files"), "Missing resource seals"
    binary = ipa.read(root + "EightFin")

magic, cpu, subtype, kind, count = struct.unpack_from("<5I", binary)
assert (magic, cpu, subtype & 0xffffff, kind) == (0xfeedface, 12, 9, 2), "Expected ARMv7 executable"
offset = 28
versions = []
signature = None
for _ in range(count):
    command, size = struct.unpack_from("<II", binary, offset)
    assert size >= 8 and offset + size <= len(binary)
    if command == 0x25:  # LC_VERSION_MIN_IPHONEOS
        versions.append(struct.unpack_from("<I", binary, offset + 8)[0])
    if command == 0x1d:  # LC_CODE_SIGNATURE
        start, length = struct.unpack_from("<II", binary, offset + 8)
        signature = binary[start:start + length]
    offset += size
assert versions == [8 << 16], f"Unexpected iOS deployment target {versions}"
print("Verified EightFin ARMv7 executable and iOS 8.0 minimum")

assert signature, "Missing executable signature"
tag, length, entries = struct.unpack_from(">III", signature)
assert tag == 0xfade0cc0 and length <= len(signature)
slots = dict(struct.unpack_from(">II", signature, 12 + i * 8) for i in range(entries))
directory = slots[0]
hash_offset, _, special = struct.unpack_from(">III", signature, directory + 16)
width, algorithm = struct.unpack_from("BB", signature, directory + 36)
assert special >= 3 and algorithm == 1 and width == 20, "Expected legacy SHA-1 directory"
start = directory + hash_offset - 3 * width
assert signature[start:start + width] == hashlib.sha1(resources).digest(), "Resource seal mismatch"
print("Verified bundle resource seal against the executable signature")
