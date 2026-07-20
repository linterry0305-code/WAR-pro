# Decision Engine V2：多維研究姿態

Decision Engine V2 將 Evidence Engine V2 的資料域納入初步判讀。它仍然只產生研究姿態，不提供買賣、目標價、停損或自動交易指令。

| 分數 | 權重 | 對應 Domain | 分數高的意義 |
|---|---:|---|---|
| fundamental_score | 25% | fundamental | 基本面證據偏正面 |
| momentum_score | 20% | technical | 趨勢與量價證據偏正面 |
| capital_flow_score | 15% | institutional_flow | 法人籌碼證據偏正面 |
| valuation_score | 15% | valuation | 估值證據相對有利 |
| macro_score | 10% | macro | 總經環境偏順風 |
| sentiment_score | 7.5% | sentiment | 情緒未呈現過熱／擁擠警訊 |
| risk_score | 7.5% | risk | 槓桿、集中度與流動性風險較低 |

每一維以 50 為中性。風險與情緒維度不是追求高波動或高熱度；過熱、擁擠、槓桿或流動性壓力都會降低對應分數與 Composite Score。

設定來源是 `config/decision_weights.yaml`。任何權重調整都應先新增測試，並在後續回測模組驗證，而不是因單次市場表現任意改動。

## 限制

- V2 的分數是可解釋的規則式研究摘要，尚未有歷史回測或預測勝率主張。
- `OFFLINE` 範例資料僅說明格式，不能解讀為真實或即時市場資訊。
- 分數不能取代 WUZHI Committee 對資料缺口、估值假設與尾部風險的審查。
