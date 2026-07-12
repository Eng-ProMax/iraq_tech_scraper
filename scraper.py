import os
import sqlite3

# 1. تحديد مسار ملف قاعدة البيانات على سطح المكتب (Desktop)
# ملاحظة: استبدل اسم الحساب 'Your_PC_Name' باسم مستخدم حاسبتك الحقيقي
desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
db_path = os.path.join(desktop_path, "iraq_tech_market.db")

try:
    # 2. الاتصال بقاعدة البيانات
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    print("تم الاتصال بقاعدة البيانات بنجاح! ✅")

    # 3. تجهيز بيانات المنتج الجديد المراد إضافته (مثلاً حاسبة قوية)
    product_name = "MacBook Pro M4"
    brand = "Apple"
    storage_size = "512GB"
    price = 1999.00
    supplier_id = 1  # مربوط بمجموعة النهرين

    # 4. كتابة أمر الإدخال الـ SQL داخل البايثون
    insert_query = """
    INSERT INTO Products (product_name, brand, storage_size, current_price_usd, supplier_id)
    VALUES (?, ?, ?, ?, ?);
    """

    # 5. تنفيذ الأمر وتمرير البيانات
    cursor.execute(insert_query, (product_name, brand, storage_size, price, supplier_id))

    # 6. الخطوة السحرية: حفظ التغييرات نهائياً (Commit)
    conn.commit()
    print(f"تمت إضافة المنتج '{product_name}' بنجاح أوتوماتيكياً عبر بايثون! 🚀")

except sqlite3.Error as error:
    print("حصل خطأ أثناء الاتصال أو الإدخال:", error)

finally:
    # 7. غلق الاتصال دائماً لحماية الملف
    if conn:
        conn.close()
        print("تم غلق الاتصال بقاعدة البيانات بأمان.")
