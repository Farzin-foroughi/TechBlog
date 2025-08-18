# 🚀 TechBlog

یک وبلاگ ساده و کاربردی ساخته‌شده با **Django** برای گیک ها .  
این پروژه شامل امکانات پایه‌ای یک سیستم مدیریت محتوا (CMS) است و به‌عنوان یک نمونه‌ی واقعی از توانایی‌های توسعه وب طراحی شده است.  

![Python](https://img.shields.io/badge/python-3.10-blue.svg)
![Django](https://img.shields.io/badge/django-4.2-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-blueviolet.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## ✨ ویژگی‌ها

- ثبت‌نام و ورود کاربران
- ایجاد، مشاهده، ویرایش و حذف مقالات
- دسته‌بندی مقالات
- امکان ثبت نظر برای هر مقاله
- قابلیت لایک کردن مقالات
- پنل ادمین قدرتمند
- طراحی واکنش‌گرا (Responsive)

---

## 🛠️ تکنولوژی‌های استفاده شده

- **Backend:** Python, Django  
- **Frontend:** HTML, CSS, Bootstrap, JavaScript  
- **Database:** SQLite3  
- **Tools:** django-cleanup, django-social-share  

---

## 📸 پیش‌نمایش پروژه

![پیش‌نمایش صفحه اصلی](screenshots/homepage.jpg)  

---

## 🚀 راهنمای نصب و اجرا

برای اجرای پروژه در محیط محلی، مراحل زیر را دنبال کنید:

### ۱. کلون کردن پروژه
```bash
git clone https://github.com/YourUsername/TechBlog.git
cd TechBlog

```

**۲. ساخت و فعال‌سازی محیط مجازی (Virtual Environment):**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

**۳. نصب پکیج‌های مورد نیاز:**
```bash
pip install -r requirements.txt
```

**۴. ساخت فایل `.env`:**
یک فایل به نام `.env` در ریشه پروژه بسازید و مقادیر زیر را در آن قرار دهید:
```
SECRET_KEY=your_secret_key_here
DEBUG=True
```

**۵. اجرای Migration ها:**
```bash
python manage.py migrate
```

**۶. ساخت Superuser (کاربر ادمین):**
```bash
python manage.py createsuperuser
```
سپس نام کاربری، ایمیل و رمز عبور خود را وارد کنید.

**۷. اجرای سرور توسعه:**
```bash
python manage.py runserver
```
پروژه شما اکنون روی آدرس `http://127.0.0.1:8000` در حال اجراست.

## ✒️ نویسنده

* **Farzin Foroughi**
* **ایمیل:** farzin.foroughi.m@gmail.com
* **لینکدین:** [linkedin.com/in/farzin-foroughi/](https://linkedin.com/in/farzin-foroughi/)
* **گیت‌هاب:** [github.com/Farzin-foroughi](https://github.com/Farzin-foroughi)

## 🤝 مشارکت

پیشنهاد یا باگ؟ یک Issue باز کنید یا Pull Request ارسال کنید 🌱

## 🎨 قالب

بخش فرانت‌اند پروژه با استفاده از قالب [Stand Blog Template](https://templatemo.com/tm-551-stand-blog) طراحی شده است.  
این قالب تحت لایسنس Creative Commons 4.0 منتشر شده است و استفاده از آن رایگان می‌باشد (با ذکر منبع).

## 📄 لایسنس

این پروژه تحت لایسنس MIT منتشر شده است.