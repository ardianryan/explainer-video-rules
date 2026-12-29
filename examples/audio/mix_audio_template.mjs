/**
 * Broadcast-ready Node.js + FFmpeg audio mixer template (-14 LUFS + sidechain auto-ducking).
 *
 * Customize paths & `lines` inside your sub-project, then run:
 *   node examples/audio/mix_audio_template.mjs
 */
import { execFileSync, spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const VO_DIR = "./assets/vo";
const BGM_FILE = "./assets/audio/bgm.wav";
const OUT_DIR = "./exports";
const TOTAL = 30.0;
if (!Number.isFinite(TOTAL) || TOTAL <= 0) {
  throw new Error("TOTAL must be a positive finite number.");
}

fs.mkdirSync(OUT_DIR, { recursive: true });

function probeDur(filePath) {
  const out = execFileSync(
    "ffprobe",
    ["-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", filePath],
    { encoding: "utf8" },
  );
  return parseFloat(out.trim());
}

// Clean subtitle text (no TTS phonetic hints or // slashes)
const ID_RE = /^[a-zA-Z0-9_-]+$/;
const lines = [
  { id: "v01", speaker: "Narrator", start: 0.5, text: "Welcome to our explainer video!" },
  { id: "v02", speaker: "Guest",    start: 4.5, text: "Let's break it down step by step." },
].map((l) => {
  if (!ID_RE.test(l.id)) {
    throw new Error(`Invalid cue id: ${l.id}`);
  }
  if (!Number.isFinite(l.start) || l.start < 0) {
    throw new Error(`Invalid start time for ${l.id}: ${l.start}`);
  }
  const file = path.join(VO_DIR, `${l.id}.mp3`);
  return { ...l, file, duration: Number(probeDur(file).toFixed(3)) };
});

// Save exact cue timestamps for your Pillow/FFmpeg compositor
const cuesPath = path.join(OUT_DIR, "vo_cues.json");
fs.writeFileSync(cuesPath, JSON.stringify({ TOTAL, voCues: lines }, null, 2), "utf8");
console.log(`Wrote ${cuesPath}`);

// Build FFmpeg filtergraph: vocal clarity EQ/comp -> sidechain duck BGM -> loudnorm -14 LUFS
const inputs = ["-stream_loop", "-1", "-t", String(TOTAL), "-i", BGM_FILE];
lines.forEach((l) => inputs.push("-i", l.file));

const filters = [];
const fadeOutStart = Math.max(0, TOTAL - 1.2).toFixed(3);
filters.push(`[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.42,afade=t=in:st=0:d=0.4,afade=t=out:st=${fadeOutStart}:d=1.2[bgm_raw]`);

const voLabels = [];
lines.forEach((l, i) => {
  const idx = 1 + i;
  const delayMs = Math.round(l.start * 1000);
  filters.push(
    `[${idx}:a]aresample=48000,aformat=channel_layouts=stereo,` +
      `highpass=f=95,equalizer=f=3200:t=q:w=1.2:g=3.5,` +
      `acompressor=threshold=-18dB:ratio=3.2:attack=8:release=120:makeup=2,` +
      `adelay=${delayMs}|${delayMs},volume=1.15[vo${i}]`,
  );
  voLabels.push(`[vo${i}]`);
});

filters.push(`${voLabels.join("")}amix=inputs=${voLabels.length}:normalize=0:dropout_transition=0,apad=whole_dur=${TOTAL}[vo_bus]`);
filters.push(`[vo_bus]asplit=2[vo_sc][vo_mix]`);
filters.push(`[bgm_raw][vo_sc]sidechaincompress=threshold=0.028:ratio=7:attack=20:release=260:makeup=1[bgm_duck]`);
filters.push(`[bgm_duck][vo_mix]amix=inputs=2:normalize=0:dropout_transition=0,atrim=0:${TOTAL},loudnorm=I=-14:TP=-1.5:LRA=11[out]`);

const outWav = path.join(OUT_DIR, "master_audio.wav");
const res = spawnSync(
  "ffmpeg",
  ["-y", ...inputs, "-filter_complex", filters.join(";"), "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", outWav],
  { stdio: "pipe", encoding: "utf8" },
);
if (res.status !== 0) {
  console.error("FFMPEG MIX FAILED:\n", res.stderr.slice(-1500));
  process.exit(1);
}
console.log(`Mixed ${outWav} (${probeDur(outWav).toFixed(2)}s @ -14 LUFS)`);
