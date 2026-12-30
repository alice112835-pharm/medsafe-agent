# MedSafe Agent — STEP 9-5E / STEP 9-6 engineering integration

**Research only. Synthetic cases only. Not for clinical use.**  
Version 0.1.0 · 2026-12-30

本資料夾為既有 MedSafe Agent Repository 的新增功能，不替換 knowledge、references.json、source_review.csv、knowledge_id_review.csv、ground_truth 或既有 system prompt。原本 672 Knowledge ID 保持不變。使用 Python 3.10+ 標準函式庫，不需 pip 安裝。

## 現況

基於 2026-12-07 Repository 備份 commit `48e999bf5a8bba14d7d4824ce853722b2eb3a26f`，疊加實際保存的 STEP 9-5B-9E / 9-5C 審查文件：references.json v1.1.0、47 來源、672 知識單元。並非 live GitHub checkout。沒有修改審查結果，也沒有自行認證臨床內容或授權。
目前所有來源及 Knowledge ID 皆未正式核准：臨床 RAG 空語料，禁止上傳。非臨床技術 fixture 僅為測試索引與檢索邏輯，不能用於任何臨床回答。

## 1. 安裝（免費、本機）

將本資料夾 `rag/` 解壓至 medsafe-agent 專案根目錄，與 `knowledge/`、`data/`、`prompts/` 平行。Windows PowerShell：

```powershell
cd path\to\medsafe-agent
python --version
python -m rag audit
python -m unittest discover -s rag/tests -v
python -m rag demo
python -m rag case --case P003 --hour 48
python -m rag batch --hour 48
python -m rag ui
```

瀏覽器開啟 http://127.0.0.1:8765 。只在本機監聽，並且完全不發送資料至 Azure。以 Ctrl+C 關閉。
如找不到 CSV 或同名檔有多份，使用 `python -m rag --audit-dir knowledge audit`（替換為實際兩份 CSV 所在目錄）。若在不同資料夾，先在本機另建審查資料夾，放入兩份最新版的複本，再使用 --audit-dir，避免混用舊檔。

預期目前輸出：47 sources、672 units、11 modules、0 approved_chunks，BLOCKED_EMPTY_ALLOWLIST。案例 C 為 INSUFFICIENT_EVIDENCE。這是預期的安全攔截，不是 Azure 錯誤。

## 2. 架構

```mermaid
flowchart TD
    K[KB-01–KB-11] --> G[Source + Knowledge ID gate]
    M[Registry + audits + human sign-off] --> G
    G -->|approved only| I[BM25 chunk index]
    G -->|empty or inconsistent| X[Stop ingestion]
    S[Synthetic cases] --> T[Time cutoff + arithmetic]
    T --> Q[Medication and monitoring queries]
    Q --> I
    I --> R[Versioned citations and matching allowlist]
    R -->|nonempty C + explicit cloud consent| L[Foundry LLM]
    R -->|empty| E[Insufficient evidence]
    L --> V[Output shape and citation ID validation]
    V --> O[Research output; entailment requires review]
    O --> A[Offline independent evaluation]
    GT[Ground truth: evaluation only] --> A
```

分塊原則：一個 Knowledge ID 一個 chunk，不跨 ID 或模組拼接，文字 40–6000 字元；過長不自動切段以免破壞證據，回到人工審查後再決定版本更新。來源多對多：每塊均需逐來源版本、章節、URL、授權與 scope；文獻引用僅僅出現於文字內不算查證。排除規則、公式、來源 metadata、測試案例、草案及未確認關係。採純 BM25：無向量、無 embeddings、無 semantic reranker。排序是 lexical relevance，不代表臨床正確性。本地 BM25 與 Azure analyzer/score 不保證一致。

## 3. 先核准，再建立臨床 RAG Corpus

遵循原 `source_review_protocol.md`，詳見 [approval workflow](docs/approval_workflow.md)。**不可批次改 true。** 將 exact version、citation mapping、rights、臨床獨立審查、來源關係及變更雜湊全部處理後才容許一筆。
空的 `approvals.json` 預設阻擋，故安全。任何表格或 registry 不一致即阻擋。核准 metadata 本身不是數位簽章，應由真實審查者決定，保存私有審查紀錄並以 Git 審查流程管控；不可使用測試 fixture 充當簽核。

## 4. Azure AI Search Free Tier 與 Foundry（核准後才執行）

