import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox, filedialog
import tkinter.ttk as ttk  # مهم جداً: لاستخدام ttk.Treeview
import sqlite3
import hashlib
from datetime import datetime
import os
import sys

# ReportLab imports for PDF generation
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
from reportlab.lib.units import inch # لإمكانية استخدام البوصة في تحديد الأبعاد

# =====================================================================
# دالة مساعدة للحصول على المسار الصحيح للموارد (مثل قاعدة البيانات)
# مهمة جداً لعمل الـ .exe
# =====================================================================
def get_resource_path(relative_path):
    """
    الحصول على المسار المطلق لمصدر (Resource) ، مع معالجة دليل PyInstaller المؤقت.
    """
    try:
        # لو التطبيق شغال كـ exe مجمع بواسطة PyInstaller
        base_path = sys._MEIPASS
    except AttributeError:
        # لو التطبيق شغال كسكريبت بايثون عادي
        base_path = os.path.abspath(".")
    
    return os.path.join(base_path, relative_path)

# =====================================================================
# LanguageManager Class
# =====================================================================
class LanguageManager:
    def __init__(self):
        self.current_language = "ar"  # Default to Arabic
        self.translations = {
            "en": {
                "app_title": "Kindergarten Management System",
                "username_label": "Username:",
                "password_label": "Password:",
                "login_button": "Login",
                "invalid_credentials": "Invalid username or password!",
                "login_success_admin": "Admin login successful!",
                "login_success_user": "User login successful!",
                "admin_dashboard_title": "Admin Dashboard",
                "user_dashboard_title": "User Dashboard",
                "students_menu": "Students",
                "payments_menu": "Payments",
                "attendance_menu": "Attendance",
                "employees_menu": "Employees",
                "reports_menu": "Reports",
                "change_password_menu": "Change Password",
                "logout_menu": "Logout",
                "welcome_message": "Welcome, {}",
                "dashboard_message": "Welcome to the Dashboard. Select an option from the sidebar.",
                "add_student_button": "Add Student",
                "update_student_button": "Update Student",
                "delete_student_button": "Delete Student",
                "search_student_button": "Search",
                "clear_student_fields_button": "Clear Fields",
                "student_name_label": "Full Name:",
                "student_address_label": "Address:",
                "student_parent_contact_label": "Parent Contact:",
                "student_monthly_subscription_label": "Monthly Subscription:",
                "id_col": "ID",
                "student_name_col": "Name",
                "address_col": "Address",
                "contact_col": "Contact",
                "subscription_col": "Monthly Fee",
                "paid_col": "Paid",
                "remaining_col": "Remaining",
                "student_added": "Student added successfully!",
                "student_updated": "Student updated successfully!",
                "student_deleted": "Student deleted successfully!",
                "student_exists": "Student with this name already exists.",
                "student_not_found": "Student not found.",
                "confirm_delete": "Confirm Delete",
                "confirm_delete_student": "Are you sure you want to delete this student?",
                "fill_all_fields": "Please fill in all required fields.",
                "invalid_subscription": "Monthly subscription must be a number.",
                "add_student_error": "Error adding student",
                "update_student_error": "Error updating student",
                "delete_student_error": "Error deleting student",
                "no_students_found": "No students found.",
                "select_student_to_update_delete": "Please select a student from the list to update or delete.",

                "add_payment_button": "Add Payment",
                "update_payment_button": "Update Payment",
                "delete_payment_button": "Delete Payment",
                "payment_student_name_label": "Student Name:",
                "payment_amount_label": "Amount Paid:",
                "payment_date_label": "Payment Date:",
                "payment_added": "Payment added successfully!",
                "payment_updated": "Payment updated successfully!",
                "payment_deleted": "Payment deleted successfully!",
                "invalid_amount": "Amount must be a number.",
                "invalid_date_format": "Invalid date format. Use YYYY-MM-DD.",
                "no_payments_found": "No payments found.",
                "select_payment_to_update_delete": "Please select a payment from the list to update or delete.",
                "add_payment_error": "Error adding payment",
                "update_payment_error": "Error updating payment",
                "delete_payment_error": "Error deleting payment",
                "payment_id_col": "ID",
                "payment_student_col": "Student",
                "payment_amount_col": "Amount",
                "payment_date_col": "Date",
                
                "record_attendance_button": "Record Attendance",
                "date_label": "Date:",
                "status_label": "Status:",
                "reason_label": "Reason (Optional):",
                "student_attendance": "Student Attendance",
                "employee_attendance": "Employee Attendance",
                "present": "Present",
                "absent": "Absent",
                "late": "Late",
                "attendance_recorded": "Attendance recorded successfully!",
                "attendance_exists": "Attendance for this person on this date already exists.",
                "no_attendance_records": "No attendance records found.",
                "attendance_error": "Error recording attendance",
                "select_person_and_status": "Please select a person and attendance status.",
                "student_id_col": "ID",
                "student_name_att_col": "Name",
                "att_date_col": "Date",
                "att_status_col": "Status",
                "att_reason_col": "Reason",

                "add_employee_button": "Add Employee",
                "update_employee_button": "Update Employee",
                "delete_employee_button": "Delete Employee",
                "employee_name_label": "Full Name:",
                "employee_position_label": "Position:",
                "employee_phone_label": "Phone:",
                "employee_salary_label": "Salary:",
                "employee_hire_date_label": "Hire Date (YYYY-MM-DD):",
                "employee_notes_label": "Notes:",
                "employee_added": "Employee added successfully!",
                "employee_updated": "Employee updated successfully!",
                "employee_deleted": "Employee deleted successfully!",
                "employee_exists": "Employee with this name already exists.",
                "employee_not_found": "Employee not found.",
                "confirm_delete_employee": "Are you sure you want to delete this employee?",
                "invalid_salary": "Salary must be a number.",
                "add_employee_error": "Error adding employee",
                "update_employee_error": "Error updating employee",
                "delete_employee_error": "Error deleting employee",
                "no_employees_found": "No employees found.",
                "select_employee_to_update_delete": "Please select an employee from the list to update or delete.",
                "employee_id_col": "ID",
                "employee_name_col": "Name",
                "employee_position_col": "Position",
                "employee_phone_col": "Phone",
                "employee_salary_col": "Salary",
                "employee_hire_date_col": "Hire Date",
                "employee_notes_col": "Notes",
                
                "report_type_label": "Report Type:",
                "generate_report_button": "Generate Report",
                "select_report_type": "Please select a report type.",
                "monthly_payments_summary_title": "Monthly Payments Summary Report",
                "employee_absences_title": "Employee Absences Report",
                "student_data_report_title": "Student Data Report",
                "print_report_button": "Print Report",
                "no_report_to_print": "No report has been generated yet to print.",
                "report_printed_successfully": "Report saved and opened successfully at: {}",
                "error_printing_report": "Error printing report: {}",
                "no_employee_absences": "No employee absences recorded.",
                "no_student_data": "No student data available.",

                "current_password_label": "Current Password:",
                "new_password_label": "New Password:",
                "confirm_password_label": "Confirm New Password:",
                "change_password_button": "Change Password",
                "password_changed_success": "Password changed successfully!",
                "incorrect_current_password": "Incorrect current password.",
                "passwords_do_not_match": "New password and confirmation do not match.",
                "password_change_error": "Error changing password",

                "warning": "Warning",
                "error": "Error",
                "success": "Success",
                "info": "Info",
            },
            "ar": {
                "app_title": "نظام إدارة روضة أطفال",
                "username_label": "اسم المستخدم:",
                "password_label": "كلمة المرور:",
                "login_button": "تسجيل الدخول",
                "invalid_credentials": "اسم المستخدم أو كلمة المرور غير صحيحة!",
                "login_success_admin": "تم تسجيل دخول المسؤول بنجاح!",
                "login_success_user": "تم تسجيل دخول المستخدم بنجاح!",
                "admin_dashboard_title": "لوحة تحكم المسؤول",
                "user_dashboard_title": "لوحة تحكم المستخدم",
                "students_menu": "الطلاب",
                "payments_menu": "الدفعات",
                "attendance_menu": "الحضور",
                "employees_menu": "الموظفون",
                "reports_menu": "التقارير",
                "change_password_menu": "تغيير كلمة المرور",
                "logout_menu": "تسجيل الخروج",
                "welcome_message": "أهلاً بك، {}",
                "dashboard_message": "أهلاً بك في لوحة التحكم. اختر خياراً من الشريط الجانبي.",
                "add_student_button": "إضافة طالب",
                "update_student_button": "تعديل طالب",
                "delete_student_button": "حذف طالب",
                "search_student_button": "بحث",
                "clear_student_fields_button": "مسح الحقول",
                "student_name_label": "الاسم الكامل:",
                "student_address_label": "العنوان:",
                "student_parent_contact_label": "رقم تواصل ولي الأمر:",
                "student_monthly_subscription_label": "الاشتراك الشهري:",
                "id_col": "الرقم",
                "student_name_col": "الاسم",
                "address_col": "العنوان",
                "contact_col": "التواصل",
                "subscription_col": "الاشتراك الشهري",
                "paid_col": "المدفوع",
                "remaining_col": "المتبقي",
                "student_added": "تم إضافة الطالب بنجاح!",
                "student_updated": "تم تحديث بيانات الطالب بنجاح!",
                "student_deleted": "تم حذف الطالب بنجاح!",
                "student_exists": "طالب بهذا الاسم موجود بالفعل.",
                "student_not_found": "الطالب غير موجود.",
                "confirm_delete": "تأكيد الحذف",
                "confirm_delete_student": "هل أنت متأكد من حذف هذا الطالب؟",
                "fill_all_fields": "يرجى ملء جميع الحقول المطلوبة.",
                "invalid_subscription": "يجب أن يكون الاشتراك الشهري رقماً.",
                "add_student_error": "خطأ في إضافة الطالب",
                "update_student_error": "خطأ في تحديث الطالب",
                "delete_student_error": "خطأ في حذف الطالب",
                "no_students_found": "لا يوجد طلاب مسجلون.",
                "select_student_to_update_delete": "يرجى تحديد طالب من القائمة للتعديل أو الحذف.",

                "add_payment_button": "إضافة دفعة",
                "update_payment_button": "تعديل دفعة",
                "delete_payment_button": "حذف دفعة",
                "payment_student_name_label": "اسم الطالب:",
                "payment_amount_label": "المبلغ المدفوع:",
                "payment_date_label": "تاريخ الدفعة:",
                "payment_added": "تم إضافة الدفعة بنجاح!",
                "payment_updated": "تم تحديث الدفعة بنجاح!",
                "payment_deleted": "تم حذف الدفعة بنجاح!",
                "invalid_amount": "يجب أن يكون المبلغ رقماً.",
                "invalid_date_format": "صيغة التاريخ غير صحيحة. استخدم YYYY-MM-DD.",
                "no_payments_found": "لا يوجد دفعات مسجلة.",
                "select_payment_to_update_delete": "يرجى تحديد دفعة من القائمة للتعديل أو الحذف.",
                "add_payment_error": "خطأ في إضافة دفعة",
                "update_payment_error": "خطأ في تحديث دفعة",
                "delete_payment_error": "خطأ في حذف دفعة",
                "payment_id_col": "الرقم",
                "payment_student_col": "الطالب",
                "payment_amount_col": "المبلغ",
                "payment_date_col": "التاريخ",

                "record_attendance_button": "تسجيل الحضور",
                "date_label": "التاريخ:",
                "status_label": "الحالة:",
                "reason_label": "السبب (اختياري):",
                "student_attendance": "حضور الطلاب",
                "employee_attendance": "حضور الموظفين",
                "present": "حاضر",
                "absent": "غائب",
                "late": "متأخر",
                "attendance_recorded": "تم تسجيل الحضور بنجاح!",
                "attendance_exists": "تم تسجيل الحضور لهذا الشخص في هذا التاريخ بالفعل.",
                "no_attendance_records": "لا توجد سجلات حضور.",
                "attendance_error": "خطأ في تسجيل الحضور",
                "select_person_and_status": "يرجى تحديد الشخص وحالة الحضور.",
                "student_id_col": "الرقم",
                "student_name_att_col": "الاسم",
                "att_date_col": "التاريخ",
                "att_status_col": "الحالة",
                "att_reason_col": "السبب",

                "add_employee_button": "إضافة موظف",
                "update_employee_button": "تعديل موظف",
                "delete_employee_button": "حذف موظف",
                "employee_name_label": "الاسم الكامل:",
                "employee_position_label": "الوظيفة:",
                "employee_phone_label": "رقم الهاتف:",
                "employee_salary_label": "الراتب:",
                "employee_hire_date_label": "تاريخ المباشرة (YYYY-MM-DD):",
                "employee_notes_label": "ملاحظات:",
                "employee_added": "تم إضافة الموظف بنجاح!",
                "employee_updated": "تم تحديث بيانات الموظف بنجاح!",
                "employee_deleted": "تم حذف الموظف بنجاح!",
                "employee_exists": "موظف بهذا الاسم موجود بالفعل.",
                "employee_not_found": "الموظف غير موجود.",
                "confirm_delete_employee": "هل أنت متأكد من حذف هذا الموظف؟",
                "invalid_salary": "يجب أن يكون الراتب رقماً.",
                "add_employee_error": "خطأ في إضافة الموظف",
                "update_employee_error": "خطأ في تحديث الموظف",
                "delete_employee_error": "خطأ في حذف الموظف",
                "no_employees_found": "لا يوجد موظفون مسجلون.",
                "select_employee_to_update_delete": "يرجى تحديد موظف من القائمة للتعديل أو الحذف.",
                "employee_id_col": "الرقم",
                "employee_name_col": "الاسم",
                "employee_position_col": "الوظيفة",
                "employee_phone_col": "الهاتف",
                "employee_salary_col": "الراتب",
                "employee_hire_date_col": "تاريخ المباشرة",
                "employee_notes_col": "ملاحظات",
                
                "report_type_label": "نوع التقرير:",
                "generate_report_button": "إنشاء التقرير",
                "select_report_type": "يرجى تحديد نوع التقرير.",
                "monthly_payments_summary_title": "تقرير ملخص الدفعات الشهرية",
                "employee_absences_title": "تقرير غياب الموظفين",
                "student_data_report_title": "تقرير بيانات الطلاب",
                "print_report_button": "طباعة التقرير",
                "no_report_to_print": "لم يتم إنشاء تقرير بعد للطباعة.",
                "report_printed_successfully": "تم حفظ وفتح التقرير بنجاح في: {}",
                "error_printing_report": "حدث خطأ أثناء طباعة التقرير: {}",
                "no_employee_absences": "لا توجد سجلات غياب للموظفين.",
                "no_student_data": "لا توجد بيانات طلاب متاحة.",

                "current_password_label": "كلمة المرور الحالية:",
                "new_password_label": "كلمة المرور الجديدة:",
                "confirm_password_label": "تأكيد كلمة المرور الجديدة:",
                "change_password_button": "تغيير كلمة المرور",
                "password_changed_success": "تم تغيير كلمة المرور بنجاح!",
                "incorrect_current_password": "كلمة المرور الحالية غير صحيحة.",
                "passwords_do_not_match": "كلمة المرور الجديدة وتأكيدها غير متطابقين.",
                "password_change_error": "خطأ في تغيير كلمة المرور",

                "warning": "تحذير",
                "error": "خطأ",
                "success": "نجاح",
                "info": "معلومات",
            }
        }

    def get_text(self, key):
        return self.translations[self.current_language].get(key, key)

    def set_language(self, lang):
        self.current_language = lang

