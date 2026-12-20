# SPDX-License-Identifier: GPL-3.0-or-later
"""Build inputs for Trime Merge Alerts v1.0.1. Uses only pinned, verified archives."""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import urllib.request
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TAG = "v3.3.13"
COMMIT = "b5cad1a49095a3652e9188982de400ca3a653f37"
SOURCE = "https://codeload.github.com/osfans/trime/zip/refs/tags/" + TAG
ZIP_HASH = "607e1096225afc2c6b0bc1a8850956428a6cf0a3b4880ddda6a96553abfabd3a"
ASSETS = "https://github.com/osfans/trime/releases/download/" + TAG + "/"
DIGESTS = {
    "arm64-v8a": "e7535ea421a25962eb2ea37c46ff867838e69d33ba6d935876ab84d108de5020",
    "armeabi-v7a": "fb8ef159021c4ad95b98e19835a163afe60db1618095cfdc504ec7fe58331edd",
    "x86": "342e79b531122702100b1b0f7116f92bd05ff0cfe11a247f6af26c281301b9bc",
    "x86_64": "d3bfbc84a99d77e150e9918ddb9d1a348a730bdbbbea5c0c1ee4375356a6f221",
}


def checked(cache, name, url, expected):
    path = cache / name
    if not path.exists():
        with urllib.request.urlopen(url, timeout=120) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"Upstream digest changed: {name}")
        path.write_bytes(data)
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Unexpected cached file: {name}")
    return path


def put(path, data):
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_bytes(data)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cache", type=Path, default=ROOT / "cache")
    parser.add_argument("--out", type=Path, default=ROOT / "trime")
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    source = checked(args.cache, "trime-v3.3.13.zip", SOURCE, ZIP_HASH)
    releases = {}
    for abi, digest in DIGESTS.items():
        apk = f"com.osfans.trime-v3.3.13-0-gb5cad1a4-{abi}-release.apk"
        releases[abi] = checked(args.cache, apk, ASSETS + apk, digest)

    dest = args.out.resolve()
    dest.mkdir(parents=True, exist_ok=False)
    with zipfile.ZipFile(source) as z:
        if z.comment.decode() != COMMIT:
            raise ValueError("Unexpected source revision")
        for info in z.infolist():
            name = info.filename.removeprefix("trime-3.3.13/")
            if info.is_dir() or name.startswith("app/src/main/assets/"):
                continue
            if (info.external_attr >> 16) & 0o170000 == 0o120000:
                continue
            put(dest / name, z.read(info))
    (dest / "gradlew").chmod(0o755)
    for patch in [ROOT / "merge-alerts.patch", HERE / "release.patch"]:
        subprocess.run(["git", "apply", "--no-index", "--whitespace=error", str(patch)], cwd=dest, check=True)

    main_dir = dest / "app/src/main"
    if not (main_dir / "java/com/osfans/trime/worker/MergeAlerts.kt").is_file():
        raise ValueError("Patch was not applied")
    for abi, path in releases.items():
        with zipfile.ZipFile(path) as z:
            put(main_dir / f"jniLibs/{abi}/librime_jni.so", z.read(f"lib/{abi}/librime_jni.so"))
            if abi == "arm64-v8a":
                for name in z.namelist():
                    if name.startswith("assets/") and not name.endswith("/"):
                        put(main_dir / name, z.read(name))
                put(main_dir / "res/raw/aboutlibraries.json", z.read("res/M7.json"))
    for locale, label in {"values": "Trime Merge Alerts", "values-zh-rCN": "同文·合并提醒版",
                          "values-zh-rTW": "同文·合併提醒版"}.items():
        xml = f'<resources><string name="alerts_app_label">{label}</string></resources>\n'
        put(main_dir / f"res/{locale}/alerts_app_label.xml", xml.encode())
    shutil.copytree(HERE / "notices", main_dir / "assets/notices")
    shutil.copyfile(ROOT / "LICENSE", main_dir / "assets/notices/Trime-GPL-3.0.txt")
    print("Verified upstream artifacts and prepared the Android project.")


if __name__ == "__main__":
    main()
