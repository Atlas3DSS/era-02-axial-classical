# AGENT Contract: Era 02 CLI & Evidence Verification

## 1. Python API (`era02_axial`)

- `loto_kaleidoscope_gain(witness_embeddings)`: computes leave-one-translation-out centroid gain vs single witness.
- `verify_era02_evidence(evidence_dir)`: checks 1:1 `PREREG_ERA02_AXIAL_CLASSICAL_01.json` SHA-256 pin against bundled results.

## 2. CLI Subcommands

Entry point: `python3 -B -m era02_axial.cli <command>`.

| Command | Behavior | Exit Code |
|---|---|---|
| `audit-evidence` | Verifies Era 02 PREREG SHA-256 link and verdicts | `0` |

## 3. Reproducibility Verification

```bash
sha256sum --strict -c SHA256SUMS.txt
python3 -B -W error -m unittest discover -s tests -p 'test_*.py' -v
```

- `certifies_zero_unknowns: false`.
