# SATxGNN 維護說明

各站共通的維護流程見母 repo（yao-care/txgnn）的 CLAUDE.md；本檔只記本站自己的機制。

---

## 藥物頁查核機制（2026-11-12 起）

用戶 2026-11-12 決定：30 站各有自己的查核機制，核心流程比照 TwTxGNN（Tw 的 CLAUDE.md「藥物頁人工查核紀錄」「藥物頁許可證表與張數」兩節）；
UsTxGNN 是第一個試做站（做法見 UsTxGNN/CLAUDE.md 同名一節）。本站的規則與程式都在本 repo，頁面文字用阿拉伯文（由右至左、阿拉伯標點），依據是SFDA 開放資料的註冊藥品清單（只列已註冊品項；表格第一欄是產品註冊名，沒有獨立許可證號，所以只驗品牌名屬於本藥，site.py 的 ID_MATCH）。
本站的在地字樣、頁首規則細節、歷史刪改的提交清單集中在 `src/satxgnn/regulatory/site.py`。

| 環節 | 本站檔案 | 說明 |
|------|----------|------|
| 查核紀錄 | `docs/_data/drug_reviews.json` | 單一真實來源，欄位同 Tw（correct／annotate／rereview／rereview_result／header_level／description_level、history、status） |
| 套用 | `scripts/apply_drug_reviews.py` | 套到 `docs/_drugs/*.md`：查核框 `<!-- review:begin id -->`、每頁在免責聲明前的查核紀錄表；可重複執行；`--check` 只檢查、`--touch` 連 last_modified_at 一起改 |
| 頁首等級 | `src/satxgnn/regulatory/page_format.py` | 頁首＝快速總覽「مستوى الدليل／مستوى الأدلة」格的**第一個**等級（主預測，不照 Tw 整格取最高）；頁首已是 N/A 的頁不重算。2026-11-12 實測有 6 頁頁首 L5 跟總覽格第一個等級不同（dasabuvir、favipiravir、quetiapine、ranibizumab、trifluoperazine、warfarin），2026-11-12 同日依 methodology 重審（`sa-rr-20261112-*`），HEADER_EXCEPTIONS 已清空、待查清單標 resolved |
| 撤回預測 | `src/satxgnn/regulatory/withdrawn.py` | verdict=withdraw 的預測不進證據監測（`scripts/extract_drug_list.py`）、搜尋索引與 FHIR（母目錄 `.claude/rebuild_search_index.py`、`.claude/sync_fhir_levels.py` 會讀本站這支） |
| 許可證 | `snapshots/sa_licenses.json.gz`、`scripts/build_license_snapshot.py`、`src/satxgnn/regulatory/licenses.py` | 快照存本藥許可證號與事實層；gate 依快照驗市場段落表格的許可證號屬於本藥、狀態列與張數列＝事實層寫法、表格列狀態不跟事實相反（本站沒有程式產生的許可證表，不驗表格列內容） |
| 刪改轉紀錄 | `scripts/reviews_from_edits.py` | 依 git 前後版本（或改寫前後目錄）把正文刪改轉成 correct 紀錄 |
| 待查清單 | `docs/_data/drug_reviews_uncertain.json`、`scripts/check_original_indications.py` | 原適應症交叉驗證與待重審項目；證據包沒有許可證適應症文字時照實回報可比對 0 頁 |
| gate | `scripts/check_seo_docs.py` 最後 4 項 | 紀錄都已套用、許可證＝快照、頁首＝快速總覽等級、撤回預測沒有對外發布 |

原則（同 Tw）：基本事實照主管機關資料更正；模型預測原文不刪不改寫，只加註；證據等級與決策只經重審（rereview → rereview_result）變更。

改頁之後要跑：

```bash
python3 scripts/apply_drug_reviews.py          # 重套查核紀錄（sync_notes_to_docs.py、每週排程結尾都會自動跑）
python3 scripts/build_license_snapshot.py --ws <工作目錄>   # 證據包或事實層變了才要（每週排程會自動跑）
python3 scripts/check_seo_docs.py              # 必須 exit 0
```

