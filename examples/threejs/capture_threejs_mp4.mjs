#!/usr/bin/env node
/**
 * Deterministic Three.js HTML -> MP4 capture using Playwright + FFmpeg (shell=False).
 * Usage:
 *   node examples/threejs/capture_threejs_mp4.mjs <input.html> <output.mp4> [durationSec=6] [fps=30]
 */
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);

function loadPlaywright() {
  for (const mod of ["playwright-core", "playwright"]) {
    try {
      return require(mod);
    } catch {
      // try next
    }
  }
  console.error("ERROR: Install playwright or playwright-core first (e.g. npm i -D playwright-core).");
  process.exit(1);
}

const [, , htmlArg, outArg, durArg = "6", fpsArg = "30"] = process.argv;
if (!htmlArg || !outArg) {
  console.error("Usage: node capture_threejs_mp4.mjs <input.html> <output.mp4> [durationSec=6] [fps=30]");
  process.exit(1);
}

const htmlPath = path.resolve(htmlArg);
const outMp4 = path.resolve(outArg);
const duration = Number(durArg);
const fps = Number(fpsArg);

if (!fs.existsSync(htmlPath) || !Number.isFinite(duration) || duration <= 0 || !Number.isFinite(fps) || fps <= 0) {
  console.error("ERROR: Invalid input HTML path, duration, or fps.");
  process.exit(1);
}

const { chromium } = loadPlaywright();
const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "threejs-cap-"));
const macChrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";

try {
  const browser = await chromium.launch({
    headless: true,
    ...(fs.existsSync(macChrome) ? { executablePath: macChrome } : {}),
    args: ["--no-sandbox", "--disable-gpu-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"],
  });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const url = `file://${htmlPath}?motion=1`;
  await page.goto(url, { waitUntil: "networkidle" });

  const totalFrames = Math.round(duration * fps);
  for (let i = 0; i < totalFrames; i++) {
    const t = i / fps;
    await page.evaluate((sec) => {
      if (typeof window.seekToTime === "function") window.seekToTime(sec);
    }, t);
    const frameFile = path.join(tmpDir, `frame_${String(i + 1).padStart(4, "0")}.png`);
    await page.screenshot({ path: frameFile });
    if ((i + 1) % 30 === 0 || i + 1 === totalFrames) {
      console.log(`[capture] ${i + 1}/${totalFrames}`);
    }
  }
  await browser.close();

  const res = spawnSync(
    "ffmpeg",
    [
      "-y",
      "-framerate", String(fps),
      "-i", path.join(tmpDir, "frame_%04d.png"),
      "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
      "-movflags", "+faststart",
      outMp4,
    ],
    { stdio: "inherit" },
  );
  if (res.status !== 0) process.exit(res.status || 1);
  console.log(`[DONE] ${outMp4}`);
} finally {
  fs.rmSync(tmpDir, { recursive: true, force: true });
}
