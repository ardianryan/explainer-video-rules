# CLAUDE.md

This repository defines deterministic rules, skill hotlinks, and runnable templates for AI-assisted **2D explainer, stickman, motion graphics, and 3D stylized (Blender Cycles + Colab GPU + ElevenLabs)** video production.

## Instructions for Claude Code

1. **Always start with [`AGENTS.md`](./AGENTS.md)** for golden rules, workflow steps, and task routing.
2. **Load rules selectively (on-demand):** Open only the specific module(s) in [`rules/`](./rules/README.md) needed for the user's current request.
3. **Use verified hotlinks:** Refer to [`SKILLS_AND_LINKS.md`](./SKILLS_AND_LINKS.md) when recommending libraries, 3D asset packs, or external skills.
4. **Prefer starter templates:** Copy and adapt scripts from [`examples/`](./examples/README.md) rather than rewriting boilerplate from scratch.
5. **Never skip pre-render verification:** Always check local EEVEE/Playwright stills, run [`examples/blender/camera_raycast_audit.py`](./examples/blender/camera_raycast_audit.py) before Colab GPU renders, and verify final MP4 outputs with `ffprobe` and sampled frames.