2026-10-31～11-06 依新事實直接刪掉的矛盾子句，2026-11-12 已用 `scripts/reviews_from_edits.py --git` 轉成 657 筆紀錄（465 頁）。
`scripts/sync_notes_to_docs.py` 依 notes 重寫整頁後會重套紀錄，notes 裡的舊錯句會被紀錄再更正一次。
2026-11-12 頁首例外 6 頁的重審：總覽格「預測新適應症」是排名第一的預測，其中 4 頁（favipiravir、quetiapine、ranibizumab、warfarin）的等級格寫的卻是報告另外評估的適應症的等級。依總覽格的適應症重審（PubMed、ClinicalTrials.gov）：dasabuvir L3→L5、favipiravir L4→L5、quetiapine L4→L5、ranibizumab L1→L5（決策改 Hold）、warfarin L1→L4（決策改 Hold）、trifluoperazine 維持 L4；頁首隨總覽格（trifluoperazine、warfarin 由 L5 改 L4，記 header_level／description_level），衍生檔（drug_stats、drugs.json、FHIR、search-index、llms、README）已重產。
同日正文許可證張數對快照事實層的掃描：0 筆不符（正文的數字都是總數、有效數或「列出其中 N 張」，SFDA 清單只有已註冊品項）。
2026-11-12 許可證表格列狀態對事實層（母目錄 check_drug_page.py --row-status）：23 頁 33 列在 SFDA 註冊清單上（data-20261105 原始清單 Status 全為 Registered）的品項標成「ملغى」，以 33 筆 `sa-row-20261112-*` correct 紀錄改成本站既有寫法「ساري」。表格裡其他「ملغى」列的品項不在快照本藥名單（事實不明），這次不動。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 168 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「لا تتوفر حالياً بيانات تفصيلية عن آلية عمل الدواء.」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `sa-moa-<日期>-<藥>-1`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：本站語言（العربية）的出處句＋節錄的忠實翻譯（標明「非官方翻譯」）＋英文原文（照引、為準）＋DailyMed 連結、仿單版本、取用日期（用戶 2026-11-19 決定「當地語言摘要＋英文原文」）。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 翻譯：節錄的翻譯是 AI 輔助的忠實翻譯（不增不減，藥名、基因與受體符號、數字、「[…]」照原文），2026-11-19 批次產生，存在紀錄 sources 的 translation（translation_lang、translation_note 註明非官方、英文原文為準）；頁面上同時列英文原文。`--translations <檔>` 讀翻譯、`--need <檔>` 列出還沒翻的節錄（這些頁那次不寫紀錄，gate 會擋，翻好再跑）。
- 2026-11-19 結果：123 頁寫入紀錄（美國仿單 106、ChEMBL 17），45 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 21 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）；ChEMBL 譯文（詞組清單）後補句號 17 筆；「وفقًا لـقسم」改成規範寫法「وفقًا لقسم」106 筆；同 id 重發，前版 replacement 存 history。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；偵測漏抓的「不可得」句補 512 筆紀錄、100 頁列待查；同頁重複引用同一段節錄的 1 筆改成指向上方節錄的一句（附同一個來源連結）；以上同 id 重發，前版存 history。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 145 項 → 0；找到來源 9 頁（9 筆：美國仿單 7、ChEMBL 2），仍查不到的 136 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 0 項標 resolved。
- 2026-12-01 補做（用戶要求不留待決事項）：ethinylestradiol 美國只有複方仿單，原節錄的 12.1 句子講的是複方與痤瘡改善的關係、不是本藥作用機轉，`sa-moa-20261201-ethinylestradiol-1` 同 id 重發改用 ChEMBL CHEMBL691（Estrogen receptor alpha agonist），前版存 history；`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）；ChEMBL 來源紀錄的查核紀錄表摘要原本照樣板寫成美國仿單節錄，91 筆改成 ChEMBL 資料庫寫法（只改顯示摘要），`scripts/build_mechanism_reviews.py` 之後的 ChEMBL 紀錄用 SUMMARY_CHEMBL。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 藥物頁 description 句尾在地化（2026-11-19）

用戶 2026-11-19 決定（「藥物頁簡述在地化」，SEO 工具判定 30 站藥物頁近似重複，原因之一是 description 句尾都是同一句「原適應症：本地資料未記載」）：公開藥物頁（排除 noindex、轉址頁）front matter description 句尾的「الاستطباب الأصلي: غير مسجل في البيانات المحلية」換成本站許可證快照事實層（`snapshots/*_licenses.json.gz`，經 `src/*/regulatory/licenses.py` 的 snapshot()）的品項數句子，資料名稱照本站口徑：SFDA 註冊品項。藥名、預測新適應症、等級字樣不動（母目錄 sync_description_levels.py 照舊對得到）；已有原適應症原文的頁不動。
例：abatacept「الاستطباب الأصلي: غير مسجل في البيانات المحلية」→「المنتجات المسجلة لدى SFDA: 2 (السارية: 2)」；2026-11-19 改了 346 頁。
由母目錄 `.claude/drug_meta_description.py --apply --site SATxGNN` 產生（站上複本 `tools/txgnn/.claude/drug_meta_description.py --apply --root .`），改動記在 `docs/_data/description_local_log.json`（pages＝目前句尾與原字樣、entries＝每次改動前後整行，可還原）。快照數字變了重跑會換新數字；`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾會自動 --apply，`check_seo_docs.py` 跑 --check 擋「還是未記載句尾」或「數字跟快照不符」。只改 front matter，lastmod_fix 不算正文改動、last_modified_at 不動。
同日修：`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾重算 local_facts 的 atexit 掛鉤在結束時取不到 `__file__`（NameError，之前其實沒跑成），改成先算好路徑。

## 市場段落許可證表與正文張數改由程式維護（2026-11-24）

用戶 2026-11-24 決定（30 站「許可證張數與狀態不再每週過期」，本站做表＋B）：每週許可證排程只改得到概覽表狀態列／張數列，AI 寫的自由格式許可證表（表頭十幾種寫法，劑型、適應症欄多半寫「غير مسجّل」，
狀態寫在品名格「(ملغى)」或狀態欄；2026-11-12 就以 33 筆 sa-row 紀錄人工更正過）與正文寫死的張數，會跟主管機關資料矛盾、checker 擋頁。
- 量測（改前，公開藥物頁 882 頁，沒有 noindex 頁）：有市場段落 869 頁，其中 849 頁有 AI 許可證表、20 頁段落裡沒有表，13 頁沒有市場段落；正文含許可證數字的句子 336 句（非 partial 頁 293、partial 頁 43），
  跟事實層不符的 0 句（另 25 句是講表上列了幾筆）。本站事實層：SFDA 已註冊人用藥清單只列已註冊品項，有效數＝總數、註銷數＝0。
- A. `scripts/sync_license_tables.py`（照 HkTxGNN 同名檔）：市場段落（site.MARKET_SECTIONS）第一張表換成程式依證據包 tfda.records 產生的
  「| اسم المنتج المسجل (بالإنجليزية كما في SFDA) | المادة الفعالة (بالإنجليزية) | الشركة المصنّعة | الحالة |」：第一欄＝license_id（產品註冊名，SFDA 沒有獨立許可證號，同 site.ID_MATCH），
  成分、廠商照 SFDA 英文原文（不翻譯、表頭註明），狀態 ساري（license_status＝cancelled 才寫 مُلغى；目前沒有）。選列照換表當時報告原表依序列出的品項（`config/license_table_pins.json`，
  849 頁 2,513 列中 2,489 列對到證據包 license_id；對不到的 24 列是報告列了、SFDA 清單沒有的品項（例 dapoxetine 的 DEPOJOY、LEJAM、Elong，原表標 ملغى；正文沒有提到這些品名），不收），
  其餘依單一成分在前、品名排序；列數＝原表列數（最多 20）；總數較多時表下「يعرض الجدول أعلاه N من أصل M من المنتجات المسجلة في البيانات.」，證據包只收部分品項（55 頁）時加
  「تتضمن البيانات جزءاً فقط من التراخيص؛ قد تكون القائمة غير مكتملة.」；段落裡沒有表的 20 頁在標題下補 min(5, 總數) 列。單一成分／複方照成分欄「,」個數（事實層用「;;」切，本站每張都算單方，不能用）。
  換表時（`--migrate`）拿掉緊鄰舊表、只講表上筆數的說明行 19 行（例「(عُرضت 5 من أصل 7 تراخيص.)」；講其餘品名的說明句不動）。前後 `<!-- licenses:begin/end -->`。
  快照另存 rows／nrows／partial_line／mix（`scripts/build_license_snapshot.py`）；gate 第 18 項（`src/satxgnn/regulatory/licenses.py` 的 program_block_problems）擋程式區塊≠快照重算、市場段落有程式區塊以外的表。
  接進：每週排程 `scripts/license_adapter.py` 的 sync_tables（全站重排）與 PAGE_NOTE、`scripts/sync_notes_to_docs.py`（carry_block 移植舊頁程式區塊，寫完再跑 sync_license_tables）。
- B. `scripts/rewrite_license_counts.py`＋`src/satxgnn/regulatory/count_prose.py`（移植 Kr／My／Hk，阿拉伯文句型）：只改阿拉伯數字＋許可證名詞（ترخيص／تراخيص／ترخيصًا）或講許可證的「(N من M)」；
  有保留、相對數（آخر／أخرى／إضافي）、講資料或查詢、劑型或廠商子集（數字所在子句有英文字母也算）、顯示筆數（عُرضت／أبرز／أول／منها、「X من أصل Y」的 X）、partial 頁、查核紀錄 replacement／anchor 所在句不動；
  同一句用文字數詞（الأربعة、ترخيصان…）講張數、同一行另講「其餘幾張」時整行不動；數詞配合：數字後接許可證名詞而新舊數字不在同一組（3～10「تراخيص」、11～99「ترخيصًا」）就不改、列 agreement；
  單一成分／複方只驗不改；改成 0、原本 0 不改。`apply_drug_reviews.py`（非 --check）結尾與 `build_license_snapshot.py` 結尾自動跑（不帶 --ws 時只依現有快照改寫）；gate 第 22 項擋「再跑一次會變」。
  2026-11-24 全站跑：改寫 0 句（現行正文張數都跟事實層一致），判斷不了的 0 句；模擬事實變動（每頁總數＝有效數＋1）時改寫 148 行、107 頁，判斷不了的列出：文字數詞 134、ambiguous 8、premise 5、agreement 4、子集 4。
- 查核紀錄：錨在舊表列上的 33 筆 `sa-row-20261112-*` 標 `status: superseded`＋`superseded_by`；說明框寫死「عدد التراخيص في البيانات: N، منها سارية: V」的 642 筆、更正文字寫死張數／舊表筆數的 6 筆
  （amlodipine、diclofenac、everolimus、imipenem、insulin_lispro、pantoprazole）同 id 重發（共 645 筆，前版存 history），改成不寫數字、指向概覽表與程式表；site.py 的 FIGURES 同步改成不寫數字。
  獨立寬偵測另找到單一成分說法跟成分欄相反的 3 頁（diphenylpyraline、ginseng、polymyxin_b，實為全部複方）與決策理由寫唯一許可已註銷的 lonoctocog_alfa（Afstyla 在 SFDA 清單），以 4 筆 `sa-lic-20261124-*` 更正。
  「下一步」待辦條目以「許可證已全部註銷」為前提的 12 句（11 頁 partial 頁＋lonoctocog_alfa）照規則不改，列進待查清單。
- 驗證：checker 全量改前 0／改後 0；`--row-status` 0 列；gate exit 0；寬偵測（正文張數不在事實層總數／有效數／程式表列數裡、寫註銷、寫全部單方而成分欄是複方）剩：張數 11 句（劑量、「其餘 N 張」相對數、點名表外品項的說明，都跟事實一致）、待辦條目 11 句（已列待查）。
- 已知：母目錄 `.claude/license_labels/SATxGNN.json` 把「مُلغى」對到 valid（看起來應是 cancelled）；本站資料目前沒有註銷品項，程式表不會寫到，沒有改母目錄。

## 第二輪：以「已註銷／重新註冊／先前許可」為前提的舊句（2026-11-24）

用戶 2026-11-24 第二輪決定（舊錯句逐句寫紀錄、劑型說法、缺表補程式表）。本站 SFDA 清單只列已註冊品項，快照事實層所有藥 cancelled＝0；10 月舊證據包把 Registered 誤判成註銷，AI 正文因此留下三類前提錯的句子。
- 待查清單 12 句（「下一步」待辦以「許可證已全部註銷」為前提）逐句確認後，另用寬偵測全量掃同類（「إلغاء／ملغى」「إعادة التسجيل」「مرخّصة سابقًا／المنتجات السابقة」等；排除查核框、程式表、查核紀錄表），共 62 句：
  註銷前提 15 句（含 olaratumab 決策理由「ومرخصه ملغى في السعودية」、potassium_gluconate「في ظل عدم وجود منتج مرخص ساري」）、重新註冊前提 29 句、「先前許可」19 句（劑型說法逐一對照證據包產品名，全部成立，只拿掉「先前」；serine 的「محاليل وريدية」改成「مستحضرات تسريب وريدي」，因為清單有乳劑）。
  58 筆新紀錄 `sa-lic-20261124b-*`（只拿掉錯的前提，建議內容不動；說明不寫張數），4 筆 11-06 紀錄同 id 重發（ravulizumab-1、aminocaproic_acid-2、ephedrine-2、tetryzoline-1：更正文字本身仍寫「سابقًا」，前版存 history）；待查清單 12 項標 resolved（附 record_ids）。重掃剩 0 句（beta_carotene「مادة سابقة لفيتامين A」是前驅物，不是許可）。
- 其他劑型全稱說法（「فقط／حصرًا／كلها」＋劑型）31 句逐句對照證據包產品名：都成立，不改。
- 缺表：atazanavir（「## الترخيص والسوق في السعودية」）、sacubitril（「## معلومات السوق السعودي」）的市場段落標題是別的寫法，第一輪沒換到；site.MARKET_SECTIONS 與 sync_license_tables.SECS 加這兩個寫法、config/license_table_pins.json 依原表補 pins，換成程式表，快照重建（只有 atazanavir 的 rows 變）。沒有市場段落的 11 個公開頁照規則不加表。
- checker 前後 0／0，gate exit 0。

## 缺市場段落的公開頁補程式表（2026-11-24 第三輪）

用戶 2026-11-24 決定（比照 JpTxGNN 第二輪 `add_section`）：公開頁（非 noindex、非轉址）整頁沒有市場段落、證據包卻有許可證紀錄的，
`scripts/sync_license_tables.py` 的 `add_section` 在安全性段之前（沒有就結論、查核紀錄、免責聲明段之前）補「## معلومات السوق في السعودية」與程式表；noindex 頁、證據包沒有紀錄的頁不補。
gate（licenses.py 的 page_problems 第 5 項）擋「公開頁快照有程式表列卻沒有市場段落」；PAGE_NOTE 放行新標題行。
2026-11-24 全量量測 11 頁（atomoxetine、benazepril、busulfan、captopril、carboplatin、ceftizoxime、docetaxel、eletriptan、entecavir、norethisterone、zolpidem；zolpidem 的市場段落原本用別的標題「## الأدوية المرخّصة في السعودية」，改成本站標題、AI 表換成程式表），補上；正文沒有跟新表矛盾的句子，沒有新查核紀錄。checker 前後都是 0、gate exit 0。

## 正文寫死的許可證狀態改成不寫死（2026-12-01）

用戶 2026-12-01 決定（DE、ES 試點後，其餘站照同做法分批做）：每週主管機關資料一改某張許可的狀態，正文寫死狀態或張數的句子（「全部有效」「唯一一張已註銷」「N 張中 N 張有效」「沒有註銷」等）就跟新事實矛盾，checker 擋頁、排程失敗；程式張數改寫（count_prose）管不到這類全稱／唯一／在市說法。
- 找法：母目錄 `.claude/status_claim_sim.py <站> <輸出.json>` 模擬「每頁許可證狀態變一張（一張失效，或多一張新許可）」，先套 count_prose、再跑 checker M3，留下會被擋的句子（程式區塊不算）；另寫獨立寬掃（全稱／唯一＋許可＋狀態字樣）逐句讀過。
- 2026-12-01 處理：新紀錄 `sa-lic-20261201s-*` 594 筆、既有紀錄同 id 重發約 11 筆（前版存 history）。只拿掉寫死的狀態與張數，其他事實保留，改成指向概覽表與程式許可證表；待辦與決策理由只拿掉前提，模型預測、證據等級、決策不動。trifluoperazine 的查核框原本落在程式許可證表裡，改成錨在整條待辦條目；之後套用流程另查「查核框在程式區塊內」。
- 部分收錄頁（證據包只存部分許可證、checker 不檢查的頁）：沒有保留語的全稱或寫死張數的狀態句一律改寫（用戶 2026-12-01 決定），新紀錄 `sa-lic-20261201p-*` 6 筆；「至少 N」這類保留句不動。
- 驗證：同一支模擬重掃 0 句；checker 全量 0、row-status 0；gate 通過；本機排程 exit 0（另註明者除外）；full_check.sh 通過。
- 之後新寫或重產的報告若又出現這類句子，重跑模擬即可找出。

## 搜尋索引的原適應症改讀頁面（2026-12-01）

用戶 2026-12-01 決定「全部改讀頁面」（照 TwTxGNN 第七輪、JpTxGNN 51bc129）：搜尋索引 `docs/data/search-index.json` 的 drugs[].original 以前取自證據包（知識圖譜的英文已知適應症，或收錯品項的適應症），跟頁面對不上，SMART App 與站內搜尋顯示的是這個值。
- `scripts/sync_search_index_originals.py`：值＝頁面快速總覽「原適應症」列（列名照母目錄 drug_meta_description.py 的 ORIG_LABEL；原文照抄，只拿掉只有連結的「…PDF」與 markdown）；沒有這列用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。截 50 字。母目錄 rebuild_search_index.py 會沿用既有 original，同步後重產不會被改回。
- `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑；`scripts/check_seo_docs.py` 擋索引跟頁面不一致。
- 2026-12-01 套用：882 個藥中 870 個改變（頁面寫「本地資料未記載」的照抄那句；空字串 35 個）。頁面沒有改。

