from __future__ import annotations

from typing import Any


def score_dimension(items: list[dict[str, Any]]) -> tuple[float, str]:
    """Return a 0-100 score around neutral 50, weighted by quality and freshness."""
    if not items:
        return 50.0, "缺少此維度的證據，維持中性基準分。"
    weighted_signal = 0.0
    total_weight = 0.0
    for item in items:
        direction = {"bullish": 1.0, "bearish": -1.0, "neutral": 0.0}[item["direction"]]
        quality = float(item["quality"]["overall_score"]) / 100
        freshness = float(item["quality"]["freshness_score"]) / 100
        strength = float(item["strength"]) / 100
        weight = max(0.01, quality * freshness * strength)
        weighted_signal += direction * weight
        total_weight += weight
    signal = weighted_signal / total_weight
    score = max(0.0, min(100.0, 50 + 40 * signal))
    label = "偏多" if signal > 0.1 else "偏空" if signal < -0.1 else "分歧／中性"
    return score, f"{label}；基於 {len(items)} 項具時效與品質權重的證據。"
