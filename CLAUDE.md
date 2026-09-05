# dnd.srd.5.2 繁體中文翻譯

把 D&D 2024（SRD 5.2）的已整理 markdown 原始檔，逐檔案 1 比 1 翻譯成繁體中文。**不產生網站**，輸出就是翻譯後的 markdown 檔案本身。

## 目錄結構

- `dnd.srd.5.2-main/`　　　來源：第三方已整理好的英文 markdown，原樣放置，不修改。
- `dnd.srd.5.2-main-tc/`　　譯文：與來源鏡像的資料夾/檔名結構，逐檔翻譯。
- `glossary.json` / `glossary.schema.json`　　術語表（每個詞：`zh`／`status: approved|candidate|deprecated`／`notes`／`keep_english`／`forbidden`）。
- `style-decisions.json` / `.schema.json`　　風格與爭議詞決策紀錄。
- `scripts/`　　術語工具（從 `game-doc-template` 移植，只留跟術語相關的部分，PDF 抽取／Astro 網站相關的工具都沒有搬過來）。

## 術語表沿用自 5e-srd-v51-md-tc

5.1 SRD 專案裡已審過的 1374 筆術語（`proper-nouns.json` 987 筆 + `glossary.json` terms 387 筆）有很高比例（法術、怪物、種族、神祇、位面名稱）在 5.2 也適用，尚未匯入——匯入時請逐條確認機制敘述有沒有隨 5.2 改版跟著變（職業、專長、法術清單改動較大，名稱多半沒變但效果可能不同）。

## 術語工作流程（`--root` 一定要明講，不要依賴腳本預設值）

```bash
# 1. 從英文原始碼掃候選詞（一定要指到來源樹）
uv run python scripts/term_generate.py --root dnd.srd.5.2-main --min-frequency 2
uv run python scripts/term_cal_batch.py --root dnd.srd.5.2-main

# 2. 決定譯名、寫入 glossary.json
uv run python scripts/term_edit.py --term "<TERM>" --set-zh "<中文>" --status approved --mark-term

# 3. 對譯文樹做一致性檢查（一定要指到 -tc 樹）
uv run python scripts/validate_glossary.py
uv run python scripts/term_read.py --root dnd.srd.5.2-main-tc --fail-on-forbidden
```

對應的 slash skill：`/terminology-management`（術語表維護總流程）、`/term-decision`（單一詞的決策與批次取代）、`/check-consistency`（跨檔一致性稽核）。

## 專有名詞政策

沿用 5.1 專案慣例（見 `style-decisions.json` 的 `proper_nouns`）：法術名、怪物名、魔法物品名、種族名、職業名翻成中文，首次出現時用「中文（英文原文）」，之後只用中文。

## 輸出格式

純中文 1 比 1 翻譯，不做摘要、不做雙語（中文＋英文 blockquote）對照。