## 作用機轉節錄防重複（2026-12-01）

用戶 2026-12-01 問「未來不會重複發生吧」：ethinylestradiol 那筆是複方仿單講複方療效的句子被當成本藥機轉，原因在程式，所以補程式防線並照同一規則全量更正。
- `scripts/build_mechanism_reviews.py`（另成一組，原規則不動，標記 WEAK_EXCERPT_2026_12_01）：`weak_excerpt` 判定節錄沒有本藥作用機轉內容（講複方「the combination of／fixed-dose combination／consists of」、只寫機轉不明而沒有機轉內容、「X and Y is …」複方當主詞而後文不再提本藥）；複方仿單路徑的句子也過這個判定；選到的美國仿單節錄是 weak 時，ChEMBL 有具體機轉（不是 Unknown）就改用 ChEMBL，沒有就照用仿單。`chembl_source` 在本體編號查不到機轉時依 parent_molecule_chembl_id 查同一成分的鹽類（例 doxylamine succinate、minocycline hydrochloride、abacavir sulfate），來源附 note 寫明鹽類。
- 既有紀錄照同一規則更正：weak 的美國仿單節錄 10 筆同 id 重發改用 ChEMBL（前版存 history；ChEMBL 也沒有具體機轉的 cantharidin、edaravone、pentosan polysulfate、pirfenidone 照留仿單原文）。
- 之前標 unresolvable、ChEMBL 依鹽類查得到的頁：37 頁、新紀錄 37 筆（待查項目標 resolved，resolution 寫明依鹽類補查；仿單不重查，2026-12-01 已查過）。作用機轉待查剩 unresolvable 99 項（美國仿單與 ChEMBL 本體、鹽類都沒有）。
- `scripts/apply_drug_reviews.py` 查核紀錄說明寫明「官方仿單或資料庫」的節錄（ChEMBL 來源不是仿單）。
- 驗證：apply --check 0、gate 通過、逐語言抽頁讀過成品；full_check.sh 通過。
- 2026-12-01 追加（用戶：「不能每次重產後都靠 AI 去驗證」）：改成全部由程式做，不需要人或 AI 讀過才放行。
  - gate（`scripts/check_seo_docs.py` 作用機轉那一項，函式 build_mechanism_reviews.gate_errors＋weak_record_errors）：已套用的作用機轉紀錄，美國仿單節錄沒有本藥機轉內容、又沒有 weak_kept（程式查過 ChEMBL 也沒有具體機轉）就擋。
  - `scripts/build_mechanism_reviews.py --fix-weak`：程式自動把這類節錄同 id 重發改用 ChEMBL（前版存 history），ChEMBL 也沒有就標 weak_kept 並寫明查過的日期；ChEMBL 連不上時不動、回報，gate 照擋。
  - `scripts/sync_notes_to_docs.py` 重寫頁面後自動跑 `auto_after_regen`（補「不可得」句的附出處紀錄＋fix_weak），再重套紀錄；查不到來源的頁照舊列待查。
  - 翻譯記憶：非英文站同語言同一段英文節錄，沿用本站與同層各站紀錄裡已有的翻譯；真的沒有的新節錄才列出待翻（這時頁面維持原句，gate 會擋，不會發布未翻譯的節錄）。
  - 測試：拿掉 riluzole 紀錄、頁面還原「不可得」原句（模擬重產）→ gate 擋 → 只跑 auto_after_regen → 程式自動判定仿單節錄 weak、改用 ChEMBL、沿用翻譯 → gate 通過；把 abacavir 紀錄換回舊的複方節錄 → weak_record_errors 擋下。
