# Evidence Engine V2：委員會資料補齊

V2 在 V1 的價格、法人與基本面之外，新增估值、總經、情緒／擁擠度及尾部風險四個離線證據域。目的不是增加一個總分，而是讓五智委員會能針對自身框架所需資料提出有邊界的審查。

| Domain | Record type | 必填欄位 | 主要使用框架 |
|---|---|---|---|
| valuation | `valuation` | `pe_ratio`、`pb_ratio`、`fcf_yield_pct` | Graham、Marks |
| macro | `macro` | `policy_rate_change_bps`、`cpi_yoy_pct`、`pmi` | Dalio |
| sentiment | `sentiment` | `sentiment_score`、`crowded_position_pct` | Marks |
| risk | `risk` | `debt_to_equity`、`top_customer_revenue_pct`、`current_ratio` | Taleb |

所有門檻都在 `config/extraction_rules.yaml`。它是可調整的啟發式規則，不是經回測證實的預測模型；調整前應新增測試與版本紀錄。

## 範例流程

```powershell
python scripts/build_evidence_set.py examples/2330_v2_input.json --output examples/2330_v2_evidence_set.json --as-of 2026-07-18T08:00:00+08:00
python scripts/build_decision_brief.py examples/2330_v2_evidence_set.json --output examples/2330_v2_decision_brief.json
python scripts/build_committee_report.py examples/2330_v2_evidence_set.json examples/2330_v2_decision_brief.json --output examples/2330_v2_committee_report.json
```

V2 的 `OFFLINE` 範例資料只用來示範格式，並不是即時或已驗證的市場資訊。未來接入任何資料來源時，必須保留來源、觀測時間與可信度標記。
