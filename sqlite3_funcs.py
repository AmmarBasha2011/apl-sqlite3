"""
APL - SQLite3 Database Library
Full SQLite3 wrapper with Arabic keywords
"""

SQLITE3_FUNCS = {
    # الاتصال بقاعدة البيانات
    "افتح_قاعدة": "sqlite3.connect",
    "اتصل_قاعدة": "sqlite3.connect",
    
    # تنفيذ الاستعلامات

    
    # جلب النتائج

    
    # التأكيد والتراجع

    
    # الإغلاق

    
    
    # الدوال المساعدة
}

SQLITE3_METHODS = {
    "مؤشر": "cursor",
    "أنشئ_مؤشر": "cursor",
    "نفذ": "execute",
    "نفذ_استعلام": "execute",
    "نفذ_كثير": "executemany",
    "نفذ_سكريبت": "executescript",
    "جلب_واحد": "fetchone",
    "جلب_الكل": "fetchall",
    "جلب_عدد": "fetchmany",
    "أغلق_مؤشر": "close",
    "تأكيد_قاعدة": "commit",
    "احفظ_قاعدة": "commit",
    "تراجع": "rollback",
    "أغلق_قاعدة": "close",
    "أغلق_اتصال": "close",
}

# خصائص الاتصال (بعد نقطة، بدون أقواس): اتصال.صف_مصنع = ...
SQLITE3_PROPS = {
    "صف_مصنع": "row_factory",
    "نص_مصنع": "text_factory",
    "عزل_مستوى": "isolation_level",
}

SQLITE3_PROP_PATTERN = r"\.(" + "|".join(sorted(SQLITE3_PROPS.keys(), key=len, reverse=True)) + r")(?![\w\u0600-\u06FF])"

SQLITE3_METHOD_PATTERN = r"\.(" + "|".join(sorted(SQLITE3_METHODS.keys(), key=len, reverse=True)) + r")\s*\("

SQLITE3_PATTERN = r"(?<!\w)(" + "|".join(sorted(SQLITE3_FUNCS.keys(), key=len, reverse=True)) + r")\s*\("

SQLITE3_HELP = [
    "# === الاتصال ===",
    "افتح_قاعدة('ملف.db')  - فتح قاعدة بيانات",
    "اتصل_قاعدة('ملف.db')   - اتصال بقاعدة",
    "# === المؤشر ===",
    "مؤشر()                 - إنشاء مؤشر",
    "أنشئ_مؤشر()           - إنشاء مؤشر",
    "# === التنفيذ ===",
    "نفذ('استعلام')        - تنفيذ استعلام",
    "نفذ_استعلام('استعلام') - تنفيذ استعلام",
    "نفذ_كثير('استعلام', بيانات) - تنفيذ كثير",
    "نفذ_سكريبت('سكريبت')   - تنفيذ سكريبت SQL",
    "# === الجلب ===",
    "جلب_واحد()            - جلب صف واحد",
    "جلب_الكل()            - جلب كل الصفوف",
    "جلب_عدد(ن)            - جلب ن صفوف",
    "# === التأكيد ===",
    "تأكد()                - تأكيد التغييرات",
    "احفظ_قاعدة()                 - حفظ التغييرات",
    "تراجع()               - تراجع عن التغييرات",
    "# === الإغلاق ===",
    "أغلق_اتصال()          - إغلاق الاتصال",
    "أغلق_مؤشر()           - إغلاق المؤشر",
    "# === الخصائص (بعد نقطة) ===",
    "اتصال.صف_مصنع         - row_factory",
    "اتصال.نص_مصنع         - text_factory",
    "اتصال.عزل_مستوى       - isolation_level",
    "أغلق_قاعدة()          - إغلاق قاعدة البيانات",
]

IMPORT_NAME = "sqlite3"
IMPORT_CHECK = r"sqlite3\."
IMPORT_STATEMENT = "import sqlite3"
