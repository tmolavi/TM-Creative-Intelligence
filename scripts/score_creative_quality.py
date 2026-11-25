#!/usr/bin/env python3
"""Creative Quality Engine — 12-Dimension Scoring & Anti-Slop Gate."""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from typing import Dict, List

DIMENSIONS: Dict[str, tuple[float, int]] = {
    "visual_hierarchy": (1.2, 7),
    "typography_quality": (1.1, 7),
    "color_harmony": (1.0, 7),
    "composition_balance": (1.1, 7),
    "spacing_negative_space": (1.0, 7),
    "system_consistency": (1.0, 7),
    "accessibility": (1.2, 8),
    "usability_clarity": (1.1, 7),
    "responsiveness": (1.0, 7),
    "brand_alignment": (1.0, 7),
    "originality": (1.1, 7),
    "production_readiness": (1.0, 8),
}


@dataclass
class QualityReport:
    weighted_score: float
    passed: bool
    failed_dimensions: List[str]
    anti_slop_violations: List[str]


def evaluate_design(scores: Dict[str, float], anti_slop_flags: List[str] | None = None) -> QualityReport:
    anti_slop_flags = anti_slop_flags or []
    total_weight = 0.0
    weighted_sum = 0.0
    failed_dims: List[str] = []

    for dim, (weight, min_score) in DIMENSIONS.items():
        val = float(scores.get(dim, 0.0))
        if val < 0 or val > 10:
            raise ValueError(f"Score for '{dim}' must be between 0 and 10, got {val}")
        weighted_sum += val * weight
        total_weight += weight
        if val < min_score:
            failed_dims.append(f"{dim} ({val:.1f} < {min_score})")

    weighted_avg = round(weighted_sum / total_weight, 2)
    passed = weighted_avg >= 7.5 and not failed_dims and not anti_slop_flags
    return QualityReport(
        weighted_score=weighted_avg,
        passed=passed,
        failed_dimensions=failed_dims,
        anti_slop_violations=anti_slop_flags,
    )


if __name__ == "__main__":
    sample = {k: 8.5 for k in DIMENSIONS}
    report = evaluate_design(sample)
    print(json.dumps(report.__dict__, indent=2))
    sys.exit(0 if report.passed else 1)
