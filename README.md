# 五智投資顧問（wuzhi-invest）

> 巴菲特、班傑明·葛拉漢、瑞·達利歐、霍華德·馬克斯、納西姆·塔勒布——五位風格迥異的投資／風險思想家，同時對你的問題表態。

這是一個 [Agent Skills](https://agentskills.io) 協議相容的技能，方法論參考自 [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill)（女媧.skill）的人物心智模型萃取流程，將五位人物的心智模型、決策啟發式、表達風格、誠實邊界整理成一份可被 AI agent 讀取、直接拿來輔助投資判斷的技能檔。

不是角色扮演複讀語錄，是用五個人各自的認知框架去分析同一個問題。

## 五人分工

| 人物 | 核心角色 | 擅長回答的問題 |
|---|---|---|
| 巴菲特 | 生意品質評估 | 這是不是一門好生意？護城河寬不寬？ |
| 班傑明·葛拉漢 | 價格紀律 | 現在的價格跟內在價值差多少？安全邊際夠不夠？ |
| 瑞·達利歐 | 總體機器 | 現在在哪個債務/景氣循環階段？ |
| 霍華德·馬克斯 | 週期與情緒定位 | 市場鐘擺盪到哪了？這是不是已經被價格反映的共識？ |
| 納西姆·塔勒布 | 尾部風險 | 下檔可控嗎？有沒有槓桿/集中度/敘事過度乾淨的警訊？ |

## 兩種模式

- **五智選股**：分析個股。巴菲特＋葛拉漢做生意品質與價格紀律的主軸判斷，達利歐＋馬克斯做週期背景調整，塔勒布做尾部風險最後把關。
- **五智總經**：審視總體經濟環境。達利歐＋馬克斯做週期與情緒定位的主軸判斷，塔勒布做系統性風險掃描，巴菲特＋葛拉漢角色縮小為個股/現金部位的應用備註。

每次分析都是「純議會制」——五人各自完整發言，不合併成一段看不出原味的摘要，最後才由 AI 收尾，條列五人的共識點與分歧點，不做「買/不買」「該不該進出場」的直接建議，讓使用者自己權衡。

## 安裝

複製到 Claude Code 的技能目錄：

```bash
# Windows
xcopy /E /I wuzhi-invest-skill "%USERPROFILE%\.claude\skills\wuzhi-invest"

# macOS / Linux
cp -r wuzhi-invest-skill ~/.claude/skills/wuzhi-invest
```

其他相容 [Agent Skills](https://agentskills.io) 協議的 runtime（Codex、Cursor 等）請放到對應的 skills 目錄。

## 使用

```
五智選股 台積電
五智選股 2330
五智總經
幫我五智分析一下這支股票
用巴菲特跟塔勒布的框架幫我看看現在的市場
```

## 誠實邊界（务必先讀）

- 五人的發言都是根據他們公開留下的著作、備忘錄、訪談整理出的心智模型做的**推演模擬**，不是他們本人的真實發言，尤其是對「他們從未公開評論過的當代個股/事件」的部分。
- 技能查到的股價、財報、新聞可能有時間落差，不構成即時精確的財務數據來源，任何具體數字請自行查證。
- **這不是投資建議**，不构成任何買賣的建議或推薦。五人之間刻意保留意見分歧，目的是幫助使用者自己想清楚，而不是給一個「聽誰的」的答案。
- 抓不到任何一人的真正直覺判斷、私下決策考量——只能模仿他們「講出來的推理邏輯」。

## 目錄結構

```
wuzhi-invest-skill/
├── SKILL.md                      # 技能本體
└── references/                   # 五人心智模型的完整研究草稿
    ├── skill-warren-buffett.md
    ├── skill-benjamin-graham.md
    ├── skill-ray-dalio.md
    ├── skill-howard-marks.md
    └── skill-nassim-taleb.md
```

`references/` 內每份檔案都包含該人物的心智模型（附三重驗證說明：跨領域出現、有預測力、有排他性）、決策啟發式、表達 DNA、價值觀與反模式、誠實邊界，以及模擬對話示範。

## 方法論出處

心智模型萃取方法論參考自 [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill)：跨領域出現、有預測力、有排他性的三重驗證標準，用來篩選一個觀點是否夠格收錄為「心智模型」，而不只是隨口一說的單一情境。

## 授權

僅供個人學習與投資思考輔助使用，不构成任何投資建議。

## WUZHI Review Committee V1（五智框架審查）

`committee/` 會讓巴菲特、葛拉漢、達利歐、馬克斯與塔勒布五個公開投資框架，針對相同的 Evidence Set 與 Decision Brief 各自檢查證據是否足夠。缺少估值、總經、情緒或尾部風險資料時，系統會明確保留判斷，不會把未證實的推論包裝成共識。

```powershell
python scripts/build_committee_report.py examples/2330_evidence_set.json examples/2330_decision_brief.json --output examples/2330_committee_report.json
```

規格請見 [docs/WUZHI-Review-Committee.md](docs/WUZHI-Review-Committee.md)。

## Evidence Engine V2（委員會資料補齊）

新增 `valuation`、`macro`、`sentiment`、`risk` 四種離線紀錄，讓葛拉漢、達利歐、馬克斯與塔勒布的審查不再因資料域完全缺失而只能保留。欄位規格、設定驅動門檻與範例請見 [docs/Evidence-Engine-V2.md](docs/Evidence-Engine-V2.md)。

## Decision Engine V2（多維研究姿態）

Decision Engine 現已將基本面、技術動能、法人籌碼、估值、總經、情緒與風險共七個維度納入可解釋的 Composite Score。過熱情緒、昂貴估值與槓桿風險會降低分數，不能被單一正面訊號掩蓋；規格與權重說明請見 [docs/Decision-Engine-V2.md](docs/Decision-Engine-V2.md)。

## Report System V1（盤前研究晨報）

`reports/` 會把 Evidence、Decision 與 WUZHI Committee 的已驗證輸出，整理為固定格式的 Markdown 晨報；每一項重點都保留來源與限制，不自行新增推論。使用方式與格式說明請見 [docs/Report-System-V1.md](docs/Report-System-V1.md)。
