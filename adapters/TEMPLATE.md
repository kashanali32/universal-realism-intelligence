# Adapter: <model name + version>

- **Vendor / access:** <api, web, local> · **Date checked:** YYYY-MM-DD
- **Source:** <official docs URL> · **Status:** tested / untested / vendor-claimed

## Capabilities relevant to realism
| Capability | Limit/value | Verified how |
|---|---|---|
| Reference images (identity/style) | | |
| Duration / resolution / aspect | | |
| Seed / determinism controls | | |
| Negative prompt support | | |

## Translating URI principles
- Prompt structure this model rewards: <order, length budget>
- Identity lock method: <sheet/reference workflow>
- Known failure modes + URI countermeasures: <list>

## Limitations
<What this model cannot do that the core assumes; workarounds or honest gaps.>

## Pricing / availability notes (dated)
<Only with source + date; re-verify monthly.>

## Realism Specification field boundaries (required)

For every field group of the Realism Specification (`core/realism-specification.md` — capture, lighting, human, environment, materials, motion, ui), state how this model handles it. Do not leave blank; "unknown — untested" is an honest entry.

| Spec field group | Support | How it is expressed / what is lost |
|---|---|---|
| capture (device/lens/aperture/motion/finish) | supported / approximated / unsupported | |
| lighting (key source/direction/colour temp/fill) | supported / approximated / unsupported | |
| human (subject/skin/hands_face/behaviour) | supported / approximated / unsupported | |
| environment (place history/depth/background life) | supported / approximated / unsupported | |
| materials (name + behaviour) | supported / approximated / unsupported | |
| motion (subject/camera/temporal rules) | supported / approximated / unsupported | |
| ui (tokens/imagery/imperfections) | supported / approximated / unsupported | |

Definitions:
- **supported** — the model accepts this field as a real control or reliably follows it (state verified how: tested / vendor-claimed).
- **approximated** — the field can only be biased via prompt wording or a proxy control; exact values (e.g. Kelvin, focal length) are not enforced. State what is lost in translation.
- **unsupported** — the model has no way to express this field; URI guidance depending on it does not transfer to this model. State the workaround, if any, or the honest gap.

An adapter without this table is incomplete: a specification field silently dropped in translation is a realism failure the user cannot see.
