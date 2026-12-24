# Working with AnTT Reader

This repository contains the standalone Android app, offline web interface, bilingual course, companion examples and release tools. Run commands from this repository's root. The app does not need an AnTT or Rattle compiler to build or run.

## Course and companion examples

AnTT and Rattle are different languages from Lean, Agda and Rust. Before changing AnTT definitions or proofs, read `skills/antt/SKILL.md` in the matching upstream Rattle checkout. Before changing Rattle code or contracts, also read its `skills/rattle/SKILL.md` and the referenced guide. The upstream checkout contains `antt/`, `rattle/` and `skills/`; set `ANTT_SOURCE` to its `antt/` directory for the companion checker.

Check for an existing `ANTT_SOURCE/target/release/antt` executable before building that compiler, which can take hours. `python3 tools/check-examples.py --antt-source /path/to/rattle/antt` checks the unchanged companions without cached verdicts.

Preserve lesson and exercise IDs, progress compatibility and both language versions. Keep answers unambiguous and do not weaken specifications to obtain passing checks.

## Signing and outputs

Signing credentials must stay outside this repository and the Nix store. The direct builder defaults to `~/leanapp-signing/signing.properties`; `ANTT_SIGNING_PROPERTIES`, `--signing` and `--keystore` can override it. Never print passwords or copy credentials into this checkout. Use `nix build path:.` for the unsigned build so local source loading does not depend on Nix’s Git backend.

Generated APKs, source archives, reports, screenshots, development dependencies and signing material are excluded from Git. Keep upstream license and font notices.

## Change history

Commit work in logical steps as it proceeds, unless the user requests a single commit for the task. Keep unrelated files out of the commits.
