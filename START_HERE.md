# 🚀 FactChecker - شروع سریع

## ✅ وضعیت: آماده استفاده!

سیستم شما با موفقیت نصب و تست شده است.

---

## 🎯 سه راه برای استفاده

### 1️⃣ استفاده از رابط وب (توصیه می‌شود)

```bash
# اگر سرور در حال اجرا نیست:
python app.py

# سپس مرورگر خود را باز کنید:
http://localhost:5000
```

### 2️⃣ استفاده از Python

```python
from langgraph_workflow import check_fact

result = check_fact("Do tomatoes contain antioxidants?")
print(result['judge_result'])
```

### 3️⃣ استفاده از API

```bash
curl -X POST http://localhost:5000/api/check-fact \
  -H "Content-Type: application/json" \
  -d '{"query": "Water boils at 100C"}'
```

---

## 📊 تست سیستم

برای اطمینان از کارکرد سیستم:

```bash
python simple_test.py
```

خروجی باید نشان دهد:
- ✅ API Connection: SUCCESS
- ✅ Test completed successfully
- ✅ Response time: ~20-30 seconds

---

## 🎓 نمونه سوالات

کپی کنید و در وب‌سایت امتحان کنید:

```
Do tomatoes contain antioxidants?
Can vitamin C prevent the common cold?
Is the Earth's core made of iron?
Does coffee consumption increase heart disease risk?
Water boils at 100 degrees Celsius at sea level
```

---

## 📁 فایل‌های مهم

| فایل | کاربرد |
|------|---------|
| `app.py` | اجرای سرور |
| `simple_test.py` | تست سریع |
| `README_FA.md` | راهنمای فارسی |
| `README.md` | راهنمای انگلیسی |
| `.env` | تنظیمات API |

---

## 🔧 دستورات مفید

```bash
# اجرای سرور
python app.py

# تست سیستم
python simple_test.py

# بررسی سلامت
curl http://localhost:5000/api/health

# مشاهده تاریخچه
curl http://localhost:5000/api/history
```

---

## 🌐 آدرس‌های مهم

- 🏠 صفحه اصلی: http://localhost:5000
- 🔍 API Health: http://localhost:5000/api/health
- 📜 API Docs: در README.md

---

## ⚠️ نکات مهم

1. **اولین درخواست**: 15-20 ثانیه طول می‌کشد (Cold Start)
2. **درخواست‌های بعدی**: 5-10 ثانیه
3. **اتصال اینترنت**: حتماً فعال باشد (برای API)
4. **پورت 5000**: باید آزاد باشد

---

## 🆘 مشکل دارید؟

### سرور اجرا نمی‌شود
```bash
pip install -r requirements.txt --upgrade
```

### پورت اشغال است
در `.env` تغییر دهید:
```
FLASK_PORT=5001
```

### خطای API
```bash
# بررسی اتصال
python -c "from base_agent import BaseAgent; print('OK')"
```

---

## 📖 مستندات کامل

- 🇮🇷 [راهنمای فارسی](README_FA.md)
- 🇬🇧 [English Guide](README.md)
- ⚡ [Quick Start](QUICKSTART.md)
- 📦 [Installation](INSTALLATION.md)
- 🏗️ [Architecture](PROJECT_STRUCTURE.md)

---

## ✨ ویژگی‌ها

✅ سه عامل هوش مصنوعی (Agree, Opposite, Judge)
✅ LangGraph برای هماهنگی عامل‌ها
✅ GPT-4o-mini از Liara AI
✅ رابط کاربری وب مدرن
✅ REST API کامل
✅ ذخیره‌سازی محلی
✅ منابع علمی معتبر

---

## 🎯 مثال کامل

```bash
# 1. اجرای سرور
python app.py

# 2. در ترمینال دیگر، تست کنید
python simple_test.py

# 3. یا مرورگر را باز کنید
# http://localhost:5000

# 4. سوال بپرسید:
# "Do tomatoes contain antioxidants?"

# 5. نتیجه را ببینید:
# ✅ TRUE (Confidence: 88%)
```

---

## 📊 آنچه سیستم انجام می‌دهد

```
سوال شما
    ↓
Agree Agent → پیدا کردن شواهد موافق
    ↓
Opposite Agent → پیدا کردن شواهد مخالف
    ↓
Judge Agent → تصمیم‌گیری نهایی
    ↓
نمایش نتیجه با منابع
```

---

## 🚀 **همین الان شروع کنید!**

```bash
# اگر سرور اجرا نیست:
python app.py

# مرورگر را باز کنید:
http://localhost:5000

# یک سوال علمی بپرسید و نتیجه را ببینید!
```

---

**موفق باشید! 🎉**

برای سوالات بیشتر، [README_FA.md](README_FA.md) را بخوانید.
