# SRD 5.2.1 繁體中文翻譯

這個專案把《龍與地下城》2024 年版的系統參考文件（System Reference Document 5.2.1，簡稱 SRD 5.2.1）逐檔翻譯成繁體中文 Markdown。
譯文與英文來源一檔對一檔，不做摘要，也不做中英對照。

這是玩家社群的非官方翻譯，與 Wizards of the Coast 沒有任何關係，也未經其認可或贊助。

## 內容

譯文放在 [`dnd.srd.5.2-main-tc/`](dnd.srd.5.2-main-tc/)，共 13 個章節檔：

| 檔案 | 內容 |
|---|---|
| [playing-the-game.md](dnd.srd.5.2-main-tc/playing-the-game.md) | 遊戲進行：核心規則 |
| [character-creation.md](dnd.srd.5.2-main-tc/character-creation.md) | 角色創建 |
| [classes.md](dnd.srd.5.2-main-tc/classes.md) | 12 個職業與子職業 |
| [character-origins.md](dnd.srd.5.2-main-tc/character-origins.md) | 角色起源：背景與種族 |
| [feats.md](dnd.srd.5.2-main-tc/feats.md) | 專長 |
| [equipment.md](dnd.srd.5.2-main-tc/equipment.md) | 裝備：武器、護甲、冒險裝備與工具 |
| [spells.md](dnd.srd.5.2-main-tc/spells.md) | 法術 |
| [rules-glossary.md](dnd.srd.5.2-main-tc/rules-glossary.md) | 規則詞彙表 |
| [gameplay-toolbox.md](dnd.srd.5.2-main-tc/gameplay-toolbox.md) | 遊戲工具箱 |
| [magic-items.md](dnd.srd.5.2-main-tc/magic-items.md) | 魔法物品 |
| [monsters.md](dnd.srd.5.2-main-tc/monsters.md) | 怪物：數據欄的讀法 |
| [monsters-A-Z.md](dnd.srd.5.2-main-tc/monsters-A-Z.md) | 怪物 A–Z |
| [animals.md](dnd.srd.5.2-main-tc/animals.md) | 動物 |

英文來源放在 [`dnd.srd.5.2-main/`](dnd.srd.5.2-main/)，取自 [downfallx/dnd-5e-srd-markdown][upstream]，原樣保留、不修改。

## 翻譯慣例

- 法術、怪物、魔法物品、種族、職業的名稱都翻成中文，並在名稱後附上英文原名，方便對照英文資料。
- 術語以 [`glossary.json`](glossary.json) 為準，目前收錄 2,613 筆已核定的譯名。
- 有爭議的譯法與決定理由記在 [`style-decisions.json`](style-decisions.json)。
- 還沒決定的譯名列在 [`review-pending.md`](review-pending.md)。

## 製作 PDF

`scripts/build_pdf.py` 會把全部章節排成一本 B5（176 × 250 公釐）的 PDF，附封面、目錄與頁碼。
目錄與內文預設排成兩欄，較寬的表格會橫跨兩欄；加上 `--columns 1` 可以改回單欄。
電腦要先裝好 [uv](https://docs.astral.sh/uv/) 以及 Noto Serif CJK TC、Noto Sans CJK TC 兩套字型。

```bash
uv run --with weasyprint --with markdown scripts/build_pdf.py
```

預設輸出到 `dist/srd-5.2.1-zh-TW-B5.pdf`。
`dist/` 不會進版本控制。

## 術語工具

`scripts/` 裡的工具用來維護術語表，並檢查譯文有沒有照術語表翻。
會掃描檔案的指令請用 `--root` 指明要掃的資料夾，不要依賴預設值。

```bash
# 檢查 glossary.json 的格式
uv run python scripts/validate_glossary.py

# 檢查譯文有沒有用到禁用譯名
uv run python scripts/term_read.py --root dnd.srd.5.2-main-tc --fail-on-forbidden

# 新增或修改一筆譯名
uv run python scripts/term_edit.py --term "<英文>" --set-zh "<中文>" --status approved --mark-term
```

## 回報問題

發現誤譯、漏譯或譯名不一致，歡迎開 issue 告訴我們，並附上檔名與原文段落。
譯名的修改請先對照 `glossary.json`，同一個詞在全部檔案裡要一起改。

## 致謝

英文原文的 Markdown 檔來自 [downfallx/dnd-5e-srd-markdown][upstream]，由該專案的維護者與貢獻者把官方 SRD 5.2.1 PDF 整理成 Markdown。
本專案的譯文以那份整理成果為底稿，謝謝他們的工作。

## 授權

本作品包含取自 Wizards of the Coast LLC 的 System Reference Document 5.2.1（「SRD 5.2.1」）的內容，該文件可於 <https://www.dndbeyond.com/srd> 取得。
SRD 5.2.1 以 [創用 CC 姓名標示 4.0 國際授權條款][cc-by]釋出。

本專案對原文所做的更動是翻譯成繁體中文，並在專有名詞後加註英文原名。
譯文同樣以創用 CC 姓名標示 4.0 國際授權條款釋出，完整聲明見 [`dnd.srd.5.2-main-tc/LICENSE`](dnd.srd.5.2-main-tc/LICENSE)。

Dungeons & Dragons、D&D、Wizards of the Coast 及其標誌都是 Wizards of the Coast LLC 的商標。

[upstream]: https://github.com/downfallx/dnd-5e-srd-markdown
[cc-by]: https://creativecommons.org/licenses/by/4.0/legalcode.zh-hant
