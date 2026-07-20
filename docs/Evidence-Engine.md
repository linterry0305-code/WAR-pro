# Evidence Engine V1

Evidence Engine 將離線的原始市場資料轉為可追溯、可評分與可過期的證據；它不產生買賣建議，也不取代既有的 WUZHI Skill。

## 範圍

V1 支援單一台股標的的四種輸入紀錄：`price`、`institutional`、`monthly_revenue`、`quarterly_financial`。輸出為符合 `schemas/evidence_set.schema.json` 欄位規格的 JSON。

資料流：

```text
JSON / API 匯出檔 → Adapter → Normalizer → Rule-based Extractor
→ Quality + freshness scoring → Conflict resolver → Evidence Set JSON
```

## 證據原則

- 每項證據都保留來源、觀測時間、原始 record ID、方向、強度與信心。
- `direction` 是偏多、偏空或中性；`strength` 是影響程度；`confidence` 是解讀可靠度，三者不可混用。
- 品質分數 = 來源 40% + 時效 25% + 完整性 20% + 一致性 15%。
- V1 使用線性時效衰減。技術面為 120 小時、法人籌碼為 168 小時、基本面為 720 小時；可於 `config/evidence_lifetime.yaml` 調整。
- 不同維度的有效衝突會保留於 `conflicts`，不會被靜默覆蓋。
- Coverage Score 依 V1 必要三類證據（技術、法人、基本面）計算；資料缺口將限制後續決策引擎可使用的信心上限。

## 離線執行

在專案根目錄執行：

```powershell
python scripts/build_evidence_set.py examples/2330_v1_input.json --output examples/2330_evidence_set.json --as-of 2026-07-18T08:00:00+08:00
```

輸入格式請參考 `examples/2330_v1_input.json`。V1 沒有即時 API、新聞、LLM、回測或自動交易功能。

## 後續整合界線

Decision Engine 應讀取 Evidence Set 後再形成初步結論；WUZHI Skill 則以這些可驗證證據作為五智審查的共同資料，而不是由 Evidence Engine 模擬或取代五位投資人的觀點。
