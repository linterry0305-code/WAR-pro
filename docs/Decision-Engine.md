# Decision Engine V1

Decision Engine V1 將 Evidence Engine 的 Evidence Set 轉成可解釋的「研究姿態」，並不產生買進、賣出、目標價、停損或自動交易指令。

## 輸入與輸出

輸入是合法的 Evidence Set JSON；輸出是符合 `schemas/decision_brief.schema.json` 的 Decision Brief。

```text
Evidence Set → 維度評分 → 覆蓋率／品質／衝突風險 → 研究姿態 → 五智審查（下一階段）
```

V1 的三個分數維度與權重由 `config/decision_weights.yaml` 控制：

| 維度 | 證據來源 | 權重 |
|---|---|---:|
| fundamental_score | 基本面 | 40% |
| momentum_score | 技術面 | 35% |
| capital_flow_score | 法人籌碼 | 25% |

每項證據依方向、強度、品質與時效加權，分數以 50 為中性。Coverage Score 或衝突越低／越多，Confidence 越低。

## 研究姿態

- `favorable_for_further_research`：資料足夠且初步證據偏有利，應交由五智進一步審查。
- `neutral_watch`：資料不足、證據中性或信心不足，僅列為觀察。
- `cautious_wait`：初步證據偏不利，等待新證據或重新檢視。

## 執行

先產生 Evidence Set，再產生 Decision Brief：

```powershell
python scripts/build_evidence_set.py examples/2330_v1_input.json --output examples/2330_evidence_set.json --as-of 2026-07-18T08:00:00+08:00
python scripts/build_decision_brief.py examples/2330_evidence_set.json --output examples/2330_decision_brief.json
```

## 邊界

V1 不含五智模擬、新聞、LLM、即時 API、個人投資組合、回測或投資建議。這些都必須在後續模組中，以可驗證資料與明確責任邊界加入。
