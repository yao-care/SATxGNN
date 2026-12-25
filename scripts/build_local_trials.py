#!/usr/bin/env python3
"""藥物頁「## التجارب السريرية المسجلة في السعودية」（在地試驗表）的薄殼（SATxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「الأدلة من التجارب السريرية」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、阿拉伯文字樣、插入位置、紀錄 id 前綴。

試驗標題與試驗機構名**照 ClinicalTrials.gov 原文（英文），不翻譯**；阿拉伯文是由右至左，表格的英文原文會照
markdown 的方向規則顯示在格子裡，不另加方向控制字元（跟本站其他表格一致）。

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py [--dry-run] [--check] [--check-online]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "Saudi Arabia"
HEADING = "## التجارب السريرية المسجلة في السعودية"
BEFORE = [r"^## معلومات السوق في السعودية\b", r"^## معلومات السوق في المملكة العربية السعودية\b",
          r"^## اعتبارات السلامة\b", r"^## الخلاصة والخطوات التالية\b",
          r"^## سجل المراجعة\b", r"^## إخلاء المسؤولية\b"]

TEXT = {
    "country": "السعودية",
    "cols": ["رقم التسجيل", "عنوان التجربة", "المرحلة", "الحالة", "عدد المشاركين",
             "مواقع البحث في السعودية", "الفترة"],
    "lead": ("يعرض هذا الجدول التجارب السريرية التدخلية (interventional) المسجلة في ClinicalTrials.gov التي يكون فيها "
             "{drug} تدخلاً، ويقع موقع بحث واحد على الأقل من مواقعها في {country}. "
             "يختلف هذا الجدول عن قسم «الأدلة من التجارب السريرية» في هذه الصفحة، الذي يتناول تجارب الاستطبابات التي يتنبأ بها النموذج "
             "دون تقييد بالدولة؛ أما هذا الجدول فيجيب عن سؤال: هل للدواء تجارب مسجلة في {country}؟ "
             "عناوين التجارب وأسماء مواقع البحث منقولة كما وردت في بيانات التسجيل، دون ترجمة. "
             "تسجيل التجربة ليس دليلاً على فعالية الدواء، ولا يغيّر مستوى الأدلة أو التوصيات في هذه الصفحة."),
    "fac_sep": " · ",   # 分隔符用「·」：CTG 的 facility 名稱本身含「;」（例「King Khaled Uni Hospital; Oncology」），2026-12-25 對沙烏地全部 749 個機構名實測「 · 」0 次
    "fac_more": "، ومواقع أخرى: {n}",
    "tail": ("المصدر: ClinicalTrials.gov (عامل التصفية AREA[LocationCountry]Saudi Arabia AND AREA[StudyType]INTERVENTIONAL) "
             "— عدد التجارب: {total}، ويُعرض منها في الجدول {shown}، مرتبة حسب المرحلة وعدد المشاركين. تاريخ الاطلاع: {accessed}"),
    "summary": "تجارب سريرية مسجلة في {country}: {n} (مصفاة من ClinicalTrials.gov حسب دولة موقع البحث)",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單，差異化靠 CTG 國別篩選的在地試驗表。"
                "只收本藥是介入、而且至少一個試驗機構在沙烏地阿拉伯的登記試驗；欄位照登錄原文、不翻譯，不寫 AI 的結論。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("يعرض الجدول بيانات التسجيل فقط؛ التسجيل ليس دليلاً على الفعالية، "
             "ولم يتغيّر مستوى الأدلة في هذه الصفحة بسببه."),
}

CFG = L.Cfg(ROOT, "sa", COUNTRY, HEADING, BEFORE, TEXT)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
