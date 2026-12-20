"""Pure-stdlib leave-one-translation-out Kaleidoscope centroid verifier for Era 02."""

from __future__ import annotations

import hashlib
import json
import math
import pathlib
from typing import Any, Dict, List, Sequence


def _norm(v: Sequence[float]) -> List[float]:
    n = math.sqrt(sum(x * x for x in v))
    return [x / n for x in v] if n > 1e-12 else [0.0 for _ in v]


def _cos(a: Sequence[float], b: Sequence[float]) -> float:
    an, bn = _norm(a), _norm(b)
    return sum(x * y for x, y in zip(an, bn))


def loto_kaleidoscope_gain(witness_embeddings: Sequence[Sequence[float]]) -> Dict[str, float]:
    """Compare single-witness vs leave-one-translation-out centroid cosine across m witnesses."""
    m = len(witness_embeddings)
    if m < 3:
        raise ValueError("Need at least 3 orthogonal witnesses for LOTO evaluation.")
    normed = [_norm(w) for w in witness_embeddings]
    dim = len(normed[0])
    single_scores: List[float] = []
    kal_scores: List[float] = []
    for h in range(m):
        others = [normed[j] for j in range(m) if j != h]
        single_scores.append(sum(_cos(o, normed[h]) for o in others) / len(others))
        cent = _norm([sum(o[d] for o in others) / len(others) for d in range(dim)])
        kal_scores.append(_cos(cent, normed[h]))
    ms = sum(single_scores) / m
    mk = sum(kal_scores) / m
    return {"single_mean_cos": round(ms, 6), "kaleidoscope_mean_cos": round(mk, 6), "delta_gain": round(mk - ms, 6)}


def verify_era02_evidence(evidence_dir: pathlib.Path) -> Dict[str, Any]:
    """Verify 1:1 PREREG SHA-256 linkage and non-certifying caveats in evidence_dir."""
    p_path = evidence_dir / "PREREG_ERA02_AXIAL_CLASSICAL_01.json"
    r_path = evidence_dir / "pvft_era02_axial_classical_01_results.json"
    expected_sha = hashlib.sha256(p_path.read_bytes()).hexdigest()
    data = json.loads(r_path.read_text(encoding="utf-8"))
    if data.get("prereg_sha256") != expected_sha:
        raise ValueError("PREREG SHA-256 mismatch for Era 02.")
    if data.get("certifies_zero_unknowns") is not False:
        raise ValueError("certifies_zero_unknowns must be strictly False.")
    return {
        "certifies_zero_unknowns": False,
        "study_id": data["study_id"],
        "prereg_sha256": expected_sha,
        "verdicts": data["verdicts"],
    }