- 2026-12-02 補做（用戶：「為什麼又留下一個事情沒做」）：翻譯也改成程式做，不留給人。全新節錄沒有翻譯記憶時，`scripts/build_mechanism_reviews.py` 的 `auto_translate`（標記 AUTO_TRANSLATE_2026_12_02）用 claude CLI 依固定規則翻（不增不減；藥名、基因與受體符號、數字、單位、「[…]」照原文；附本站已核可的譯例），譯文先過 `translation_problems`（空白或沒翻、少數字、少字母數字符號、「[…]」數目、句尾標點跟原文不一致（泰文不比）、沒有本站文字、長度比例），沒過就帶問題重翻一次，再沒過不寫紀錄、頁面維持原句、gate 擋；`auto_after_regen`（sync_notes_to_docs.py 重寫後）與 `--fix-weak` 都會自動翻。claude CLI 不可用時照舊列出、gate 擋。
  - gate（作用機轉那一項，`translation_record_errors`）對所有已存的譯文跑同一支檢查。規則先用 30 站既有 8,037 筆譯文校準（希臘字母名與單一字母可在地化，如 alfa1、bêta2、ดี3；純縮寫可在地化，如 DNA→ADN；中日韓長度下限另訂），全部通過；再以少數字、少 CYP3A4、沒翻、沒有本站文字、空白的假譯文確認會擋。
  - 測試：ES 拿掉 riluzole 紀錄、頁面還原原句、停用翻譯記憶（模擬全新節錄）→ 只跑 auto_after_regen → 自動翻譯通過檢查、補上 ChEMBL 紀錄 → apply、gate 通過；之後還原原紀錄。程式檢查只擋可機械判定的錯，不判斷語意。

