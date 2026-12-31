#!/usr/bin/env python3
"""Scaffold an isolated episode folder inside projects/<slug>/."""

import argparse
import os
import re
import shutil
import sys
from pathlib import Path

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,48}$")


def build_brief(slug, ep_type):
    if ep_type == "3d":
        pipeline_label = "3D Stylized Hybrid (Blender Cycles + Colab Pro + Local 60fps Composite)"
    elif ep_type == "threejs":
        pipeline_label = "Three.js r170 Procedural 3D Cartoon (Single-File HTML + Playwright MP4)"
    else:
        pipeline_label = "2D Code-First Explainer (Remotion / HyperFrames / Motion Canvas / GSAP)"
    return f"""# Episode Brief — `{slug}`

- **Pipeline:** {pipeline_label}
- **Aspect Ratio:** `9:16` (`1080×1920`) *(change to `16:9` or `1:1` if needed)*
- **Target Duration:** `45s`
- **Target FPS:** `60 fps` final *(3D raw frames: `30 fps`)*
- **Narration Language:** Indonesian *(casual dialogue or EYD V formal)*
- **Target Loudness:** `-14 LUFS` (stereo `48 kHz`)

## Characters & Voiceover Profiles
| Character | Visual / Outfit | Voice Provider & ID | Phonetic Notes (TTS only) |
| --- | --- | --- | --- |
| Main Character |  | ElevenLabs `eleven_v4` / Kokoro | e.g. `Ge-dèg`, `Sman-sa-ge` |

## Beat Breakdown
| Beat | Time (s) | Visual / Camera (`CUT TO:`) | Dialogue / SFX / Foley |
| --- | --- | --- | --- |
| 1 | 0–4 | Hook shot |  |
| 2 | 4–10 | Main setup |  |

## Pre-Render & QC Checklist
- [ ] All local EEVEE/Playwright stills reviewed before cloud render
- [ ] Side-3/4 contact audit passed for seated/furniture scenes (no clipping/floating)
- [ ] `camera_raycast_audit.py` passed (no `< 2.0m` obstruction)
- [ ] Audio normalized to `-14 LUFS` with sidechain BGM ducking
- [ ] Subtitles inside safe zone with clean spelling (no phonetic hacks)
- [ ] Final MP4 verified with `ffprobe` and 6 sampled QC frames
"""


def main():
    parser = argparse.ArgumentParser(
        description="Create an isolated episode folder under projects/<slug>/."
    )
    parser.add_argument(
        "slug",
        help="Lowercase episode slug (a-z, 0-9, hyphen; 2-49 chars), e.g. ep1-dns-explainer",
    )
    parser.add_argument(
        "--type",
        dest="ep_type",
        choices=("3d", "2d", "threejs"),
        default="3d",
        help="Episode pipeline type: '3d' (default), '2d', or 'threejs'.",
    )
    args = parser.parse_args()

    if not SLUG_RE.fullmatch(args.slug):
        print(
            "ERROR: Invalid slug. Use lowercase letters, digits, and hyphens only "
            "(2-49 chars, starting with letter or digit).",
            file=sys.stderr,
        )
        return 1

    repo_root = Path(__file__).resolve().parent.parent
    projects_dir = repo_root / "projects"
    target = (projects_dir / args.slug).resolve()

    if target.parent != projects_dir.resolve():
        print("ERROR: Target path escaped projects/ directory.", file=sys.stderr)
        return 1

    if target.exists():
        print(f"ERROR: Episode folder already exists: {target}", file=sys.stderr)
        return 1

    subdirs = [
        "assets/vo",
        "assets/audio",
        "assets/images",
        "scripts",
        "exports/qc",
    ]
    if args.ep_type == "3d":
        subdirs.extend([
            "blender",
            "ui-phone",
            "exports/eevee_checks",
            "exports/colab_frames",
        ])
    elif args.ep_type == "threejs":
        subdirs.extend(["threejs"])

    for sub in subdirs:
        (target / sub).mkdir(parents=True, exist_ok=False)

    examples_dir = repo_root / "examples"
    copies = [
        (examples_dir / "audio" / "mix_audio_template.mjs", target / "scripts" / "mix_audio.mjs"),
    ]
    if args.ep_type == "3d":
        copies.extend([
            (
                examples_dir / "colab" / "blender_cycles_render_template.ipynb",
                target / "blender" / "render_colab.ipynb",
            ),
            (
                examples_dir / "blender" / "pbr_and_outline_helpers.py",
                target / "blender" / "pbr_and_outline_helpers.py",
            ),
            (
                examples_dir / "blender" / "modeling_pbr_water_helpers.py",
                target / "blender" / "modeling_pbr_water_helpers.py",
            ),
            (
                examples_dir / "blender" / "camera_raycast_audit.py",
                target / "blender" / "camera_raycast_audit.py",
            ),
            (
                examples_dir / "compositing" / "grid_calibration_and_composite.py",
                target / "scripts" / "composite_local.py",
            ),
        ])
    elif args.ep_type == "threejs":
        copies.extend([
            (
                examples_dir / "threejs" / "halte_hujan_starter.html",
                target / "threejs" / "scene.html",
            ),
            (
                examples_dir / "threejs" / "capture_threejs_mp4.mjs",
                target / "scripts" / "capture_threejs_mp4.mjs",
            ),
        ])

    for src, dst in copies:
        if src.is_file():
            shutil.copy2(src, dst)

    (target / "BRIEF.md").write_text(build_brief(args.slug, args.ep_type), encoding="utf-8")

    print(f"CREATED: {target}")
    print(f"TYPE   : {args.ep_type}")
    print("NEXT   : Open BRIEF.md and tell your AI agent:")
    print(f'         "Read AGENTS.md and projects/{args.slug}/BRIEF.md, then plan the beats."')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
