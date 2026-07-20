# WUZHI Review Committee V1

WUZHI Review Committee 讀取同一份 Evidence Set 與 Decision Brief，依五位投資思想家的公開框架進行獨立審查。它不是人格模擬、不是五人真實發言，也不產生交易建議。

## 設計原則

- 每位委員只能使用其框架需要、且 Evidence Set 中實際存在的資料。
- 缺少資料時必須輸出 `abstain_insufficient_evidence`，不能用一般印象補足。
- 塔勒布框架以尾部風險與未知風險為優先，因此即使正面訊號很多，仍可能維持 `caution`。
- 委員會必須區分「觀點分歧」與「資料不足」；沉默或保留不代表同意。

## V1 所需證據

| 框架 | 現有可用資料 | 尚缺資料 |
|---|---|---|
| Buffett | 月營收、EPS、毛利率 | 護城河、自由現金流、ROIC、管理層 |
| Graham | 無 | 估值、本益比、本淨比、內在價值區間 |
| Dalio | 無 | 利率、通膨、匯率、景氣與產業週期 |
| Marks | 無 | 估值分位、情緒、擁擠度、風險偏好 |
| Taleb | 資料缺口與衝突旗標 | 槓桿、集中度、流動性、可承受損失 |

## 執行

```powershell
python scripts/build_committee_report.py examples/2330_evidence_set.json examples/2330_decision_brief.json --output examples/2330_committee_report.json
```

產出的共識是「研究流程的共識」，不等於投資方向共識。下一階段應優先補齊估值、總經、情緒與尾部風險資料，再擴充 Evidence Engine，而不是放寬委員會的證據標準。
