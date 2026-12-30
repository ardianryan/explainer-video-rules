#!/usr/bin/env python3
"""Environment doctor for explainer-video-rules core studio.

Checks core and optional local dependencies safely (shell=False) and prints
actionable install hints for macOS, Linux, and Windows.
"""

import os
import platform
import shutil
import subprocess
import sys


def get_cmd_version(cmd, args=None):
    exe = shutil.which(cmd)
    if not exe and cmd == "blender" and platform.system() == "Darwin":
        mac_blender = "/Applications/Blender.app/Contents/MacOS/Blender"
        if os.path.isfile(mac_blender):
            exe = mac_blender
    if not exe:
        return None, None
    try:
        res = subprocess.run(
            [exe] + (args or ["--version"]),
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        out = (res.stdout or res.stderr or "").strip().splitlines()
        return exe, (out[0][:72] if out else "found")
    except Exception:
        return exe, "found (version check skipped)"


def check_pillow():
    try:
        import PIL  # noqa: F401
        ver = getattr(PIL, "__version__", "installed")
        return True, f"Pillow {ver}"
    except ImportError:
        return False, "not installed"


def main():
    print("\n=== explainer-video-rules :: Environment Doctor ===\n")
    print(f"OS      : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python  : {sys.version.split()[0]} ({sys.executable})\n")

    core_checks = [
        ("ffmpeg", ["-version"], True),
        ("ffprobe", ["-version"], True),
        ("node", ["--version"], True),
    ]
    optional_checks = [
        ("blender", ["--version"], False),
        ("git", ["--version"], False),
    ]

    missing_core = []
    rows = []

    for name, args, required in core_checks + optional_checks:
        exe, ver = get_cmd_version(name, args)
        status = "OK" if exe else ("MISSING (core)" if required else "MISSING (opt)")
        rows.append((name, status, ver or "-"))
        if required and not exe:
            missing_core.append(name)

    pil_ok, pil_info = check_pillow()
    rows.append(("Pillow (PIL)", "OK" if pil_ok else "MISSING (opt)", pil_info))

    print(f"{'Tool':<15} {'Status':<16} {'Details'}")
    print("-" * 78)
    for name, status, detail in rows:
        print(f"{name:<15} {status:<16} {detail}")
    print()

    if missing_core or not pil_ok:
        sys_name = platform.system()
        print("Install hints:")
        if missing_core:
            if sys_name == "Darwin":
                print("  macOS   : brew install ffmpeg node blender")
            elif sys_name == "Linux":
                print("  Ubuntu  : sudo apt update && sudo apt install -y ffmpeg nodejs npm")
            else:
                print("  Windows : winget install Gyan.FFmpeg OpenJS.NodeJS.LTS")
        if not pil_ok:
            print("  Pillow  : python3 -m pip install Pillow")
        print()

    if missing_core:
        print(f"RESULT: Missing required core tool(s): {', '.join(missing_core)}")
        return 1

    print("RESULT: Core environment is READY. Optional tools are only needed for 3D/compositing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
