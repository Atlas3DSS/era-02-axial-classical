# Era 02: Axial Classical Strata & Kaleidoscope Prior

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only policy: git history is never purged; any auto-inserted `Claude` / `noreply@anthropic.com` trailers carry zero authorized contributor status, authorship, or rights.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

> **Credit first ([ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md)):** Built strictly on ancient source texts and pre-1925 public-domain translations via Project Gutenberg (zero modern swamis or 1970s/1980s+ paraphrase prose). Tied to [Atlas3DSS/platos-kaleidoscope](https://github.com/Atlas3DSS/platos-kaleidoscope), [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools), and [Atlas3DSS/unlv-masters-thesis](https://github.com/Atlas3DSS/unlv-masters-thesis).

## Plain-English Overview

Pre-registered live-silicon test (`PVFT-ERA02-AXIAL-CLASSICAL-01`, `2/3 PASS`) across 5 Axial canons (*Odyssey* 6 orthogonal editions 1616-1900 incl. French, *Dhammapada* Müller vs Woodward, *Bhagavad Gita* EN/DE/SV, *Tao Te Ching* Classical Chinese + Legge, *I Ching*) on `0.8B`, `3B`, `4B`, and `7B`:

- **`E2_G1 PASS` (Constant-Semantics Margin):** Same-book/chapter cross-translation cosine strictly beats different-unit cosine across all 15 *Odyssey* pairs, *Dhammapada*, *Gita*, and *Tao Te Ching* on `4/4` models.
- **`E2_G2 PASS` (Kaleidoscope Sparse Prior):** Averaging 5 orthogonal *Odyssey* translations strictly beats single-witness retrieval of the held-out 6th edition on **`4/4` models** (`Llama-3-3B`: `40.8% -> 52.8%`; `Qwen2.5-7B`: `42.8% -> 54.2%`; `Qwen3.5-4B`: `48.6% -> 55.6%`; `Qwen3.5-0.8B`: `42.2% -> 48.6%`).
- **`E2_G3 FLOP` (Honest Cross-Era Break):** Zero-shot `k=64` (`2.125 KB`) transfer from Eras 01+03 to unseen Era 02 hit `27.25%` (`A1` multi-chart curvature).

## Target System & Reproduce

POSIX, Linux, macOS, or Windows with Python `3.10+`, CPU-only, stdlib-only.

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
python3 -B -m era02_axial.cli audit-evidence
```

## Technical Reference

- [CENTAUR.md](CENTAUR.md): Full 4-model constant-semantics margins and 6-witness LOTO Kaleidoscope table.
- [AGENT.md](AGENT.md): Python API, CLI options, and `evidence/` SHA schema.
- [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md), [LICENSE](LICENSE), [SHA256SUMS.txt](SHA256SUMS.txt).

## What We Cannot Say

Bundled live-silicon sweeps measure embedding invariance on pre-1925 parallel excerpts across 4 models; passing these tests cannot certify zero unknown confounds, cannot prove optimal retrieval on full-book lengths, and does not certify generative translation quality.

- `certifies_zero_unknowns: false`
