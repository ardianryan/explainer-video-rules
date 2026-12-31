# Modular Rules Index (`rules/`)

Load **only** the rule file(s) needed for your active task to keep AI context focused and accurate.

| File | Scope | When to Load |
| --- | --- | --- |
| [`01-core-code-to-video.md`](./01-core-code-to-video.md) | 2D Explainer, Stickman, Remotion, HyperFrames, Motion Canvas, QC | Every video project (baseline doctrine). |
| [`02-blender-cycles-3d-stylized.md`](./02-blender-cycles-3d-stylized.md) | PBR, Textures, Normal Maps, Golden Hour HDRI, Cycles Outline, `CUT TO:` Cameras, Expressive Dance Rigs | Any 3D stylized / chibi / Blender Cycles task. |
| [`03-cloud-render-and-compositing.md`](./03-cloud-render-and-compositing.md) | Google Colab Pro GPU Render + Decoupled Local Compositing (`100px` Grid) | Offloading Blender Cycles renders to Colab or revising overlays/audio. |
| [`04-voiceover-elevenlabs-audio.md`](./04-voiceover-elevenlabs-audio.md) | ElevenLabs `eleven_v4`, Natural Indonesian Pauses, Phonetics, `-14 LUFS` Mix | Generating or revising voiceover, dialogue, SFX, and BGM mixes. |
| [`05-cinematography-acting-and-fx.md`](./05-cinematography-acting-and-fx.md) | Shot Variation Library, Camera Orbit/Shake, 4-Stage Reaction Beat, Idle Motion, Weather/Lightning FX | Directing richer scenes across Blender, Three.js, or 2D pipelines. |
| [`06-3d-modeling-clothing-pbr-water.md`](./06-3d-modeling-clothing-pbr-water.md) | Quad `bmesh` Modeling, `Subsurf` + `Weighted Normals`, Layered Clothing, Fabric Sheen & Cavity AO, Wet Puddles & Water Splash | **Primary Flagship Track** (Blender Cycles + Google Colab GPU). |