## 新聞關鍵字、同義詞與搜尋來源（2026-12-02）

用戶 2026-12-02 決定（TwTxGNN 試點後逐站推；規則與理由見 TwTxGNN/CLAUDE.md「新聞關鍵字的藥物連結：修誤連…」「新聞試點：擴大來源…」兩節）：
- 改前：keywords.json 的適應症關鍵字是空的（2026-03-29 起），新聞比對不到任何適應症；比對用子字串，適應症新聞頁不分預測與原適應症。
- `scripts/news_lang.py`：各站共用、依站名取設定。本站：語言 ar、在地詞放在 keywords.json 的「ar」鍵、Google News hl=ar&gl=SA&ceid=SA:ar、同義詞語言「Arabic as used in Saudi Arabia」。
- `scripts/news_links.py`：keywords.json 每次由 synonyms.json（人工）＋ data/news/synonyms_auto.json（預測病名在地同義詞）＋每個預測病名的英文標準名重建（不沿用舊條目）；related_drugs＝預測適應症對上（related_basis 記是哪個預測、等級）、original_drugs＝原適應症提到，分開列；癌症等大類詞與程式判為太寬的詞只連 L1–L4 預測；人工同義詞表的詞不做太寬判定（大類與亞型刻意列在一起）。
- `scripts/build_news_synonyms.py`：claude CLI 依固定規則給每個預測病名 0～4 個「Arabic as used in Saudi Arabia」說法（只給專指這個病的、罕見病沒有通行說法就不給），每個詞過程式檢查（本站文字、長度、不是泛稱、同一個詞不指兩個病、不跟人工表衝突，拼音文字不分大小寫）。2026-12-02：1140 個預測病名全部處理，收 670 個病名、1187 個詞，不收 76 個。
- `scripts/fetchers/google_search.py`：依 keywords.json 有預測藥物的在地詞每小時輪查 60 個（近 7 天、每詞最多 10 則），news-monitor 排程在 news_links.py 之後、process_news.py 之前跑；查到的新聞仍要被關鍵字比對到才上頁面。
- `scripts/process_news.py` 換成跟 Tw 相同的版本：適應症新聞頁分「預測適應症相關」與「原適應症提及」兩張卡、每則新聞一行「對應」依據（預測名與等級／原適應症／新聞提到本藥）、英文整詞比對、在地詞最長詞優先、全大寫短縮寫大小寫相符、沿用上次配對先以現行規則複核。
- 本站原本沒有新聞總覽頁，新增 docs/news.md（標題＝新聞頁的母頁，本站語言）。
- gate（scripts/check_seo_docs.py）擋 keywords.json 跟重算不一致、同義詞沒過檢查或有預測病名還沒處理；母目錄 .claude/rebuild_search_index.py 寫完索引會自動補同義詞並重算。
- 量測（2026-12-02 本機：搜尋跑一輪 60 詞＋既有來源）：新聞 62 則、對到 18 則；新聞頁 藥物 52、適應症 9；關鍵字 1147 個（有預測藥物 1140、有原適應症藥物 95；太寬的詞 37 個）。新聞頁由每小時排程產生，本機產生的頁沒有提交。gate exit 0。
- 異常追蹤（2026-12-03 用戶決定「每個 repo 固定一個 issue」）：news-monitor.yml 最後一步 `scripts/news_health.py`（`if: always()`，不論前面成敗都跑）。異常＝本次有步驟失敗，或某個新聞來源（data/news/*.json 裡有 fetched_at 與筆數的檔，例如 google_rss、google_search、本站 *_news）連續 3 次排程收 0 則或沒更新（google_search 全部查詢失敗也算 0 則；單次 0 則可能剛好沒新聞，不算）。異常時重開本 repo 唯一的 `news-health` issue（標題「新聞排程異常追蹤（自動）」）並留言，同樣的異常不重複留言；恢復時留言並關閉。issue 不另開，歷次重開與留言就是反覆發生的紀錄；各來源連續次數存在 issue 內文的隱藏註解，不寫進 repo。google_search.py 連線失敗或回錯誤頁（feedparser 不丟例外）改算查詢失敗。
- 來源修正（2026-12-03，用戶要求檢查 CH、FR 的 google_rss 0 則與 Tw 的慈濟嘉義來源）：`scripts/process_news.py`（30 站同一份）以前只讀來源檔的 `news` 欄，存在 `articles`／`items`（Ca／Hk／Sg 是 `{"articles": {"all": [...]}}`）的來源（多站的 google_rss.json、Ca／Hk／Sg／Eu／Th 的在地新聞）一直沒被讀到；改由 `source_items()` 轉成統一格式（日期解析不了用來源檔 fetched_at），已是統一格式的不動。`scripts/fetchers/google_rss.py` 加 `parse_with_retry`（Google News 偶爾整次回空或錯誤頁，最多試 3 次、間隔 20 秒）。`scripts/news_health.py` 來源檔從 repo 移除後不再追蹤。

## 在地試驗表與程式產生的在地事實表（2026-12-25，照 ThTxGNN 試點）

用戶 2026-12-25 決定：沒有在地仿單全文庫的那批站（量測見母 repo `.claude/LOCAL_SOURCES_20261225.md`）差異化做兩樣，
**共用程式放母 repo、各站只放薄殼**（`.claude/local_trials_lib.py`、`.claude/local_facts_table_lib.py`，由 sync_site_tools.py 同步到 `tools/txgnn/.claude/`）。

| 共用程式 | 本站薄殼 | 內容 |
|---|---|---|
| `local_trials_lib.py` | `scripts/build_local_trials.py` | 「## التجارب السريرية المسجلة في السعودية」：CTG `AREA[LocationCountry]Saudi Arabia AND AREA[StudyType]INTERVENTIONAL AND AREA[InterventionName]"<藥>"`；只收至少一個試驗機構在沙烏地阿拉伯的介入性試驗，**「مواقع البحث في السعودية」欄是 30 站不會相同的在地文字**；試驗名稱與機構名照登錄原文不翻譯；索引寫 `docs/_data/local_trials_index.json`（空清單＝本國沒有試驗，不加區塊也不列待查） |
| `local_facts_table_lib.py` | `scripts/build_local_facts_table.py` | 「## ملخص وقائع التسجيل في السعودية」：**不需要新來源**，依 `snapshots/sa_licenses.json.gz` 的 `drugs[<頁>].local`（`build_license_snapshot.py` 產生快照時依證據包 tfda.records 數出來的成分、製造商、單方／複方分布，只數在列的品項） |

跟既有「الأدلة من التجارب السريرية」一節**兩張都留**（一張問「這個預測有沒有人在做」、一張問「本藥在沙烏地有沒有登記試驗」）。紀錄走既有的 `action: section`。
阿拉伯文的數字—名詞搭配：前言與表下說明一律寫成「عدد … : N」的形式（避免 3–10 與 11+ 的 tamyīz 寫法不同而出錯）。
gate（`scripts/check_seo_docs.py` 最後兩項）：列的國別＝本站、表＝依紀錄重算、索引說有試驗卻沒有表（或相反）、同頁兩個同名標題、事實表＝依快照重算。

2026-12-25 全量：公開頁 **923**＝在地試驗表 **253** 頁（689 列）＋本國沒有試驗 **670** 頁；事實表 **923** 頁＋沒有可列事實 **0** 頁。
查詢用 CTG API（節流 1 req/1 秒）。資料更新後：`python3 scripts/build_local_trials.py --resume`（重查 CTG）、
`python3 scripts/build_local_facts_table.py --refresh`（依新快照重算，每週排程的 build_license_snapshot.py 結尾會自動跑），最後都要跑 `scripts/apply_drug_reviews.py`。
