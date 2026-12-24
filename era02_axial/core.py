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


def loto_kaleidoscope_gain(witness_embeddings: Sequence[Sequence[float]]) -> Dict[str, float]:
    """Compare single-witness vs leave-one-translation-out centroid cosine across m witnesses."""
    m = len(witness_embeddings)
    if m < 3:
        raise ValueError("Need at least 3 orthogonal witnesses for LOTO evaluation.")
    normed = [_norm(w) for w in witness_embeddings]
    dim = len(normed[0])
    # O(m * dim) exact algebraic pushdown using total normalized sum S = sum_j u_j
    total = [sum(w[d] for w in normed) for d in range(dim)]
    m_minus_1 = m - 1
    inv_m_minus_1 = 1.0 / m_minus_1
    zero_thresh = m_minus_1 * 1e-12
    single_sum = 0.0
    kal_sum = 0.0
    for u_h in normed:
        dot_sh = 0.0
        norm2_sh = 0.0
        for s_d, u_d in zip(total, u_h):
            o_d = s_d - u_d
            dot_sh += o_d * u_d
            norm2_sh += o_d * o_d
        single_sum += dot_sh * inv_m_minus_1
        n_sh = math.sqrt(norm2_sh)
        if n_sh > zero_thresh:
            kal_sum += dot_sh / n_sh
    ms = single_sum / m
    mk = kal_sum / m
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