Microsoft Learn 官方文件：
- [Search limits](https://learn.microsoft.com/en-us/azure/search/search-limits-quotas-capacity)
- [Index create REST 2025-09-01](https://learn.microsoft.com/en-us/rest/api/searchservice/indexes/create?view=rest-searchservice-2025-09-01)
- [Document query REST](https://learn.microsoft.com/en-us/rest/api/searchservice/documents/search-post?view=rest-searchservice-2025-09-01)
- [Foundry OpenAI v1 chat](https://learn.microsoft.com/en-us/azure/foundry/openai/latest)

在 Azure Portal 選既有 Free Search 資源，確認 tier、索引配額、網路及存取政策；不要自行升級付費 tier。此程式沒有建立資源的能力。Search 的免費方案不代表模型 token 免費。請確認 Foundry 部署仍存在、chat completions/v1 與 JSON mode 相容、配額及計費，並先明確批准私有雲端處理與留存範圍。

在電腦自己的 PowerShell 設定 session 環境變數（不要把 key 貼給 ChatGPT、GitHub 或截圖）：

```powershell
$env:AZURE_SEARCH_ENDPOINT = "https://YOUR-SEARCH.search.windows.net"
$env:AZURE_SEARCH_ADMIN_KEY = "YOUR-ADMIN-KEY"
$env:AZURE_SEARCH_QUERY_KEY = "YOUR-QUERY-KEY"
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "YOUR-FOUNDRY-KEY"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-CHAT-DEPLOYMENT"
```

```powershell
python -m rag schema
python -m rag audit
# Only after positive approved_chunks and human sign-off:
python -m rag publish --allow-cloud
python -m rag case --case P003 --backend azure --allow-cloud
# Network/model cost opt-in. Never called with an empty C corpus:
python -m rag case --case P003 --backend azure --llm --allow-cloud
```

Search index 名稱由 allowlist digest 決定。只建立新索引、不覆寫或刪除現有索引。索引配額有限；新舊版本保留及撤銷/清除必須由管理者確認，並在 Azure Portal 管理舊版索引。若上傳部分失敗，勿使用該索引；人工核對後刪除該次未完成的索引。查詢時 eligibility 與 corpus 類型 filter 再加本機 authority 的逐欄比對。即使舊索引已有資料，撤回核准或內容變更也不會以舊 index 作 fallback。**這不會自動從 Azure 刪除已撤銷的儲存資料**；管理者須刪除舊索引並確認雲端留存政策。沒有 API keys/網路實測，因此請先在核准後測試 API 相容性與實際查詢結果。

## 5. A/B/C 研究設計

- A snapshot：最近一筆 lab/vitals/已完成 fluid interval；不提供歷史 baseline、TDM 或 narrative。
- B temporal：截至指定 hour 的 baseline、medications、labs、vitals、fluid、TDM 與 notes。
- C temporal + RAG：B 的相同資料加核准檢索結果；空證據時停止生成。
- 使用 v2.0 prompt 原檔加上共同研究限制及較小 JSON 輸出契約，三組同一附加 prompt。這是實作決策，和既有 pilot 原始 schema 不同；不直接混合兩者結果。
- `python -m rag batch --mode A` / B / C 可產生八例資料與檢索流程輸出（預設無 LLM），雲端生成另加 `--llm --allow-cloud`。空 C corpus 不能視為完成 A/B/C 成效比較。
- 無 clinical accuracy score；需先預註冊評分規則、同一 model/version、截止時間、同一輸出契約並進行獨立人工評分。Source ID 存在只是引用形式，不代表證據支持主張。既有 8 development cases 不能當 external validation。

本機未驗證完整 KDIGO 診斷或劑量計算，不應從本機功能推導臨床建議。模型可能產生錯誤，就算格式或 citation ID 驗證通過亦非臨床驗證。生成輸出不自動標成 VERIFIED_RETRIEVED，採 RETRIEVED_PENDING_ENTAILMENT 等待人工檢查。

## 6. GitHub Commit

只將新增的 `rag/` 目錄加入 GitHub；不要上傳金鑰、環境變數、臨床語料匯出或模型執行紀錄。現有知識、來源資料、ground truth 不覆寫。GitHub web UI: Add file → Upload files，將解壓後的 rag 資料夾拖入，核對路徑。Commit message:

`feat: add gated RAG retrieval and research dashboard`

Extended description（選填）：

`Implement fail-closed source and Knowledge ID gates, local BM25, opt-in Azure Search and Foundry adapters, temporal case views, and nonclinical tests. Keep all pending clinical content excluded; ground truth remains evaluation-only.`

驗證後可在根 README 加上 [RAG prototype](rag/README.md) 連結，並誠實標註 cloud integration implemented but not live-verified; clinical corpus pending approval。無需重新建立 GitHub 公開連結。
