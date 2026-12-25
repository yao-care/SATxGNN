#!/usr/bin/env python3
"""藥物頁「## ملخص وقائع التسجيل في السعودية」（程式產生的在地事實表）的薄殼（SATxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/sa_licenses.json.gz 的 drugs[<頁>].local
（scripts/build_license_snapshot.py 產生快照時依證據包 tfda.records 數出來的分布）。

本站放哪些欄（2026-12-25 量測證據包 7,553 筆現行紀錄的「非空筆數／相異值數」後才決定，只放快照真的有的）：
  ingredients   المادة الفعالة（SFDA 開放資料的 Scientific Name 原文，1,385 種寫法，100% 非空）
  manufacturer  الشركة المصنّعة（SFDA 原文，779 種，99.9% 非空；清單裡跟 Marketing Company 相同）
  kind          مستحضر أحادي／مركب（依 scripts/sync_license_tables.py 的 is_combo：成分欄以「,」分隔的個數，
                跟本站許可證表、正文張數改寫同一條規則；證據包沒有這個欄位，所以在這裡算出來再存進快照）
沒有放的欄：dosage_form、indication、approval_date、expiry_date（SFDA 清單沒有，證據包全空）。

「現行」的判定照本站 scripts/sync_license_tables.py 的 is_cancelled：license_status 不是 cancelled 就算在列
（SFDA 清單只列已註冊品項，狀態一律 Registered）。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check]
"""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

_s = importlib.util.spec_from_file_location("sa_slt_for_lf", ROOT / "scripts" / "sync_license_tables.py")
SLT = importlib.util.module_from_spec(_s)
_s.loader.exec_module(SLT)

SOURCE_RECORDS = None       # 證據包 tfda.records 全收（本站只有 SFDA 清單一個來源）
HEADING = "## ملخص وقائع التسجيل في السعودية"
BEFORE = [r"^## اعتبارات السلامة\b", r"^## الخلاصة والخطوات التالية\b",
          r"^## سجل المراجعة\b", r"^## إخلاء المسؤولية\b"]
FIELDS = [("ingredients", "المادة الفعالة (كما وردت لدى SFDA)", 6),
          ("manufacturer", "الشركة المصنّعة", 5),
          ("kind", "نوع التركيبة", 2)]


def is_valid(r):
    """照 scripts/sync_license_tables.py 的 is_cancelled：license_status 不是 cancelled 就算مسجل。"""
    return str(r.get("license_status") or "").lower() != "cancelled"


def local(records):
    """給 scripts/build_license_snapshot.py 用：證據包紀錄 → 快照的 local 區塊（kind 由本站 is_combo 算出）。"""
    recs = [dict(r, kind=("combo" if SLT.is_combo(r) else "single")) for r in records or []]
    return L.local_block(recs, FIELDS, source=SOURCE_RECORDS, valid=is_valid)


TEXT = {
    "country": "السعودية",
    "cols": ["الفئة", "البند (بالإنجليزية كما لدى SFDA)", "عدد المستحضرات المسجلة"],
    "lead": ("هذا الجدول يولّده البرنامج من بيانات التسجيل لدى الهيئة العامة للغذاء والدواء (SFDA) المستخدمة في هذا التقرير. "
             "عدد المستحضرات المسجلة لـ {drug} في هذه البيانات: {total}، منها مدرج حالياً: {valid}، ولم يعد مدرجاً: {cancelled}. "
             "الأعداد في الجدول تحسب المستحضرات المدرجة فقط، ونصوص عمود البند منقولة بالإنجليزية كما وردت لدى SFDA دون ترجمة."),
    "other": "بنود أخرى: {n}",
    "names": {"single": "مستحضر بمادة فعالة واحدة", "combo": "مستحضر مركّب"},
    "tail": ("المصدر: قائمة المستحضرات المسجلة لدى SFDA (البيانات المفتوحة) كما وردت في هذا التقرير، "
             "محسوبة على المستحضرات المدرجة حالياً، وعددها {valid}. يعيد البرنامج حساب الجدول كلما تغيّرت بيانات التسجيل. تاريخ الاطلاع: {accessed}"),
    "summary": "ملخص وقائع التسجيل في {country} (عدد المستحضرات المدرجة حالياً: {valid})",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（成分、廠商、單方／複方的分布，只數現行在列的註冊品項），不需要新來源。"
                "模型預測、證據等級與其他正文不動。"),
    "note": ("الأعداد محسوبة من بيانات التسجيل المستخدمة في هذا التقرير، ويعيد البرنامج حسابها كلما تغيّرت البيانات."),
    "source": {"title": "قائمة المستحضرات المسجلة لدى الهيئة العامة للغذاء والدواء (SFDA)",
               "url": "https://www.sfda.gov.sa/en/drugs-list"},
}

CFG = L.Cfg(ROOT, "sa", HEADING, BEFORE, TEXT, FIELDS, source=SOURCE_RECORDS)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
