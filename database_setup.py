import sqlite3
import hashlib # لاستخدامها لاحقاً في تشفير كلمات المرور

def setup_database():
    """
    يقوم هذا الإجراء بإنشاء قاعدة البيانات والجداول اللازمة للبرنامج
    وإضافة مستخدمين افتراضيين (مدير وموظف) للبدء.
    """
    try:
        conn = sqlite3.connect('kindergarten.db')
        cursor = conn.cursor()

        # جدول المستخدمين (لتسجيل الدخول)
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('Admin', 'User'))
        )''')

        # جدول الطلاب
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            address TEXT,
            parent_contact TEXT,
            monthly_fee REAL NOT NULL DEFAULT 0
        )''')

        # جدول الموظفين
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            job_title TEXT,
            phone TEXT,
            salary REAL NOT NULL DEFAULT 0,
            start_date TEXT,
            notes TEXT
        )''')

        # جدول الدفعات المالية للطلاب
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            amount_paid REAL NOT NULL,
            payment_date TEXT NOT NULL,
            FOREIGN KEY (student_id) REFERENCES students (id) ON DELETE CASCADE
        )''')

        # جدول الحضور والغياب (للطلاب والموظفين)
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            person_id INTEGER NOT NULL,
            person_type TEXT NOT NULL CHECK(person_type IN ('student', 'employee')),
            attendance_date TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('Present', 'Absent')),
            reason TEXT,
            UNIQUE(person_id, person_type, attendance_date)
        )''')

        # --- إضافة مستخدمين افتراضيين ---
        # يفضل تشفير كلمات المرور، لكن للتسهيل الآن سنتركها كنص عادي
        # كلمة المرور للمدير: admin123
        # كلمة المرور للموظف: user123
        try:
            cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                           ('admin', 'admin123', 'Admin'))
            cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                           ('user', 'user123', 'User'))
        except sqlite3.IntegrityError:
            # هذا يعني أن المستخدمين قد تم إضافتهم بالفعل، لا تفعل شيئاً
            pass

        conn.commit()
        print("✅ قاعدة البيانات والجداول تم إنشاؤها بنجاح.")

    except sqlite3.Error as e:
        print(f"❌ خطأ في قاعدة البيانات: {e}")
    finally:
        if conn:
            conn.close()

# لتشغيل الإعداد عند تنفيذ الملف مباشرة
if __name__ == '__main__':
    setup_database()