# =====================================================================
# KindergartenApp (Login Window)
# =====================================================================
class KindergartenApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("800x600")
        self.title("Kindergarten Management System")
        self.set_appearance_mode("System") # Default system theme

        self.lang_manager = LanguageManager() # Initialize LanguageManager
        
        # --- Database Connection ---
        # استخدام الدالة get_resource_path لتحديد مسار قاعدة البيانات الدائم
        db_file_name = "kindergarten.db"
        self.db_path = get_resource_path(db_file_name) 
        self.db_conn = sqlite3.connect(self.db_path)
        self.init_db() # Call init_db to create tables if they don't exist
        # --- End Database Connection ---

        self.login_frame = ctk.CTkFrame(self)
        self.login_frame.pack(expand=True, fill="both", padx=20, pady=20)

        self.login_frame.grid_columnconfigure(0, weight=1)
        self.login_frame.grid_columnconfigure(1, weight=1)
        self.login_frame.grid_rowconfigure((0,1,2,3,4,5), weight=1)

        self.username_label = ctk.CTkLabel(self.login_frame, text="")
        self.username_label.grid(row=0, column=0, padx=10, pady=10, sticky="e")

        self.username_entry = ctk.CTkEntry(self.login_frame, width=200)
        self.username_entry.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        self.password_label = ctk.CTkLabel(self.login_frame, text="")
        self.password_label.grid(row=1, column=0, padx=10, pady=10, sticky="e")

        self.password_entry = ctk.CTkEntry(self.login_frame, width=200, show="*")
        self.password_entry.grid(row=1, column=1, padx=10, pady=10, sticky="w")
        self.password_entry.bind("<Return>", lambda event: self.login()) # Bind Enter key

        self.login_button = ctk.CTkButton(self.login_frame, text="", command=self.login)
        self.login_button.grid(row=2, column=0, columnspan=2, padx=10, pady=20)

        self.language_options = ["English", "العربية"]
        self.language_menu = ctk.CTkOptionMenu(self.login_frame, values=self.language_options,
                                               command=self.set_app_language)
        self.language_menu.grid(row=3, column=0, columnspan=2, padx=10, pady=10)
        
        # Initial language update
        self.update_login_texts()
        self.set_app_language(self.lang_manager.get_text("العربية")) # Set initial menu value

    def init_db(self):
        cursor = self.db_conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'User'
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL UNIQUE,
                address TEXT,
                parent_contact TEXT,
                monthly_subscription REAL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                amount REAL,
                payment_date TEXT,
                FOREIGN KEY(student_id) REFERENCES students(id)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL UNIQUE,
                position TEXT,
                phone TEXT,
                salary REAL,
                hire_date TEXT,
                notes TEXT
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                person_id INTEGER NOT NULL,
                person_type TEXT NOT NULL, -- 'student' or 'employee'
                attendance_date TEXT NOT NULL,
                status TEXT NOT NULL, -- 'present', 'absent', 'late'
                reason TEXT
            )
        """)
        self.db_conn.commit()

        # Add default admin user if not exists
        cursor.execute("SELECT * FROM users WHERE username = 'admin'")
        if not cursor.fetchone():
            hashed_password = hashlib.sha256("admin123".encode()).hexdigest()
            cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", ('admin', hashed_password, 'Admin'))
            self.db_conn.commit()
            print("Default admin user created.")
        else:
            print("Admin user already exists.")

    def set_app_language(self, choice):
        if choice == "English":
            self.lang_manager.set_language("en")
        elif choice == "العربية":
            self.lang_manager.set_language("ar")
        
        self.update_login_texts()
        self.language_menu.set(choice) # Update menu display

    def update_login_texts(self):
        self.title(self.lang_manager.get_text("app_title"))
        self.username_label.configure(text=self.lang_manager.get_text("username_label"))
        self.password_label.configure(text=self.lang_manager.get_text("password_label"))
        self.login_button.configure(text=self.lang_manager.get_text("login_button"))

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        cursor = self.db_conn.cursor()
        cursor.execute("SELECT role FROM users WHERE username = ? AND password = ?", (username, hashed_password))
        result = cursor.fetchone()

        if result:
            user_role = result[0]
            if user_role == "Admin":
                messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("login_success_admin"))
            else:
                messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("login_success_user"))
            
            self.withdraw() # Hide login window
            self.dashboard = MainDashboard(self, user_role, username, self.db_conn, self.lang_manager)
            self.dashboard.protocol("WM_DELETE_WINDOW", self.on_dashboard_close) # Handle dashboard close
            self.dashboard.mainloop() # Start dashboard event loop

        else:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_credentials"))

    def on_dashboard_close(self):
        # Handle cleanup or re-showing the login window if needed
        self.dashboard.destroy()
        self.deiconify() # Show login window again
        self.username_entry.delete(0, 'end')
        self.password_entry.delete(0, 'end')

# =====================================================================
# MainDashboard Class
# =====================================================================
class MainDashboard(ctk.CTkToplevel):
    def __init__(self, master, user_role, username, db_connection, language_manager):
        super().__init__(master)
        self.master = master
        self.user_role = user_role
        self.username = username
        self.db_conn = db_connection
        self.lang_manager = language_manager

        self.geometry("1200x800")
        self.title(self.lang_manager.get_text("admin_dashboard_title") if user_role == "Admin" else self.lang_manager.get_text("user_dashboard_title"))
        self.set_appearance_mode("System")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.create_widgets()
        self.update_dashboard_texts() # Initial text update

    def create_widgets(self):
        # Sidebar Frame
        self.sidebar_frame = ctk.CTkFrame(self, width=180, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, rowspan=6, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(7, weight=1) # عشان الازرار اللي تحت

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text=self.lang_manager.get_text("app_title"), font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=20)

        # Helper for sidebar buttons
        def create_sidebar_button(text_key, command, row):
            btn = ctk.CTkButton(self.sidebar_frame, text=self.lang_manager.get_text(text_key),
                                command=command, anchor="w", fg_color="transparent",
                                hover_color=self.master._apply_appearance_mode(ctk.ThemeManager.theme["CTkButton"]["hover_color"]))
            btn.grid(row=row, column=0, padx=20, pady=5, sticky="ew")
            return btn

        self.students_btn = create_sidebar_button("students_menu", lambda: self.show_section("students"), 1)
        self.payments_btn = create_sidebar_button("payments_menu", lambda: self.show_section("payments"), 2)
        self.attendance_btn = create_sidebar_button("attendance_menu", lambda: self.show_section("attendance"), 3)

        if self.user_role == "Admin":
            self.employees_btn = create_sidebar_button("employees_menu", lambda: self.show_section("employees"), 4)
            self.reports_btn = create_sidebar_button("reports_menu", lambda: self.show_section("reports"), 5)
        else:
            self.employees_btn = None
            self.reports_btn = None

        self.change_password_btn = create_sidebar_button("change_password_menu", lambda: self.show_section("change_password"), 6)
        
        self.logout_btn = create_sidebar_button("logout_menu", self.logout, 8) # A bit lower

        # Content Frame
        self.content_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.content_frame.grid(row=0, column=1, rowspan=6, sticky="nsew", padx=20, pady=20)
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(0, weight=1)

        # Initial message
        self.dashboard_message_label = ctk.CTkLabel(self.content_frame, text=self.lang_manager.get_text("dashboard_message"), font=ctk.CTkFont(size=18))
        self.dashboard_message_label.grid(row=0, column=0, padx=20, pady=20, sticky="n")

        self.show_section("students") # Default section

    def update_dashboard_texts(self):
        self.title(self.lang_manager.get_text("admin_dashboard_title") if self.user_role == "Admin" else self.lang_manager.get_text("user_dashboard_title"))
        self.logo_label.configure(text=self.lang_manager.get_text("app_title"))
        self.students_btn.configure(text=self.lang_manager.get_text("students_menu"))
        self.payments_btn.configure(text=self.lang_manager.get_text("payments_menu"))
        self.attendance_btn.configure(text=self.lang_manager.get_text("attendance_menu"))
        if self.employees_btn:
            self.employees_btn.configure(text=self.lang_manager.get_text("employees_menu"))
        if self.reports_btn:
            self.reports_btn.configure(text=self.lang_manager.get_text("reports_menu"))
        self.change_password_btn.configure(text=self.lang_manager.get_text("change_password_menu"))
        self.logout_btn.configure(text=self.lang_manager.get_text("logout_menu"))
        self.dashboard_message_label.configure(text=self.lang_manager.get_text("dashboard_message"))
        
        # Update current section if visible
        if hasattr(self, 'current_section_frame'):
            if isinstance(self.current_section_frame, StudentsSection):
                self.current_section_frame.update_texts()
            elif isinstance(self.current_section_frame, PaymentsSection):
                self.current_section_frame.update_texts()
            elif isinstance(self.current_section_frame, AttendanceSection):
                self.current_section_frame.update_texts()
            elif isinstance(self.current_section_frame, EmployeesSection):
                self.current_section_frame.update_texts()
            elif isinstance(self.current_section_frame, ReportsSection):
                self.current_section_frame.update_texts()
            elif isinstance(self.current_section_frame, ChangePasswordSection):
                self.current_section_frame.update_texts()

    def show_section(self, section_name):
        # Destroy current section frame if it exists
        if hasattr(self, 'current_section_frame') and self.current_section_frame is not None:
            self.current_section_frame.destroy()
            self.current_section_frame = None # Reset reference

        if section_name == "students":
            self.current_section_frame = StudentsSection(self.content_frame, self.db_conn, self.lang_manager)
        elif section_name == "payments":
            self.current_section_frame = PaymentsSection(self.content_frame, self.db_conn, self.lang_manager)
        elif section_name == "attendance":
            self.current_section_frame = AttendanceSection(self.content_frame, self.db_conn, self.lang_manager)
        elif section_name == "employees" and self.user_role == "Admin":
            self.current_section_frame = EmployeesSection(self.content_frame, self.db_conn, self.lang_manager)
        elif section_name == "reports" and self.user_role == "Admin":
            self.current_section_frame = ReportsSection(self.content_frame, self.db_conn, self.lang_manager, self.user_role)
        elif section_name == "change_password":
            self.current_section_frame = ChangePasswordSection(self.content_frame, self.db_conn, self.lang_manager, self.username)
        else:
            self.current_section_frame = ctk.CTkLabel(self.content_frame, text=self.lang_manager.get_text("dashboard_message"), font=ctk.CTkFont(size=18))
            self.current_section_frame.grid(row=0, column=0, padx=20, pady=20, sticky="n")

        if self.current_section_frame:
            # Grid the new section frame (make sure it fills the content_frame)
            self.current_section_frame.grid(row=0, column=0, sticky="nsew")

    def logout(self):
        confirm = messagebox.askyesno(self.lang_manager.get_text("confirm_delete"), self.lang_manager.get_text("logout_menu"))
        if confirm:
            self.destroy() # Close dashboard
            self.master.deiconify() # Show login window
            self.master.username_entry.delete(0, 'end')
            self.master.password_entry.delete(0, 'end')

# =====================================================================
# StudentsSection
# =====================================================================
class StudentsSection(ctk.CTkFrame):
    def __init__(self, master, db_connection, language_manager):
        super().__init__(master)
        self.db_conn = db_connection
        self.lang_manager = language_manager
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)

        # Input fields
        self.name_label = ctk.CTkLabel(self, text="")
        self.name_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.name_entry = ctk.CTkEntry(self, width=200)
        self.name_entry.grid(row=0, column=1, padx=10, pady=5, sticky="w")

        self.address_label = ctk.CTkLabel(self, text="")
        self.address_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.address_entry = ctk.CTkEntry(self, width=200)
        self.address_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        self.contact_label = ctk.CTkLabel(self, text="")
        self.contact_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.contact_entry = ctk.CTkEntry(self, width=200)
        self.contact_entry.grid(row=2, column=1, padx=10, pady=5, sticky="w")

        self.subscription_label = ctk.CTkLabel(self, text="")
        self.subscription_label.grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.subscription_entry = ctk.CTkEntry(self, width=200)
        self.subscription_entry.grid(row=3, column=1, padx=10, pady=5, sticky="w")

        # Buttons
        self.add_button = ctk.CTkButton(self, text="", command=self.add_student)
        self.add_button.grid(row=0, column=2, padx=10, pady=5, sticky="ew")

        self.update_button = ctk.CTkButton(self, text="", command=self.update_student)
        self.update_button.grid(row=1, column=2, padx=10, pady=5, sticky="ew")

        self.delete_button = ctk.CTkButton(self, text="", command=self.delete_student)
        self.delete_button.grid(row=2, column=2, padx=10, pady=5, sticky="ew")

        self.clear_button = ctk.CTkButton(self, text="", command=self.clear_fields)
        self.clear_button.grid(row=3, column=2, padx=10, pady=5, sticky="ew")

        # Search
        self.search_entry = ctk.CTkEntry(self, width=200, placeholder_text="Search by name...")
        self.search_entry.grid(row=4, column=0, padx=10, pady=10, sticky="ew")
        self.search_button = ctk.CTkButton(self, text="", command=self.search_student)
        self.search_button.grid(row=4, column=1, padx=10, pady=10, sticky="ew")

        # **CTkTreeview replacement with ttk.Treeview**
        # Create a frame to hold the Treeview and its scrollbar
        self.tree_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.tree_frame.grid(row=5, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
        self.tree_frame.grid_rowconfigure(0, weight=1)
        self.tree_frame.grid_columnconfigure(0, weight=1)

        self.students_tree = ttk.Treeview(self.tree_frame, 
                                          columns=("ID", "Name", "Address", "Contact", "Monthly Fee"), 
                                          show="headings")
        self.students_tree.grid(row=0, column=0, sticky="nsew")

        # Scrollbar for Treeview
        self.tree_scrollbar_y = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.students_tree.yview)
        self.tree_scrollbar_y.grid(row=0, column=1, sticky="ns")
        self.students_tree.configure(yscrollcommand=self.tree_scrollbar_y.set)

        self.tree_scrollbar_x = ttk.Scrollbar(self.tree_frame, orient="horizontal", command=self.students_tree.xview)
        self.tree_scrollbar_x.grid(row=1, column=0, sticky="ew")
        self.students_tree.configure(xscrollcommand=self.tree_scrollbar_x.set)

        # Define column headings and widths
        self.students_tree.heading("ID", text=self.lang_manager.get_text("id_col"))
        self.students_tree.column("ID", width=40, stretch=tk.NO, anchor="center") # Fixed width, no stretching

        self.students_tree.heading("Name", text=self.lang_manager.get_text("student_name_col"))
        self.students_tree.column("Name", width=150, stretch=tk.YES, anchor="w")

        self.students_tree.heading("Address", text=self.lang_manager.get_text("address_col"))
        self.students_tree.column("Address", width=150, stretch=tk.YES, anchor="w")

        self.students_tree.heading("Contact", text=self.lang_manager.get_text("contact_col"))
        self.students_tree.column("Contact", width=100, stretch=tk.NO, anchor="w")

        self.students_tree.heading("Monthly Fee", text=self.lang_manager.get_text("subscription_col"))
        self.students_tree.column("Monthly Fee", width=90, stretch=tk.NO, anchor="center")

        # Bind select event to fill fields
        self.students_tree.bind("<<TreeviewSelect>>", self.on_student_select)
        
        # Load data initially
        self.load_students_data()
        self.update_texts()

    def update_texts(self):
        self.name_label.configure(text=self.lang_manager.get_text("student_name_label"))
        self.address_label.configure(text=self.lang_manager.get_text("student_address_label"))
        self.contact_label.configure(text=self.lang_manager.get_text("student_parent_contact_label"))
        self.subscription_label.configure(text=self.lang_manager.get_text("student_monthly_subscription_label"))
        self.add_button.configure(text=self.lang_manager.get_text("add_student_button"))
        self.update_button.configure(text=self.lang_manager.get_text("update_student_button"))
        self.delete_button.configure(text=self.lang_manager.get_text("delete_student_button"))
        self.search_button.configure(text=self.lang_manager.get_text("search_student_button"))
        self.clear_button.configure(text=self.lang_manager.get_text("clear_student_fields_button"))
        self.search_entry.configure(placeholder_text=self.lang_manager.get_text("search_student_button"))
        
        # Update Treeview headings
        self.students_tree.heading("ID", text=self.lang_manager.get_text("id_col"))
        self.students_tree.heading("Name", text=self.lang_manager.get_text("student_name_col"))
        self.students_tree.heading("Address", text=self.lang_manager.get_text("address_col"))
        self.students_tree.heading("Contact", text=self.lang_manager.get_text("contact_col"))
        self.students_tree.heading("Monthly Fee", text=self.lang_manager.get_text("subscription_col"))
        
        # Reload data to apply potential text changes in data itself (if any, though not for students currently)
        self.load_students_data()

    def load_students_data(self, search_query=None):
        cursor = self.db_conn.cursor()
        if search_query:
            cursor.execute("SELECT id, full_name, address, parent_contact, monthly_subscription FROM students WHERE full_name LIKE ?", ('%' + search_query + '%',))
        else:
            cursor.execute("SELECT id, full_name, address, parent_contact, monthly_subscription FROM students")
        students = cursor.fetchall()

        # Clear existing data in Treeview
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)

        if not students:
            # Optionally show a message in the treeview or elsewhere
            # self.students_tree.insert("", "end", values=[self.lang_manager.get_text("no_students_found"), "", "", "", ""], tags=('center_align',))
            pass # Keep it empty if no students
        else:
            for student in students:
                self.students_tree.insert("", "end", values=student)

    def on_student_select(self, event):
        selected_item = self.students_tree.focus()
        if selected_item:
            values = self.students_tree.item(selected_item, 'values')
            self.clear_fields()
            self.name_entry.insert(0, values[1]) # Full Name
            self.address_entry.insert(0, values[2]) # Address
            self.contact_entry.insert(0, values[3]) # Parent Contact
            self.subscription_entry.insert(0, values[4]) # Monthly Subscription

    def add_student(self):
        name = self.name_entry.get()
        address = self.address_entry.get()
        contact = self.contact_entry.get()
        subscription = self.subscription_entry.get()

        if not name or not contact or not subscription:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("fill_all_fields"))
            return

        try:
            subscription = float(subscription)
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_subscription"))
            return

        try:
            cursor = self.db_conn.cursor()
            cursor.execute("INSERT INTO students (full_name, address, parent_contact, monthly_subscription) VALUES (?, ?, ?, ?)",
                           (name, address, contact, subscription))
            self.db_conn.commit()
            messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("student_added"))
            self.clear_fields()
            self.load_students_data() # Refresh data in Treeview

        except sqlite3.IntegrityError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("student_exists"))
        except Exception as e:
            messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('add_student_error')}: {e}")

    def update_student(self):
        selected_item = self.students_tree.focus()
        if not selected_item:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("select_student_to_update_delete"))
            return

        student_id = self.students_tree.item(selected_item, 'values')[0]
        name = self.name_entry.get()
        address = self.address_entry.get()
        contact = self.contact_entry.get()
        subscription = self.subscription_entry.get()

        if not name or not contact or not subscription:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("fill_all_fields"))
            return
        try:
            subscription = float(subscription)
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_subscription"))
            return

        try:
            cursor = self.db_conn.cursor()
            cursor.execute("UPDATE students SET full_name = ?, address = ?, parent_contact = ?, monthly_subscription = ? WHERE id = ?",
                           (name, address, contact, subscription, student_id))
            self.db_conn.commit()
            messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("student_updated"))
            self.clear_fields()
            self.load_students_data() # Refresh data in Treeview

        except sqlite3.IntegrityError: # In case of duplicate name during update
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("student_exists"))
        except Exception as e:
            messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('update_student_error')}: {e}")

    def delete_student(self):
        selected_item = self.students_tree.focus()
        if not selected_item:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("select_student_to_update_delete"))
            return

        student_id = self.students_tree.item(selected_item, 'values')[0]
        confirm = messagebox.askyesno(self.lang_manager.get_text("confirm_delete"), self.lang_manager.get_text("confirm_delete_student"))

        if confirm:
            try:
                cursor = self.db_conn.cursor()
                cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
                self.db_conn.commit()
                messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("student_deleted"))
                self.clear_fields()
                self.load_students_data() # Refresh data in Treeview
            except Exception as e:
                messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('delete_student_error')}: {e}")

    def search_student(self):
        query = self.search_entry.get()
        self.load_students_data(query)

    def clear_fields(self):
        self.name_entry.delete(0, "end")
        self.address_entry.delete(0, "end")
        self.contact_entry.delete(0, "end")
        self.subscription_entry.delete(0, "end")
        self.search_entry.delete(0, "end")
        self.students_tree.selection_remove(self.students_tree.focus()) # Deselect any selected item

# =====================================================================
# PaymentsSection
# =====================================================================
class PaymentsSection(ctk.CTkFrame):
    def __init__(self, master, db_connection, language_manager):
        super().__init__(master)
        self.db_conn = db_connection
        self.lang_manager = language_manager
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)

        # Input fields
        self.student_name_label = ctk.CTkLabel(self, text="")
        self.student_name_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")
        
        # Dropdown for student names
        self.student_names = self._get_student_names()
        self.student_name_optionmenu = ctk.CTkOptionMenu(self, values=self.student_names, width=200)
        self.student_name_optionmenu.grid(row=0, column=1, padx=10, pady=5, sticky="w")
        if self.student_names:
            self.student_name_optionmenu.set(self.student_names[0]) # Set default value
        else:
            self.student_name_optionmenu.set(self.lang_manager.get_text("no_students_found")) # No students message

        self.amount_label = ctk.CTkLabel(self, text="")
        self.amount_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.amount_entry = ctk.CTkEntry(self, width=200)
        self.amount_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        self.payment_date_label = ctk.CTkLabel(self, text="")
        self.payment_date_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.payment_date_entry = ctk.CTkEntry(self, width=200, placeholder_text="YYYY-MM-DD")
        self.payment_date_entry.grid(row=2, column=1, padx=10, pady=5, sticky="w")
        self.payment_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d")) # Default to today

        # Buttons
        self.add_button = ctk.CTkButton(self, text="", command=self.add_payment)
        self.add_button.grid(row=0, column=2, padx=10, pady=5, sticky="ew")

        self.update_button = ctk.CTkButton(self, text="", command=self.update_payment)
        self.update_button.grid(row=1, column=2, padx=10, pady=5, sticky="ew")

        self.delete_button = ctk.CTkButton(self, text="", command=self.delete_payment)
        self.delete_button.grid(row=2, column=2, padx=10, pady=5, sticky="ew")

        self.clear_button = ctk.CTkButton(self, text="", command=self.clear_fields)
        self.clear_button.grid(row=3, column=2, padx=10, pady=5, sticky="ew")

        # **CTkTreeview replacement with ttk.Treeview**
        self.tree_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.tree_frame.grid(row=4, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
        self.tree_frame.grid_rowconfigure(0, weight=1)
        self.tree_frame.grid_columnconfigure(0, weight=1)

        self.payments_tree = ttk.Treeview(self.tree_frame, 
                                          columns=("ID", "Student Name", "Amount Paid", "Payment Date"), 
                                          show="headings")
        self.payments_tree.grid(row=0, column=0, sticky="nsew")

        self.tree_scrollbar_y = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.payments_tree.yview)
        self.tree_scrollbar_y.grid(row=0, column=1, sticky="ns")
        self.payments_tree.configure(yscrollcommand=self.tree_scrollbar_y.set)

        self.tree_scrollbar_x = ttk.Scrollbar(self.tree_frame, orient="horizontal", command=self.payments_tree.xview)
        self.tree_scrollbar_x.grid(row=1, column=0, sticky="ew")
        self.payments_tree.configure(xscrollcommand=self.tree_scrollbar_x.set)

        # Define column headings and widths
        self.payments_tree.heading("ID", text=self.lang_manager.get_text("payment_id_col"))
        self.payments_tree.column("ID", width=40, stretch=tk.NO, anchor="center")

        self.payments_tree.heading("Student Name", text=self.lang_manager.get_text("payment_student_col"))
        self.payments_tree.column("Student Name", width=150, stretch=tk.YES, anchor="w")

        self.payments_tree.heading("Amount Paid", text=self.lang_manager.get_text("payment_amount_col"))
        self.payments_tree.column("Amount Paid", width=90, stretch=tk.NO, anchor="center")

        self.payments_tree.heading("Payment Date", text=self.lang_manager.get_text("payment_date_col"))
        self.payments_tree.column("Payment Date", width=100, stretch=tk.NO, anchor="center")

        # Bind select event to fill fields
        self.payments_tree.bind("<<TreeviewSelect>>", self.on_payment_select)
        
        # Load data initially
        self.load_payments_data()
        self.update_texts()

    def update_texts(self):
        self.student_name_label.configure(text=self.lang_manager.get_text("payment_student_name_label"))
        self.amount_label.configure(text=self.lang_manager.get_text("payment_amount_label"))
        self.payment_date_label.configure(text=self.lang_manager.get_text("payment_date_label"))
        self.add_button.configure(text=self.lang_manager.get_text("add_payment_button"))
        self.update_button.configure(text=self.lang_manager.get_text("update_payment_button"))
        self.delete_button.configure(text=self.lang_manager.get_text("delete_payment_button"))
        self.clear_button.configure(text=self.lang_manager.get_text("clear_student_fields_button")) # Reusing clear fields text

        # Update dropdown values
        self.student_names = self._get_student_names()
        current_selection = self.student_name_optionmenu.get()
        self.student_name_optionmenu.configure(values=self.student_names)
        if current_selection in self.student_names:
            self.student_name_optionmenu.set(current_selection)
        elif self.student_names:
            self.student_name_optionmenu.set(self.student_names[0])
        else:
            self.student_name_optionmenu.set(self.lang_manager.get_text("no_students_found"))
        
        # Update Treeview headings
        self.payments_tree.heading("ID", text=self.lang_manager.get_text("payment_id_col"))
        self.payments_tree.heading("Student Name", text=self.lang_manager.get_text("payment_student_col"))
        self.payments_tree.heading("Amount Paid", text=self.lang_manager.get_text("payment_amount_col"))
        self.payments_tree.heading("Payment Date", text=self.lang_manager.get_text("payment_date_col"))
        
        self.load_payments_data()

    def _get_student_names(self):
        cursor = self.db_conn.cursor()
        cursor.execute("SELECT full_name FROM students")
        return [row[0] for row in cursor.fetchall()]

    def load_payments_data(self):
        cursor = self.db_conn.cursor()
        cursor.execute("""
            SELECT p.id, s.full_name, p.amount, p.payment_date
            FROM payments p
            JOIN students s ON p.student_id = s.id
            ORDER BY p.payment_date DESC
        """)
        payments = cursor.fetchall()

        for item in self.payments_tree.get_children():
            self.payments_tree.delete(item)

        if not payments:
            # self.payments_tree.insert("", "end", values=[self.lang_manager.get_text("no_payments_found"), "", "", ""], tags=('center_align',))
            pass
        else:
            for payment in payments:
                self.payments_tree.insert("", "end", values=payment)

    def on_payment_select(self, event):
        selected_item = self.payments_tree.focus()
        if selected_item:
            values = self.payments_tree.item(selected_item, 'values')
            self.clear_fields()
            self.student_name_optionmenu.set(values[1]) # Student Name
            self.amount_entry.insert(0, values[2]) # Amount Paid
            self.payment_date_entry.insert(0, values[3]) # Payment Date

    def add_payment(self):
        student_name = self.student_name_optionmenu.get()
        amount = self.amount_entry.get()
        payment_date = self.payment_date_entry.get()

        if student_name == self.lang_manager.get_text("no_students_found"):
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("no_students_found_to_add_payment")) # Need new lang key
            return

        if not student_name or not amount or not payment_date:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("fill_all_fields"))
            return

        try:
            amount = float(amount)
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_amount"))
            return
        
        try:
            datetime.strptime(payment_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_date_format"))
            return

        try:
            cursor = self.db_conn.cursor()
            cursor.execute("SELECT id FROM students WHERE full_name = ?", (student_name,))
            student_id = cursor.fetchone()[0]

            cursor.execute("INSERT INTO payments (student_id, amount, payment_date) VALUES (?, ?, ?)",
                           (student_id, amount, payment_date))
            self.db_conn.commit()
            messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("payment_added"))
            self.clear_fields()
            self.load_payments_data() # Refresh data

        except Exception as e:
            messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('add_payment_error')}: {e}")

    def update_payment(self):
        selected_item = self.payments_tree.focus()
        if not selected_item:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("select_payment_to_update_delete"))
            return

        payment_id = self.payments_tree.item(selected_item, 'values')[0]
        student_name = self.student_name_optionmenu.get()
        amount = self.amount_entry.get()
        payment_date = self.payment_date_entry.get()

        if not student_name or not amount or not payment_date:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("fill_all_fields"))
            return
        try:
            amount = float(amount)
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_amount"))
            return
        try:
            datetime.strptime(payment_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_date_format"))
            return

        try:
            cursor = self.db_conn.cursor()
            cursor.execute("SELECT id FROM students WHERE full_name = ?", (student_name,))
            student_id = cursor.fetchone()[0]

            cursor.execute("UPDATE payments SET student_id = ?, amount = ?, payment_date = ? WHERE id = ?",
                           (student_id, amount, payment_date, payment_id))
            self.db_conn.commit()
            messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("payment_updated"))
            self.clear_fields()
            self.load_payments_data() # Refresh data

        except Exception as e:
            messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('update_payment_error')}: {e}")

    def delete_payment(self):
        selected_item = self.payments_tree.focus()
        if not selected_item:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("select_payment_to_update_delete"))
            return

        payment_id = self.payments_tree.item(selected_item, 'values')[0]
        confirm = messagebox.askyesno(self.lang_manager.get_text("confirm_delete"), self.lang_manager.get_text("confirm_delete_payment")) # Need new lang key

        if confirm:
            try:
                cursor = self.db_conn.cursor()
                cursor.execute("DELETE FROM payments WHERE id = ?", (payment_id,))
                self.db_conn.commit()
                messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("payment_deleted"))
                self.clear_fields()
                self.load_payments_data() # Refresh data
            except Exception as e:
                messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('delete_payment_error')}: {e}")

    def clear_fields(self):
        if self.student_names:
            self.student_name_optionmenu.set(self.student_names[0]) # Reset to first student
        else:
            self.student_name_optionmenu.set(self.lang_manager.get_text("no_students_found"))
        self.amount_entry.delete(0, "end")
        self.payment_date_entry.delete(0, "end")
        self.payment_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.payments_tree.selection_remove(self.payments_tree.focus())

# =====================================================================
# AttendanceSection
# =====================================================================
class AttendanceSection(ctk.CTkFrame):
    def __init__(self, master, db_connection, language_manager):
        super().__init__(master)
        self.db_conn = db_connection
        self.lang_manager = language_manager
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.attendance_type_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.attendance_type_frame.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
        self.attendance_type_frame.grid_columnconfigure(0, weight=1)
        self.attendance_type_frame.grid_columnconfigure(1, weight=1)

        self.student_attendance_btn = ctk.CTkButton(self.attendance_type_frame, text="", command=self.show_student_attendance_section)
        self.student_attendance_btn.grid(row=0, column=0, padx=5, pady=5, sticky="ew")

        self.employee_attendance_btn = ctk.CTkButton(self.attendance_type_frame, text="", command=self.show_employee_attendance_section)
        self.employee_attendance_btn.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        self.attendance_content_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.attendance_content_frame.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")
        self.attendance_content_frame.grid_rowconfigure(0, weight=1)
        self.attendance_content_frame.grid_columnconfigure(0, weight=1)

        self.current_attendance_frame = None

        self.update_texts()
        self.show_student_attendance_section() # Default to student attendance

    def update_texts(self):
        self.student_attendance_btn.configure(text=self.lang_manager.get_text("student_attendance"))
        self.employee_attendance_btn.configure(text=self.lang_manager.get_text("employee_attendance"))
        if self.current_attendance_frame:
            self.current_attendance_frame.update_texts()

    def show_student_attendance_section(self):
        if self.current_attendance_frame:
            self.current_attendance_frame.destroy()
        self.current_attendance_frame = StudentAttendanceFrame(self.attendance_content_frame, self.db_conn, self.lang_manager)
        self.current_attendance_frame.grid(row=0, column=0, sticky="nsew")

    def show_employee_attendance_section(self):
        if self.current_attendance_frame:
            self.current_attendance_frame.destroy()
        self.current_attendance_frame = EmployeeAttendanceFrame(self.attendance_content_frame, self.db_conn, self.lang_manager)
        self.current_attendance_frame.grid(row=0, column=0, sticky="nsew")

class StudentAttendanceFrame(ctk.CTkFrame):
    def __init__(self, master, db_connection, language_manager):
        super().__init__(master)
        self.db_conn = db_connection
        self.lang_manager = language_manager
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)

        self.student_name_label = ctk.CTkLabel(self, text="")
        self.student_name_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.student_names = self._get_student_names()
        self.student_name_optionmenu = ctk.CTkOptionMenu(self, values=self.student_names, width=200)
        self.student_name_optionmenu.grid(row=0, column=1, padx=10, pady=5, sticky="w")
        if self.student_names:
            self.student_name_optionmenu.set(self.student_names[0])
        else:
            self.student_name_optionmenu.set(self.lang_manager.get_text("no_students_found"))

        self.date_label = ctk.CTkLabel(self, text="")
        self.date_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.date_entry = ctk.CTkEntry(self, width=200, placeholder_text="YYYY-MM-DD")
        self.date_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        self.status_label = ctk.CTkLabel(self, text="")
        self.status_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.status_options = [self.lang_manager.get_text("present"), self.lang_manager.get_text("absent"), self.lang_manager.get_text("late")]
        self.status_optionmenu = ctk.CTkOptionMenu(self, values=self.status_options, width=200)
        self.status_optionmenu.grid(row=2, column=1, padx=10, pady=5, sticky="w")
        self.status_optionmenu.set(self.lang_manager.get_text("present"))

        self.reason_label = ctk.CTkLabel(self, text="")
        self.reason_label.grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.reason_entry = ctk.CTkEntry(self, width=200)
        self.reason_entry.grid(row=3, column=1, padx=10, pady=5, sticky="w")

        self.record_button = ctk.CTkButton(self, text="", command=self.record_attendance)
        self.record_button.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

        # **CTkTreeview replacement with ttk.Treeview**
        self.tree_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.tree_frame.grid(row=5, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
        self.tree_frame.grid_rowconfigure(0, weight=1)
        self.tree_frame.grid_columnconfigure(0, weight=1)

        self.student_attendance_tree = ttk.Treeview(self.tree_frame, 
                                                    columns=("ID", "Name", "Date", "Status", "Reason"), 
                                                    show="headings")
        self.student_attendance_tree.grid(row=0, column=0, sticky="nsew")

        self.tree_scrollbar_y = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.student_attendance_tree.yview)
        self.tree_scrollbar_y.grid(row=0, column=1, sticky="ns")
        self.student_attendance_tree.configure(yscrollcommand=self.tree_scrollbar_y.set)

        self.tree_scrollbar_x = ttk.Scrollbar(self.tree_frame, orient="horizontal", command=self.student_attendance_tree.xview)
        self.tree_scrollbar_x.grid(row=1, column=0, sticky="ew")
        self.student_attendance_tree.configure(xscrollcommand=self.tree_scrollbar_x.set)

        # Define column headings and widths
        self.student_attendance_tree.heading("ID", text=self.lang_manager.get_text("student_id_col"))
        self.student_attendance_tree.column("ID", width=40, stretch=tk.NO, anchor="center")

        self.student_attendance_tree.heading("Name", text=self.lang_manager.get_text("student_name_att_col"))
        self.student_attendance_tree.column("Name", width=120, stretch=tk.YES, anchor="w")

        self.student_attendance_tree.heading("Date", text=self.lang_manager.get_text("att_date_col"))
        self.student_attendance_tree.column("Date", width=90, stretch=tk.NO, anchor="center")

        self.student_attendance_tree.heading("Status", text=self.lang_manager.get_text("att_status_col"))
        self.student_attendance_tree.column("Status", width=70, stretch=tk.NO, anchor="center")

        self.student_attendance_tree.heading("Reason", text=self.lang_manager.get_text("att_reason_col"))
        self.student_attendance_tree.column("Reason", width=150, stretch=tk.YES, anchor="w")

        self.student_attendance_tree.bind("<<TreeviewSelect>>", self.on_attendance_select)
        
        self.load_attendance_data()
        self.update_texts()

    def update_texts(self):
        self.student_name_label.configure(text=self.lang_manager.get_text("student_name_label"))
        self.date_label.configure(text=self.lang_manager.get_text("date_label"))
        self.status_label.configure(text=self.lang_manager.get_text("status_label"))
        self.reason_label.configure(text=self.lang_manager.get_text("reason_label"))
        self.record_button.configure(text=self.lang_manager.get_text("record_attendance_button"))

        # Update dropdowns
        self.student_names = self._get_student_names()
        current_selection_student = self.student_name_optionmenu.get()
        self.student_name_optionmenu.configure(values=self.student_names)
        if current_selection_student in self.student_names:
            self.student_name_optionmenu.set(current_selection_student)
        elif self.student_names:
            self.student_name_optionmenu.set(self.student_names[0])
        else:
            self.student_name_optionmenu.set(self.lang_manager.get_text("no_students_found"))

        current_selection_status = self.status_optionmenu.get()
        self.status_options = [self.lang_manager.get_text("present"), self.lang_manager.get_text("absent"), self.lang_manager.get_text("late")]
        self.status_optionmenu.configure(values=self.status_options)
        if current_selection_status in self.status_options:
            self.status_optionmenu.set(current_selection_status)
        else:
            self.status_optionmenu.set(self.lang_manager.get_text("present"))

        # Update Treeview headings
        self.student_attendance_tree.heading("ID", text=self.lang_manager.get_text("student_id_col"))
        self.student_attendance_tree.heading("Name", text=self.lang_manager.get_text("student_name_att_col"))
        self.student_attendance_tree.heading("Date", text=self.lang_manager.get_text("att_date_col"))
        self.student_attendance_tree.heading("Status", text=self.lang_manager.get_text("att_status_col"))
        self.student_attendance_tree.heading("Reason", text=self.lang_manager.get_text("att_reason_col"))

        self.load_attendance_data()

    def _get_student_names(self):
        cursor = self.db_conn.cursor()
        cursor.execute("SELECT full_name FROM students")
        return [row[0] for row in cursor.fetchall()]

    def record_attendance(self):
        person_name = self.student_name_optionmenu.get()
        attendance_date = self.date_entry.get()
        status = self.status_optionmenu.get()
        reason = self.reason_entry.get()

        if person_name == self.lang_manager.get_text("no_students_found") or not person_name or not attendance_date or not status:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("select_person_and_status"))
            return
        
        # Convert status back to English key for DB
        status_key = ""
        for key, value in self.lang_manager.translations[self.lang_manager.current_language].items():
            if value == status:
                status_key = key
                break
        
        try:
            datetime.strptime(attendance_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_date_format"))
            return

        try:
            cursor = self.db_conn.cursor()
            cursor.execute("SELECT id FROM students WHERE full_name = ?", (person_name,))
            person_id = cursor.fetchone()[0]

            cursor.execute("SELECT * FROM attendance WHERE person_id = ? AND person_type = 'student' AND attendance_date = ?",
                           (person_id, attendance_date))
            if cursor.fetchone():
                messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("attendance_exists"))
                return

            cursor.execute("INSERT INTO attendance (person_id, person_type, attendance_date, status, reason) VALUES (?, ?, ?, ?, ?)",
                           (person_id, 'student', attendance_date, status_key, reason))
            self.db_conn.commit()
            messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("attendance_recorded"))
            self.clear_fields()
            self.load_attendance_data() # Refresh data

        except Exception as e:
            messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('attendance_error')}: {e}")

    def load_attendance_data(self):
        cursor = self.db_conn.cursor()
        cursor.execute("""
            SELECT a.id, s.full_name, a.attendance_date, a.status, a.reason
            FROM attendance a
            JOIN students s ON a.person_id = s.id
            WHERE a.person_type = 'student'
            ORDER BY a.attendance_date DESC
        """)
        attendance_records = cursor.fetchall()

        for item in self.student_attendance_tree.get_children():
            self.student_attendance_tree.delete(item)

        if not attendance_records:
            pass
        else:
            for record in attendance_records:
                # Translate status before inserting into treeview
                translated_status = self.lang_manager.get_text(record[3])
                self.student_attendance_tree.insert("", "end", values=(record[0], record[1], record[2], translated_status, record[4]))

    def on_attendance_select(self, event):
        selected_item = self.student_attendance_tree.focus()
        if selected_item:
            values = self.student_attendance_tree.item(selected_item, 'values')
            self.clear_fields()
            self.student_name_optionmenu.set(values[1]) # Name
            self.date_entry.insert(0, values[2]) # Date
            self.status_optionmenu.set(values[3]) # Status (already translated)
            self.reason_entry.insert(0, values[4]) # Reason

    def clear_fields(self):
        if self.student_names:
            self.student_name_optionmenu.set(self.student_names[0])
        else:
            self.student_name_optionmenu.set(self.lang_manager.get_text("no_students_found"))
        self.date_entry.delete(0, "end")
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.status_optionmenu.set(self.lang_manager.get_text("present"))
        self.reason_entry.delete(0, "end")
        self.student_attendance_tree.selection_remove(self.student_attendance_tree.focus())


class EmployeeAttendanceFrame(ctk.CTkFrame):
    def __init__(self, master, db_connection, language_manager):
        super().__init__(master)
        self.db_conn = db_connection
        self.lang_manager = language_manager
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)

        self.employee_name_label = ctk.CTkLabel(self, text="")
        self.employee_name_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.employee_names = self._get_employee_names()
        self.employee_name_optionmenu = ctk.CTkOptionMenu(self, values=self.employee_names, width=200)
        self.employee_name_optionmenu.grid(row=0, column=1, padx=10, pady=5, sticky="w")
        if self.employee_names:
            self.employee_name_optionmenu.set(self.employee_names[0])
        else:
            self.employee_name_optionmenu.set(self.lang_manager.get_text("no_employees_found"))

        self.date_label = ctk.CTkLabel(self, text="")
        self.date_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.date_entry = ctk.CTkEntry(self, width=200, placeholder_text="YYYY-MM-DD")
        self.date_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        self.status_label = ctk.CTkLabel(self, text="")
        self.status_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.status_options = [self.lang_manager.get_text("present"), self.lang_manager.get_text("absent"), self.lang_manager.get_text("late")]
        self.status_optionmenu = ctk.CTkOptionMenu(self, values=self.status_options, width=200)
        self.status_optionmenu.grid(row=2, column=1, padx=10, pady=5, sticky="w")
        self.status_optionmenu.set(self.lang_manager.get_text("present"))

        self.reason_label = ctk.CTkLabel(self, text="")
        self.reason_label.grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.reason_entry = ctk.CTkEntry(self, width=200)
        self.reason_entry.grid(row=3, column=1, padx=10, pady=5, sticky="w")

        self.record_button = ctk.CTkButton(self, text="", command=self.record_attendance)
        self.record_button.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

        # **CTkTreeview replacement with ttk.Treeview**
        self.tree_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.tree_frame.grid(row=5, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
        self.tree_frame.grid_rowconfigure(0, weight=1)
        self.tree_frame.grid_columnconfigure(0, weight=1)

        self.employee_attendance_tree = ttk.Treeview(self.tree_frame, 
                                                     columns=("ID", "Name", "Date", "Status", "Reason"), 
                                                     show="headings")
        self.employee_attendance_tree.grid(row=0, column=0, sticky="nsew")

        self.tree_scrollbar_y = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.employee_attendance_tree.yview)
        self.tree_scrollbar_y.grid(row=0, column=1, sticky="ns")
        self.employee_attendance_tree.configure(yscrollcommand=self.tree_scrollbar_y.set)

        self.tree_scrollbar_x = ttk.Scrollbar(self.tree_frame, orient="horizontal", command=self.employee_attendance_tree.xview)
        self.tree_scrollbar_x.grid(row=1, column=0, sticky="ew")
        self.employee_attendance_tree.configure(xscrollcommand=self.tree_scrollbar_x.set)

        # Define column headings and widths
        self.employee_attendance_tree.heading("ID", text=self.lang_manager.get_text("employee_id_col"))
        self.employee_attendance_tree.column("ID", width=40, stretch=tk.NO, anchor="center")

        self.employee_attendance_tree.heading("Name", text=self.lang_manager.get_text("employee_name_col"))
        self.employee_attendance_tree.column("Name", width=120, stretch=tk.YES, anchor="w")

        self.employee_attendance_tree.heading("Date", text=self.lang_manager.get_text("att_date_col"))
        self.employee_attendance_tree.column("Date", width=90, stretch=tk.NO, anchor="center")

        self.employee_attendance_tree.heading("Status", text=self.lang_manager.get_text("att_status_col"))
        self.employee_attendance_tree.column("Status", width=70, stretch=tk.NO, anchor="center")

        self.employee_attendance_tree.heading("Reason", text=self.lang_manager.get_text("att_reason_col"))
        self.employee_attendance_tree.column("Reason", width=150, stretch=tk.YES, anchor="w")

        self.employee_attendance_tree.bind("<<TreeviewSelect>>", self.on_attendance_select)
        
        self.load_attendance_data()
        self.update_texts()

    def update_texts(self):
        self.employee_name_label.configure(text=self.lang_manager.get_text("employee_name_label"))
        self.date_label.configure(text=self.lang_manager.get_text("date_label"))
        self.status_label.configure(text=self.lang_manager.get_text("status_label"))
        self.reason_label.configure(text=self.lang_manager.get_text("reason_label"))
        self.record_button.configure(text=self.lang_manager.get_text("record_attendance_button"))

        # Update dropdowns
        self.employee_names = self._get_employee_names()
        current_selection_employee = self.employee_name_optionmenu.get()
        self.employee_name_optionmenu.configure(values=self.employee_names)
        if current_selection_employee in self.employee_names:
            self.employee_name_optionmenu.set(current_selection_employee)
        elif self.employee_names:
            self.employee_name_optionmenu.set(self.employee_names[0])
        else:
            self.employee_name_optionmenu.set(self.lang_manager.get_text("no_employees_found"))

        current_selection_status = self.status_optionmenu.get()
        self.status_options = [self.lang_manager.get_text("present"), self.lang_manager.get_text("absent"), self.lang_manager.get_text("late")]
        self.status_optionmenu.configure(values=self.status_options)
        if current_selection_status in self.status_options:
            self.status_optionmenu.set(current_selection_status)
        else:
            self.status_optionmenu.set(self.lang_manager.get_text("present"))

        # Update Treeview headings
        self.employee_attendance_tree.heading("ID", text=self.lang_manager.get_text("employee_id_col"))
        self.employee_attendance_tree.heading("Name", text=self.lang_manager.get_text("employee_name_col"))
        self.employee_attendance_tree.heading("Date", text=self.lang_manager.get_text("att_date_col"))
        self.employee_attendance_tree.heading("Status", text=self.lang_manager.get_text("att_status_col"))
        self.employee_attendance_tree.heading("Reason", text=self.lang_manager.get_text("att_reason_col"))

        self.load_attendance_data()

    def _get_employee_names(self):
        cursor = self.db_conn.cursor()
        cursor.execute("SELECT full_name FROM employees")
        return [row[0] for row in cursor.fetchall()]

    def record_attendance(self):
        person_name = self.employee_name_optionmenu.get()
        attendance_date = self.date_entry.get()
        status = self.status_optionmenu.get()
        reason = self.reason_entry.get()

        if person_name == self.lang_manager.get_text("no_employees_found") or not person_name or not attendance_date or not status:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("select_person_and_status"))
            return
        
        # Convert status back to English key for DB
        status_key = ""
        for key, value in self.lang_manager.translations[self.lang_manager.current_language].items():
            if value == status:
                status_key = key
                break
        
        try:
            datetime.strptime(attendance_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_date_format"))
            return

        try:
            cursor = self.db_conn.cursor()
            cursor.execute("SELECT id FROM employees WHERE full_name = ?", (person_name,))
            person_id = cursor.fetchone()[0]

            cursor.execute("SELECT * FROM attendance WHERE person_id = ? AND person_type = 'employee' AND attendance_date = ?",
                           (person_id, attendance_date))
            if cursor.fetchone():
                messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("attendance_exists"))
                return

            cursor.execute("INSERT INTO attendance (person_id, person_type, attendance_date, status, reason) VALUES (?, ?, ?, ?, ?)",
                           (person_id, 'employee', attendance_date, status_key, reason))
            self.db_conn.commit()
            messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("attendance_recorded"))
            self.clear_fields()
            self.load_attendance_data() # Refresh data

        except Exception as e:
            messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('attendance_error')}: {e}")

    def load_attendance_data(self):
        cursor = self.db_conn.cursor()
        cursor.execute("""
            SELECT a.id, e.full_name, a.attendance_date, a.status, a.reason
            FROM attendance a
            JOIN employees e ON a.person_id = e.id
            WHERE a.person_type = 'employee'
            ORDER BY a.attendance_date DESC
        """)
        attendance_records = cursor.fetchall()

        for item in self.employee_attendance_tree.get_children():
            self.employee_attendance_tree.delete(item)

        if not attendance_records:
            pass
        else:
            for record in attendance_records:
                # Translate status before inserting into treeview
                translated_status = self.lang_manager.get_text(record[3])
                self.employee_attendance_tree.insert("", "end", values=(record[0], record[1], record[2], translated_status, record[4]))

    def on_attendance_select(self, event):
        selected_item = self.employee_attendance_tree.focus()
        if selected_item:
            values = self.employee_attendance_tree.item(selected_item, 'values')
            self.clear_fields()
            self.employee_name_optionmenu.set(values[1]) # Name
            self.date_entry.insert(0, values[2]) # Date
            self.status_optionmenu.set(values[3]) # Status (already translated)
            self.reason_entry.insert(0, values[4]) # Reason

    def clear_fields(self):
        if self.employee_names:
            self.employee_name_optionmenu.set(self.employee_names[0])
        else:
            self.employee_name_optionmenu.set(self.lang_manager.get_text("no_employees_found"))
        self.date_entry.delete(0, "end")
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.status_optionmenu.set(self.lang_manager.get_text("present"))
        self.reason_entry.delete(0, "end")
        self.employee_attendance_tree.selection_remove(self.employee_attendance_tree.focus())

# =====================================================================
# EmployeesSection (Admin Only)
# =====================================================================
class EmployeesSection(ctk.CTkFrame):
    def __init__(self, master, db_connection, language_manager):
        super().__init__(master)
        self.db_conn = db_connection
        self.lang_manager = language_manager
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)

        # Input fields
        self.name_label = ctk.CTkLabel(self, text="")
        self.name_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")
        self.name_entry = ctk.CTkEntry(self, width=200)
        self.name_entry.grid(row=0, column=1, padx=10, pady=5, sticky="w")

        self.position_label = ctk.CTkLabel(self, text="")
        self.position_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.position_entry = ctk.CTkEntry(self, width=200)
        self.position_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        self.phone_label = ctk.CTkLabel(self, text="")
        self.phone_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.phone_entry = ctk.CTkEntry(self, width=200)
        self.phone_entry.grid(row=2, column=1, padx=10, pady=5, sticky="w")

        self.salary_label = ctk.CTkLabel(self, text="")
        self.salary_label.grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.salary_entry = ctk.CTkEntry(self, width=200)
        self.salary_entry.grid(row=3, column=1, padx=10, pady=5, sticky="w")

        self.hire_date_label = ctk.CTkLabel(self, text="")
        self.hire_date_label.grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.hire_date_entry = ctk.CTkEntry(self, width=200, placeholder_text="YYYY-MM-DD")
        self.hire_date_entry.grid(row=4, column=1, padx=10, pady=5, sticky="w")
        self.hire_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        self.notes_label = ctk.CTkLabel(self, text="")
        self.notes_label.grid(row=5, column=0, padx=10, pady=5, sticky="e")
        self.notes_entry = ctk.CTkEntry(self, width=200)
        self.notes_entry.grid(row=5, column=1, padx=10, pady=5, sticky="w")

        # Buttons
        self.add_button = ctk.CTkButton(self, text="", command=self.add_employee)
        self.add_button.grid(row=0, column=2, padx=10, pady=5, sticky="ew")

        self.update_button = ctk.CTkButton(self, text="", command=self.update_employee)
        self.update_button.grid(row=1, column=2, padx=10, pady=5, sticky="ew")

        self.delete_button = ctk.CTkButton(self, text="", command=self.delete_employee)
        self.delete_button.grid(row=2, column=2, padx=10, pady=5, sticky="ew")

        self.clear_button = ctk.CTkButton(self, text="", command=self.clear_fields)
        self.clear_button.grid(row=3, column=2, padx=10, pady=5, sticky="ew")

        # **CTkTreeview replacement with ttk.Treeview**
        self.tree_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.tree_frame.grid(row=6, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
        self.tree_frame.grid_rowconfigure(0, weight=1)
        self.tree_frame.grid_columnconfigure(0, weight=1)

        self.employees_tree = ttk.Treeview(self.tree_frame, 
                                           columns=("ID", "Name", "Job Title", "Phone", "Salary", "Start Date", "Notes"), 
                                           show="headings")
        self.employees_tree.grid(row=0, column=0, sticky="nsew")

        self.tree_scrollbar_y = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.employees_tree.yview)
        self.tree_scrollbar_y.grid(row=0, column=1, sticky="ns")
        self.employees_tree.configure(yscrollcommand=self.tree_scrollbar_y.set)

        self.tree_scrollbar_x = ttk.Scrollbar(self.tree_frame, orient="horizontal", command=self.employees_tree.xview)
        self.tree_scrollbar_x.grid(row=1, column=0, sticky="ew")
        self.employees_tree.configure(xscrollcommand=self.tree_scrollbar_x.set)

        # Define column headings and widths
        self.employees_tree.heading("ID", text=self.lang_manager.get_text("employee_id_col"))
        self.employees_tree.column("ID", width=40, stretch=tk.NO, anchor="center")

        self.employees_tree.heading("Name", text=self.lang_manager.get_text("employee_name_col"))
        self.employees_tree.column("Name", width=120, stretch=tk.YES, anchor="w")

        self.employees_tree.heading("Job Title", text=self.lang_manager.get_text("employee_position_col"))
        self.employees_tree.column("Job Title", width=100, stretch=tk.YES, anchor="w")

        self.employees_tree.heading("Phone", text=self.lang_manager.get_text("employee_phone_col"))
        self.employees_tree.column("Phone", width=100, stretch=tk.NO, anchor="w")

        self.employees_tree.heading("Salary", text=self.lang_manager.get_text("employee_salary_col"))
        self.employees_tree.column("Salary", width=80, stretch=tk.NO, anchor="center")

        self.employees_tree.heading("Start Date", text=self.lang_manager.get_text("employee_hire_date_col"))
        self.employees_tree.column("Start Date", width=90, stretch=tk.NO, anchor="center")

        self.employees_tree.heading("Notes", text=self.lang_manager.get_text("employee_notes_col"))
        self.employees_tree.column("Notes", width=150, stretch=tk.YES, anchor="w")

        self.employees_tree.bind("<<TreeviewSelect>>", self.on_employee_select)
        
        self.load_employees_data()
        self.update_texts()

    def update_texts(self):
        self.name_label.configure(text=self.lang_manager.get_text("employee_name_label"))
        self.position_label.configure(text=self.lang_manager.get_text("employee_position_label"))
        self.phone_label.configure(text=self.lang_manager.get_text("employee_phone_label"))
        self.salary_label.configure(text=self.lang_manager.get_text("employee_salary_label"))
        self.hire_date_label.configure(text=self.lang_manager.get_text("employee_hire_date_label"))
        self.notes_label.configure(text=self.lang_manager.get_text("employee_notes_label"))
        self.add_button.configure(text=self.lang_manager.get_text("add_employee_button"))
        self.update_button.configure(text=self.lang_manager.get_text("update_employee_button"))
        self.delete_button.configure(text=self.lang_manager.get_text("delete_employee_button"))
        self.clear_button.configure(text=self.lang_manager.get_text("clear_student_fields_button")) # Reusing clear fields text

        # Update Treeview headings
        self.employees_tree.heading("ID", text=self.lang_manager.get_text("employee_id_col"))
        self.employees_tree.heading("Name", text=self.lang_manager.get_text("employee_name_col"))
        self.employees_tree.heading("Job Title", text=self.lang_manager.get_text("employee_position_col"))
        self.employees_tree.heading("Phone", text=self.lang_manager.get_text("employee_phone_col"))
        self.employees_tree.heading("Salary", text=self.lang_manager.get_text("employee_salary_col"))
        self.employees_tree.heading("Start Date", text=self.lang_manager.get_text("employee_hire_date_col"))
        self.employees_tree.heading("Notes", text=self.lang_manager.get_text("employee_notes_col"))

        self.load_employees_data()

    def load_employees_data(self):
        cursor = self.db_conn.cursor()
        cursor.execute("SELECT id, full_name, position, phone, salary, hire_date, notes FROM employees")
        employees = cursor.fetchall()

        for item in self.employees_tree.get_children():
            self.employees_tree.delete(item)

        if not employees:
            pass
        else:
            for employee in employees:
                self.employees_tree.insert("", "end", values=employee)

    def on_employee_select(self, event):
        selected_item = self.employees_tree.focus()
        if selected_item:
            values = self.employees_tree.item(selected_item, 'values')
            self.clear_fields()
            self.name_entry.insert(0, values[1]) # Full Name
            self.position_entry.insert(0, values[2]) # Position
            self.phone_entry.insert(0, values[3]) # Phone
            self.salary_entry.insert(0, values[4]) # Salary
            self.hire_date_entry.insert(0, values[5]) # Hire Date
            self.notes_entry.insert(0, values[6]) # Notes

    def add_employee(self):
        name = self.name_entry.get()
        position = self.position_entry.get()
        phone = self.phone_entry.get()
        salary = self.salary_entry.get()
        hire_date = self.hire_date_entry.get()
        notes = self.notes_entry.get()

        if not name or not position or not phone or not salary or not hire_date:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("fill_all_fields"))
            return

        try:
            salary = float(salary)
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_salary"))
            return
        
        try:
            datetime.strptime(hire_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_date_format"))
            return

        try:
            cursor = self.db_conn.cursor()
            cursor.execute("INSERT INTO employees (full_name, position, phone, salary, hire_date, notes) VALUES (?, ?, ?, ?, ?, ?)",
                           (name, position, phone, salary, hire_date, notes))
            self.db_conn.commit()
            messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("employee_added"))
            self.clear_fields()
            self.load_employees_data() # Refresh data

        except sqlite3.IntegrityError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("employee_exists"))
        except Exception as e:
            messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('add_employee_error')}: {e}")

    def update_employee(self):
        selected_item = self.employees_tree.focus()
        if not selected_item:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("select_employee_to_update_delete"))
            return

        employee_id = self.employees_tree.item(selected_item, 'values')[0]
        name = self.name_entry.get()
        position = self.position_entry.get()
        phone = self.phone_entry.get()
        salary = self.salary_entry.get()
        hire_date = self.hire_date_entry.get()
        notes = self.notes_entry.get()

        if not name or not position or not phone or not salary or not hire_date:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("fill_all_fields"))
            return
        try:
            salary = float(salary)
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_salary"))
            return
        try:
            datetime.strptime(hire_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("invalid_date_format"))
            return

        try:
            cursor = self.db_conn.cursor()
            cursor.execute("UPDATE employees SET full_name = ?, position = ?, phone = ?, salary = ?, hire_date = ?, notes = ? WHERE id = ?",
                           (name, position, phone, salary, hire_date, notes, employee_id))
            self.db_conn.commit()
            messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("employee_updated"))
            self.clear_fields()
            self.load_employees_data() # Refresh data

        except sqlite3.IntegrityError:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("employee_exists"))
        except Exception as e:
            messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('update_employee_error')}: {e}")

    def delete_employee(self):
        selected_item = self.employees_tree.focus()
        if not selected_item:
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("select_employee_to_update_delete"))
            return

        employee_id = self.employees_tree.item(selected_item, 'values')[0]
        confirm = messagebox.askyesno(self.lang_manager.get_text("confirm_delete"), self.lang_manager.get_text("confirm_delete_employee"))

        if confirm:
            try:
                cursor = self.db_conn.cursor()
                cursor.execute("DELETE FROM employees WHERE id = ?", (employee_id,))
                self.db_conn.commit()
                messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("employee_deleted"))
                self.clear_fields()
                self.load_employees_data() # Refresh data
            except Exception as e:
                messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('delete_employee_error')}: {e}")

    def clear_fields(self):
        self.name_entry.delete(0, "end")
        self.position_entry.delete(0, "end")
        self.phone_entry.delete(0, "end")
        self.salary_entry.delete(0, "end")
        self.hire_date_entry.delete(0, "end")
        self.hire_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.notes_entry.delete(0, "end")
        self.employees_tree.selection_remove(self.employees_tree.focus())

# =====================================================================
# ReportsSection (Admin Only)
# =====================================================================
class ReportsSection(ctk.CTkFrame):
    def __init__(self, master, db_connection, language_manager, user_role):
        super().__init__(master)
        self.db_conn = db_connection
        self.lang_manager = language_manager
        self.user_role = user_role
        self.update_texts()

        self.grid_columnconfigure(0, weight=1)

        self.report_type_label = ctk.CTkLabel(self, text="")
        self.report_type_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        self.report_type_options = ["Monthly Payments Summary", "Employee Absences", "Student Data"]
        self.report_type_menu = ctk.CTkOptionMenu(self, values=[self.lang_manager.get_text(opt) for opt in self.report_type_options],
                                                  command=self.on_report_type_selected)
        self.report_type_menu.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        self.report_type_menu.set(self.lang_manager.get_text("select_report_type")) # Default initial value

        self.generate_button = ctk.CTkButton(self, text="", command=self.generate_report)
        self.generate_button.grid(row=0, column=2, padx=10, pady=10)

        # مكان عرض التقرير
        self.report_text = ctk.CTkTextbox(self, width=800, height=400, state="disabled")
        self.report_text.grid(row=1, column=0, columnspan=3, padx=10, pady=10, sticky="nsew")

        # إضافة زر الطباعة
        self.print_button = ctk.CTkButton(self, text="", command=self.print_current_report, state="disabled") # هيكون غير مفعل مبدئياً
        self.print_button.grid(row=2, column=0, columnspan=3, padx=10, pady=10)


        self.update_texts() # إعادة استدعاء لتحديث زر الطباعة أيضاً

    def update_texts(self):
        self.report_type_label.configure(text=self.lang_manager.get_text("report_type_label"))
        
        # Preserve selected option during text update
        current_selection = self.report_type_menu.get()
        self.report_type_menu.configure(values=[self.lang_manager.get_text(opt) for opt in self.report_type_options])
        # Find original key for current selection to re-set it
        original_key_current_selection = next((key for key, value in self.lang_manager.translations[self.lang_manager.current_language].items() if value == current_selection), None)
        if original_key_current_selection and self.lang_manager.get_text(original_key_current_selection) in self.report_type_menu._values:
            self.report_type_menu.set(self.lang_manager.get_text(original_key_current_selection))
        else:
             self.report_type_menu.set(self.lang_manager.get_text("select_report_type"))

        self.generate_button.configure(text=self.lang_manager.get_text("generate_report_button"))
        self.print_button.configure(text=self.lang_manager.get_text("print_report_button")) # تحديث نص زر الطباعة

    def on_report_type_selected(self, choice):
        # ده بيعمل reset للتقرير عشان ميظهرش القديم
        self.report_text.configure(state="normal")
        self.report_text.delete("1.0", "end")
        self.report_text.configure(state="disabled")
        self.print_button.configure(state="disabled") # تعطيل زر الطباعة لحين توليد تقرير جديد
        self.current_report_data = [] # Clear data for previous report

    def generate_report(self):
        selected_report_display = self.report_type_menu.get()
        # هنا هنجيب المفتاح الأصلي بالإنجليزية عشان نقارن بيه
        original_key = next((key for key, value in self.lang_manager.translations[self.lang_manager.current_language].items() if value == selected_report_display), None)

        if original_key == "Monthly Payments Summary":
            self._generate_monthly_payments_summary()
        elif original_key == "Employee Absences":
            self._generate_employee_absences_report()
        elif original_key == "Student Data":
            self._generate_student_data_report()
        else:
            self.report_text.configure(state="normal")
            self.report_text.delete("1.0", "end")
            self.report_text.insert("1.0", self.lang_manager.get_text("select_report_type"))
            self.report_text.configure(state="disabled")
            self.print_button.configure(state="disabled") # تعطيل زر الطباعة

        # تفعيل زر الطباعة بعد توليد أي تقرير بنجاح (فقط إذا كان هناك بيانات)
        if hasattr(self, 'current_report_data') and self.current_report_data and len(self.current_report_data) > 1: # Check if header + at least one row
             self.print_button.configure(state="normal")
        else:
            self.print_button.configure(state="disabled")


    def _generate_monthly_payments_summary(self):
        cursor = self.db_conn.cursor()
        cursor.execute("""
            SELECT
                s.full_name,
                s.monthly_subscription,
                SUM(p.amount) AS total_paid
            FROM students s
            LEFT JOIN payments p ON s.id = p.student_id
            GROUP BY s.id, s.full_name, s.monthly_subscription
        """)
        results = cursor.fetchall()

        report_content = self.lang_manager.get_text("monthly_payments_summary_title") + "\n\n"
        report_content += "{:<30} {:<15} {:<15} {:<15}\n".format(
            self.lang_manager.get_text("student_name"),
            self.lang_manager.get_text("monthly_subscription"),
            self.lang_manager.get_text("total_paid"),
            self.lang_manager.get_text("remaining_amount")
        )
        report_content += "-" * 75 + "\n"

        # حفظ البيانات في متغير عشان نستخدمها للطباعة
        self.current_report_data = []
        self.current_report_data.append([
            self.lang_manager.get_text("student_name"),
            self.lang_manager.get_text("monthly_subscription"),
            self.lang_manager.get_text("total_paid"),
            self.lang_manager.get_text("remaining_amount")
        ]) # رأس الجدول للطباعة

        if not results:
            report_content += self.lang_manager.get_text("no_student_data") + "\n"
        else:
            for row in results:
                student_name, monthly_subscription, total_paid = row
                total_paid = total_paid if total_paid is not None else 0
                remaining_amount = monthly_subscription - total_paid
                
                # التأكد من عدم عرض قيم سالبة إذا تم دفع أكثر من الاشتراك الشهري
                if remaining_amount < 0:
                    remaining_amount = 0

                line = "{:<30} {:<15.2f} {:<15.2f} {:<15.2f}\n".format(student_name, monthly_subscription, total_paid, remaining_amount)
                report_content += line
                self.current_report_data.append([student_name, f"{monthly_subscription:.2f}", f"{total_paid:.2f}", f"{remaining_amount:.2f}"])

        self.report_text.configure(state="normal")
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", report_content)
        self.report_text.configure(state="disabled")
        self.current_report_type = "Monthly Payments Summary" # تحديد نوع التقرير الحالي للطباعة


    def _generate_employee_absences_report(self):
        cursor = self.db_conn.cursor()
        # هنا هنجيب الموظفين اللي غابوا أو تأخروا فقط
        cursor.execute("""
            SELECT
                e.full_name,
                a.attendance_date,
                a.status,
                a.reason
            FROM employees e
            JOIN attendance a ON e.id = a.person_id AND a.person_type = 'employee'
            WHERE a.status IN ('absent', 'late')
            ORDER BY a.attendance_date DESC
        """)
        results = cursor.fetchall()

        report_content = self.lang_manager.get_text("employee_absences_title") + "\n\n"
        report_content += "{:<25} {:<15} {:<10} {:<30}\n".format(
            self.lang_manager.get_text("employee_name"),
            self.lang_manager.get_text("date"),
            self.lang_manager.get_text("status"),
            self.lang_manager.get_text("reason")
        )
        report_content += "-" * 80 + "\n"

        self.current_report_data = []
        self.current_report_data.append([
            self.lang_manager.get_text("employee_name"),
            self.lang_manager.get_text("date"),
            self.lang_manager.get_text("status"),
            self.lang_manager.get_text("reason")
        ])

        if not results:
            report_content += self.lang_manager.get_text("no_employee_absences") + "\n"
        else:
            for row in results:
                emp_name, att_date, status, reason = row
                translated_status = self.lang_manager.get_text(status) # ترجمة الحالة
                line = "{:<25} {:<15} {:<10} {:<30}\n".format(emp_name, att_date, translated_status, reason if reason else "")
                report_content += line
                self.current_report_data.append([emp_name, att_date, translated_status, reason if reason else ""])

        self.report_text.configure(state="normal")
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", report_content)
        self.report_text.configure(state="disabled")
        self.current_report_type = "Employee Absences"


    def _generate_student_data_report(self):
        cursor = self.db_conn.cursor()
        cursor.execute("SELECT full_name, address, parent_contact, monthly_subscription FROM students")
        results = cursor.fetchall()

        report_content = self.lang_manager.get_text("student_data_report_title") + "\n\n"
        report_content += "{:<25} {:<30} {:<20} {:<15}\n".format(
            self.lang_manager.get_text("student_name"),
            self.lang_manager.get_text("address"),
            self.lang_manager.get_text("parent_contact"),
            self.lang_manager.get_text("monthly_subscription")
        )
        report_content += "-" * 90 + "\n"

        self.current_report_data = []
        self.current_report_data.append([
            self.lang_manager.get_text("student_name"),
            self.lang_manager.get_text("address"),
            self.lang_manager.get_text("parent_contact"),
            self.lang_manager.get_text("monthly_subscription")
        ])

        if not results:
            report_content += self.lang_manager.get_text("no_student_data") + "\n"
        else:
            for row in results:
                name, address, contact, sub = row
                line = "{:<25} {:<30} {:<20} {:<15.2f}\n".format(name, address, contact, sub)
                report_content += line
                self.current_report_data.append([name, address, contact, f"{sub:.2f}"])

        self.report_text.configure(state="normal")
        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", report_content)
        self.report_text.configure(state="disabled")
        self.current_report_type = "Student Data"


    # **الدالة الجديدة للطباعة**
    def print_current_report(self):
        if not hasattr(self, 'current_report_data') or not self.current_report_data or len(self.current_report_data) <= 1: # No data beyond header
            messagebox.showwarning(self.lang_manager.get_text("warning"), self.lang_manager.get_text("no_report_to_print"))
            return

        # Get the translated title
        report_title_key = f"{self.current_report_type.replace(' ', '_').lower()}_title"
        report_title = self.lang_manager.get_text(report_title_key) 

        try:
            # مسار حفظ ملف الـ PDF
            reports_dir = get_resource_path("Reports") # Use get_resource_path for persistent Reports folder
            if not os.path.exists(reports_dir):
                os.makedirs(reports_dir)
            
            pdf_filename = f"{report_title.replace(' ', '_').replace(':', '')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            file_path = os.path.join(reports_dir, pdf_filename)

            c = canvas.Canvas(file_path, pagesize=letter)
            width, height = letter # أبعاد الصفحة

            # عنوان التقرير
            c.setFont('Helvetica-Bold', 16)
            c.drawCentredString(width / 2.0, height - 50, report_title)

            # البيانات في شكل جدول
            # حساب عرض الأعمدة
            col_widths = []
            if self.current_report_type == "Monthly Payments Summary":
                # Assuming 4 columns: Name, Subscription, Paid, Remaining
                col_widths = [1.8*inch, 1*inch, 1*inch, 1*inch] 
            elif self.current_report_type == "Employee Absences":
                # Assuming 4 columns: Name, Date, Status, Reason
                col_widths = [1.8*inch, 0.9*inch, 0.7*inch, 2*inch]
            elif self.current_report_type == "Student Data":
                # Assuming 4 columns: Name, Address, Contact, Monthly Subscription
                col_widths = [1.5*inch, 1.8*inch, 1.2*inch, 1*inch]

            table = Table(self.current_report_data, colWidths=col_widths)

            # ستايل الجدول
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#348CD2")), # لون خلفية الرأس (أزرق غامق)
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige), # لون الصفوف الفردية
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
            ]))

            # رسم الجدول
            table_width, table_height = table.wrapOn(c, width - 2*inch, height) # حساب المساحة المتاحة، 2 inch for margins
            
            # تحديد نقطة بداية الرسم ليتمركز الجدول أفقياً وعمودياً (أسفل العنوان)
            x_start = (width - table_width) / 2
            y_start = height - 100 - table_height # يبدأ من 100px من الأعلى بعد العنوان

            table.drawOn(c, x_start, y_start)


            c.save() # حفظ ملف الـ PDF

            messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("report_printed_successfully").format(file_path))

            # فتح ملف الـ PDF تلقائياً
            if os.name == 'nt': # لو نظام التشغيل ويندوز
                os.startfile(file_path)
            elif os.uname().sysname == 'Darwin': # لو نظام التشغيل MacOS
                os.system(f'open {file_path}')
            else: # لو نظام لينكس
                os.system(f'xdg-open {file_path}')

        except Exception as e:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("error_printing_report").format(str(e)))

# =====================================================================
# ChangePasswordSection
# =====================================================================
class ChangePasswordSection(ctk.CTkFrame):
    def __init__(self, master, db_connection, language_manager, username):
        super().__init__(master)
        self.db_conn = db_connection
        self.lang_manager = language_manager
        self.username = username
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.current_password_label = ctk.CTkLabel(self, text="")
        self.current_password_label.grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.current_password_entry = ctk.CTkEntry(self, width=200, show="*")
        self.current_password_entry.grid(row=0, column=1, padx=10, pady=10, sticky="w")

        self.new_password_label = ctk.CTkLabel(self, text="")
        self.new_password_label.grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.new_password_entry = ctk.CTkEntry(self, width=200, show="*")
        self.new_password_entry.grid(row=1, column=1, padx=10, pady=10, sticky="w")

        self.confirm_password_label = ctk.CTkLabel(self, text="")
        self.confirm_password_label.grid(row=2, column=0, padx=10, pady=10, sticky="e")
        self.confirm_password_entry = ctk.CTkEntry(self, width=200, show="*")
        self.confirm_password_entry.grid(row=2, column=1, padx=10, pady=10, sticky="w")

        self.change_password_button = ctk.CTkButton(self, text="", command=self.change_password)
        self.change_password_button.grid(row=3, column=0, columnspan=2, padx=10, pady=20)
        
        self.update_texts()

    def update_texts(self):
        self.current_password_label.configure(text=self.lang_manager.get_text("current_password_label"))
        self.new_password_label.configure(text=self.lang_manager.get_text("new_password_label"))
        self.confirm_password_label.configure(text=self.lang_manager.get_text("confirm_password_label"))
        self.change_password_button.configure(text=self.lang_manager.get_text("change_password_button"))

    def change_password(self):
        current_password = self.current_password_entry.get()
        new_password = self.new_password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        hashed_current_password = hashlib.sha256(current_password.encode()).hexdigest()

        cursor = self.db_conn.cursor()
        cursor.execute("SELECT password FROM users WHERE username = ?", (self.username,))
        result = cursor.fetchone()

        if result and hashed_current_password == result[0]:
            if new_password == confirm_password:
                hashed_new_password = hashlib.sha256(new_password.encode()).hexdigest()
                try:
                    cursor.execute("UPDATE users SET password = ? WHERE username = ?", (hashed_new_password, self.username))
                    self.db_conn.commit()
                    messagebox.showinfo(self.lang_manager.get_text("success"), self.lang_manager.get_text("password_changed_success"))
                    self.clear_fields()
                except Exception as e:
                    messagebox.showerror(self.lang_manager.get_text("error"), f"{self.lang_manager.get_text('password_change_error')}: {e}")
            else:
                messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("passwords_do_not_match"))
        else:
            messagebox.showerror(self.lang_manager.get_text("error"), self.lang_manager.get_text("incorrect_current_password"))

    def clear_fields(self):
        self.current_password_entry.delete(0, "end")
        self.new_password_entry.delete(0, "end")
        self.confirm_password_entry.delete(0, "end")

# =====================================================================
# Main Application Run
# =====================================================================
if __name__ == "__main__":
    # --- Testing Password Hashing ---
    # This block is for testing purposes, you can remove it in final version
    print("\n--- Testing Password Hashing ---")
    admin_pass = "admin123"
    hashed_admin_pass = hashlib.sha256(admin_pass.encode()).hexdigest()
    print(f"Original 'adminpass': {admin_pass}")
    print(f"Hashed 'adminpass': {hashed_admin_pass}")
    # Expected hash for "admin123" (you can verify this online)
    expected_admin_hash = "a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3"
    if hashed_admin_pass == expected_admin_hash:
        print("Admin hash matches expected. (SUCCESS)")
    else:
        print("Admin hash DOES NOT match expected. (FAILURE)")

    user_pass = "userpass"
    hashed_user_pass = hashlib.sha256(user_pass.encode()).hexdigest()
    print(f"\nOriginal 'userpass': {user_pass}")
    print(f"Hashed 'userpass': {hashed_user_pass}")
    expected_user_hash = "05d49692b755f99c4504b510418efeeeebfd466892540f27acf9a31a326d6504"
    if hashed_user_pass == expected_user_hash:
        print("User hash matches expected. (SUCCESS)")
    else:
        print("User hash DOES NOT match expected. (FAILURE)")
    print("--------------------------------\n")
    # --- End Testing Password Hashing ---

    app = KindergartenApp()
    app.mainloop()