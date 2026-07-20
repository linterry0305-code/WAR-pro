# Report System V1

Report System V1 將 Evidence Set、Decision Brief、Committee Report 依固定結構渲染為 Markdown 晨報。它不新增投資觀點；每一項文字都必須能回溯至前三個 JSON 輸出。

## 晨報結構

1. 一頁摘要：研究姿態、Composite Score、信心與資料品質。
2. 多維研究分數：七項分數、權重、證據數與解讀。
3. 支持與反方證據：含 Evidence ID。
4. 五智框架審查：每個框架的狀態與核心理由。
5. 資料缺口、衝突、限制與免責聲明。

## 執行

```powershell
python scripts/build_morning_report.py examples/2330_v2_evidence_set.json examples/2330_v2_decision_brief.json examples/2330_v2_committee_report.json --output examples/2330_v2_morning_report.md
```

V1 產生本地 Markdown。未來若加入 HTML、Obsidian 或排程，只能使用這個已驗證輸出作為上游資料，避免呈現層自行推論或改寫事實。
