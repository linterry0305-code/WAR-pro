from __future__ import annotations


POSTURE_LABELS = {
    "favorable_for_further_research": "偏有利，值得進一步研究",
    "neutral_watch": "中性觀察",
    "cautious_wait": "偏審慎，等待更多證據",
}

STANCE_LABELS = {
    "abstain_insufficient_evidence": "保留（資料不足）",
    "review_required": "可進一步審查",
    "caution": "審慎",
    "concern": "疑慮",
}


def _bullets(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items) if items else "- 無"


def _evidence_bullets(items: list[dict[str, str]]) -> str:
    return "\n".join(f"- [{item['domain']}] {item['fact']}（{item['evidence_id']}）" for item in items) if items else "- 無"


def render_markdown(evidence_set: dict, decision_brief: dict, committee_report: dict) -> str:
    asset = evidence_set["asset"]
    label = f"{asset.get('name', '')}（{asset.get('market', '')}:{asset['symbol']}）".strip()
    dimensions = "\n".join(
        f"| {item['name']} | {item['score']:.2f} | {item['weight'] * 100:.1f}% | {item['evidence_count']} | {item['explanation']} |"
        for item in decision_brief["dimensions"]
    )
    members = "\n".join(
        f"| {item['member']} | {STANCE_LABELS.get(item['stance'], item['stance'])} | {'；'.join(item['rationale'])} |"
        for item in committee_report["members"]
    )
    return f"""# WUZHI AI Radar Pro — 盤前研究晨報

> 標的：{label}  
> 分析時間：{evidence_set['as_of']}  
> 資料模式：離線範例／已輸入資料；非即時行情

## 一頁摘要

| 項目 | 結果 |
|---|---:|
| 研究姿態 | {POSTURE_LABELS.get(decision_brief['posture'], decision_brief['posture'])} |
| Composite Score | {decision_brief['composite_score']:.2f} / 100 |
| 信心 | {decision_brief['confidence']:.2f} / 100 |
| 基礎資料覆蓋率 | {decision_brief['coverage_score']:.2f}% |
| 證據平均品質 | {evidence_set['summary']['average_quality']:.2f} / 100 |

這是研究優先順序，不是買賣指令。正面訊號不會排除估值、擁擠度或尾部風險。

## 多維研究分數

| 維度 | 分數 | 權重 | 證據數 | 解讀 |
|---|---:|---:|---:|---|
{dimensions}

## 支持初步研究的證據

{_evidence_bullets(decision_brief['supporting_evidence'])}

## 反方論點與風險

{_evidence_bullets(decision_brief['counter_arguments'])}

{_bullets(decision_brief['risk_flags'])}

## 五智框架審查

| 框架 | 狀態 | 核心理由 |
|---|---|---|
{members}

### 委員會共識

{_bullets(committee_report['consensus'])}

### 尚待補齊的資料

{_bullets(committee_report['evidence_requirements'])}

## 資料品質與限制

### 衝突

{_bullets([item['message'] for item in evidence_set['conflicts']])}

### 缺口與限制

{_bullets(evidence_set['data_gaps'] + decision_brief['limitations'])}

## 免責聲明

{committee_report['disclaimer']}
"""
