"""Two-stage local overlay calibration and compositing tool (Pillow + FFmpeg).

Usage:
    # Step 1: Generate 100px coordinate grids on representative keyframes
    python3 grid_calibration_and_composite.py --mode grid --frames ./exports/colab_frames --out ./exports/grid_checks

    # Step 2: Render overlays + encode final MP4 with audio, logo outro & fades
    python3 grid_calibration_and_composite.py --mode composite \
        --frames ./exports/colab_frames \
        --audio ./exports/master_audio.wav \
        --cues ./exports/vo_cues.json \
        --out ./exports/final-v2.mp4
"""

import argparse
import json
import math
import os
import subprocess
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
DEFAULT_FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
]

# Customize with your calibrated (cx, cy) coordinates read from --mode grid
def scores_for_frame(f, t, font_lg, font_md):
    bob = int(round(math.sin(t * 5.0) * 6.0))
    if f <= 114:
        return [(540, 620 + bob, "100", "", (135, 245, 110), font_md)]
    return [(540, 420 + bob, "999", "DONE!", (255, 218, 82), font_lg)]


def load_bold_font(size):
    for p in DEFAULT_FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def draw_stroked_center(draw, text, cx, cy, font, fill, stroke_w=7):
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_w)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(
        (cx - tw // 2, cy - th // 2 - bbox[1]),
        text,
        font=font,
        fill=fill,
        stroke_width=stroke_w,
        stroke_fill=(15, 12, 10, 255),
    )


def run_grid(frames_dir, out_dir, sample_frames):
    os.makedirs(out_dir, exist_ok=True)
    font = load_bold_font(30)
    for f in sample_frames:
        path = os.path.join(frames_dir, f"frame_{f:04d}.png")
        if not os.path.exists(path):
            print(f"[SKIP] Missing {path}")
            continue
        im = Image.open(path).convert("RGBA")
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dr = ImageDraw.Draw(ov)
        for x in range(100, im.width, 100):
            dr.line([(x, 0), (x, im.height)], fill=(255, 255, 0, 140), width=2)
            dr.text((x + 4, 24), str(x), font=font, fill=(255, 255, 0, 240))
            dr.text((x + 4, im.height - 50), str(x), font=font, fill=(255, 255, 0, 240))
        for y in range(100, im.height, 100):
            dr.line([(0, y), (im.width, y)], fill=(0, 255, 255, 140), width=2)
            dr.text((10, y + 4), str(y), font=font, fill=(0, 255, 255, 240))
        comp = Image.alpha_composite(im, ov).convert("RGB")
        comp = comp.resize((im.width // 2, im.height // 2), Image.LANCZOS)
        out_path = os.path.join(out_dir, f"grid_{f:04d}.jpg")
        comp.save(out_path, quality=85)
        print(f"[GRID] Saved {out_path}")


def run_composite(frames_dir, audio_path, cues_path, out_mp4, logo_path=None):
    frames_dir = os.path.abspath(frames_dir)
    audio_path = os.path.abspath(audio_path)
    cues_path = os.path.abspath(cues_path)
    out_mp4 = os.path.abspath(out_mp4)
    logo_path = os.path.abspath(logo_path) if logo_path else None

    with open(cues_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    total_sec = float(data["TOTAL"])
    if not math.isfinite(total_sec) or total_sec <= 0:
        raise ValueError(f"Invalid TOTAL duration in {cues_path}: {total_sec}")
    vo_cues = data["voCues"]
    total_frames = int(round(total_sec * FPS))

    ov_dir = os.path.join(os.path.dirname(out_mp4), "overlay_frames_tmp")
    os.makedirs(ov_dir, exist_ok=True)

    f_sub = load_bold_font(46)
    f_spk = load_bold_font(30)
    f_lg = load_bold_font(88)
    f_md = load_bold_font(68)
    f_sub_badge = load_bold_font(32)

    for f in range(1, total_frames + 1):
        t = (f - 1) / FPS
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)

        if t < total_sec - 1.55:
            for sx, sy, lbl, sub, col, fnt in scores_for_frame(f, t, f_lg, f_md):
                draw_stroked_center(dr, lbl, sx, sy, fnt, (*col, 255), stroke_w=9)
                if sub:
                    draw_stroked_center(dr, sub, sx, sy + 64, f_sub_badge, (255, 255, 255, 255), stroke_w=6)

        for cue in vo_cues:
            st, dur = float(cue["start"]), float(cue["duration"])
            if st <= t <= st + dur:
                draw_stroked_center(dr, cue["speaker"].upper(), W // 2, 1465, f_spk, (255, 224, 102, 255), stroke_w=6)
                for li, ln in enumerate(textwrap.wrap(cue["text"].upper(), width=26)):
                    draw_stroked_center(dr, ln, W // 2, 1525 + li * 58, f_sub, (255, 255, 255, 255), stroke_w=8)
                break

        im.save(os.path.join(ov_dir, f"ov_{f:04d}.png"))

    fade_out_st = max(0.0, total_sec - 1.2)
    outro_st = max(0.0, total_sec - 1.6)
    if logo_path and os.path.exists(logo_path):
        cmd = [
            "ffmpeg", "-y",
            "-framerate", str(FPS), "-i", f"{frames_dir}/frame_%04d.png",
            "-framerate", str(FPS), "-i", f"{ov_dir}/ov_%04d.png",
            "-i", audio_path,
            "-loop", "1", "-t", str(total_sec), "-i", logo_path,
            "-filter_complex",
            f"[0:v][1:v]overlay=0:0:shortest=1[vo];"
            f"[3:v]scale=360:-1,format=rgba,fade=t=in:st={outro_st}:d=0.4:alpha=1[lg];"
            f"[vo][lg]overlay=(W-w)/2:(H-h)/2:enable='gte(t,{outro_st})',"
            f"fade=t=in:st=0:d=0.6,fade=t=out:st={fade_out_st}:d=1.2[vout]",
            "-map", "[vout]", "-map", "2:a",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-shortest", "-movflags", "+faststart",
            out_mp4,
        ]
    else:
        cmd = [
            "ffmpeg", "-y",
            "-framerate", str(FPS), "-i", f"{frames_dir}/frame_%04d.png",
            "-framerate", str(FPS), "-i", f"{ov_dir}/ov_%04d.png",
            "-i", audio_path,
            "-filter_complex",
            f"[0:v][1:v]overlay=0:0:shortest=1,fade=t=in:st=0:d=0.6,fade=t=out:st={fade_out_st}:d=1.2[vout]",
            "-map", "[vout]", "-map", "2:a",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-shortest", "-movflags", "+faststart",
            out_mp4,
        ]

    subprocess.run(cmd, check=True)
    print(f"[DONE] {out_mp4}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["grid", "composite"], required=True)
    p.add_argument("--frames", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--audio")
    p.add_argument("--cues")
    p.add_argument("--logo")
    p.add_argument("--sample-frames", nargs="+", type=int, default=[50, 165, 260, 550, 890, 1080])
    args = p.parse_args()

    if args.mode == "grid":
        run_grid(args.frames, args.out, args.sample_frames)
    else:
        if not args.audio or not args.cues:
            p.error("--audio and --cues are required in composite mode.")
        run_composite(args.frames, args.audio, args.cues, args.out, args.logo)


if __name__ == "__main__":
    main()
