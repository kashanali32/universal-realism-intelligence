# URI Executable QC

A technical pre-screen for generated images — the executable layer under URI's human QC framework (`core/quality-control.md`).

## Run

```bash
python3 tools/qc/uri_qc.py path/to/image.jpg [more images...] [--json]
```

Requires Python 3 + Pillow. No network, no API keys.

## What it checks

- File integrity (corrupt/unreadable detection)
- Dimensions, megapixels, aspect ratio; low-resolution flag
- Sharpness estimate (Laplacian variance): blur vs normal detail vs possible oversharpening
- Highlight/shadow clipping percentages
- Mean colour and saturation (oversaturation flag — a common AI tell)

## Honest limits

- It **cannot** judge realism: anatomy (fingers, faces), physical plausibility, lighting consistency, garbled text and temporal consistency all require human review. A clean QC report means "technically sound file", never "realistic image".
- Sharpness/saturation thresholds are heuristics calibrated for photographic output; intentional styles (soft portrait, vivid product shot) will flag — flags are prompts to look, not verdicts.
- Video, camera-consistency and UI checks are not implemented; see the report template for the human side.

## Human review report

Use `QC-REPORT-TEMPLATE.md` alongside the script output: script numbers first, then the 12-dimension human scoring, failure checks from the Realism Specification, and a fix-or-ship decision.

## Suggested CI addition (not yet wired)

The repo validation workflow currently checks metadata/links/version. Adding a QC smoke test is a maintainer step (workflow edits need repo-owner permission):

```yaml
- name: QC tool smoke test
  run: |
    pip install pillow
    python3 tools/qc/uri_qc.py assets/logo.png --json
```
