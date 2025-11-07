# FactChecker - سیستم هوش مصنوعی تأیید صحت اطلاعات علمی

## 🎯 خلاصه پروژه

**FactChecker** یک سیستم چند-عامله هوش مصنوعی است که با استفاده از **LangGraph** و **GPT-4o-mini** (از طریق Liara AI) ساخته شده و برای تأیید صحت اطلاعات علمی طراحی شده است.

### سه عامل تخصصی:
1. **Agree Agent** - شواهد پشتیبان‌کننده را جمع‌آوری می‌کند
2. **Opposite Agent** - شواهد مخالف را پیدا می‌کند
3. **Judge Agent** - تصمیم نهایی را اتخاذ می‌کند

---

## ✅ وضعیت فعلی

✅ سیستم نصب و آماده استفاده است
✅ سرور در حال اجرا است: http://localhost:5000
✅ تست‌ها با موفقیت انجام شده‌اند
✅ API کار می‌کند و درست پاسخ می‌دهد

---

## 🚀 نحوه استفاده

### روش 1: از طریق مرورگر

1. سرور را اجرا کنید:
   ```bash
   python app.py
   ```

2. مرورگر خود را باز کنید و به آدرس زیر بروید:
   ```
   http://localhost:5000
   ```

3. یک جمله علمی وارد کنید، مثلاً:
   ```
   "آیا گوجه‌فرنگی حاوی آنتی‌اکسیدان است؟"
   ```

4. روی دکمه "Check the Fact!" کلیک کنید

5. منتظر بمانید تا نتایج نمایش داده شود (5-15 ثانیه)

### روش 2: از طریق Python

```python
from langgraph_workflow import check_fact

result = check_fact("آب در دمای 100 درجه سانتیگراد می‌جوشد")

print(result['judge_result']['decision'])  # TRUE/FALSE/INCONCLUSIVE
print(result['judge_result']['confidence'])  # 0.85
```

### روش 3: از طریق API

```bash
curl -X POST http://localhost:5000/api/check-fact \
  -H "Content-Type: application/json" \
  -d '{"query": "Do tomatoes contain antioxidants?"}'
```

---

## 📊 نمونه خروجی

### سوال:
"آب در دمای 100 درجه سانتیگراد در سطح دریا می‌جوشد"

### نتیجه:

| عامل | خلاصه | منابع |
|------|-------|-------|
| **Agree** | چندین مطالعه علمی تأیید می‌کنند که آب در فشار 1 اتمسفر در 100°C می‌جوشد | 3 منبع |
| **Opposite** | برخی شرایط مانند ناخالصی یا تغییر فشار می‌تواند این دما را تغییر دهد | 3 منبع |
| **Judge** | **TRUE** (اطمینان: 85%) - بر اساس شواهد علمی قوی |

---

## 🛠️ نصب (اگر هنوز نصب نکرده‌اید)

```bash
# نصب وابستگی‌ها
pip install -r requirements.txt

# اجرای تست
python simple_test.py

# اجرای سرور
python app.py
```

---

## 📁 ساختار پروژه

```
facts-checker/
├── app.py                    # سرور Flask
├── agents.py                 # سه عامل هوش مصنوعی
├── base_agent.py            # اتصال به API
├── langgraph_workflow.py    # گردش کار LangGraph
├── storage.py               # ذخیره‌سازی JSON
├── templates/index.html     # رابط کاربری وب
├── .env                     # تنظیمات API
└── requirements.txt         # وابستگی‌ها
```

---

## 🔍 API Endpoints

### 1. بررسی صحت اطلاعات
```
POST /api/check-fact
Body: {"query": "your statement here"}
```

### 2. مشاهده تاریخچه
```
GET /api/history?limit=10
```

### 3. پاک کردن حافظه
```
POST /api/clear-memory
Body: {"agent": "all"}
```

### 4. بررسی سلامت سرور
```
GET /api/health
```

---

## 📝 مثال‌های سوال

### تغذیه:
- "آیا گوجه‌فرنگی حاوی آنتی‌اکسیدان است؟"
- "Do tomatoes contain antioxidants?"

### سلامت:
- "آیا ویتامین C از سرماخوردگی جلوگیری می‌کند؟"
- "Can vitamin C prevent colds?"

### علوم:
- "آیا هسته زمین از آهن ساخته شده است؟"
- "Is Earth's core made of iron?"

### فیزیک:
- "آیا نور سریع‌تر از صوت حرکت می‌کند؟"
- "Does light travel faster than sound?"

---

## ⚙️ تنظیمات

فایل `.env` حاوی تمام تنظیمات است:

```bash
LIARA_API_BASE_URL=https://ai.liara.ir/api/.../v1
LIARA_MODEL_ID=openai/gpt-4o-mini
LIARA_API_KEY=eyJhbGciOiJIUzI1NiIs...

FLASK_PORT=5000
FLASK_DEBUG=True
```

---

## 🔧 عیب‌یابی

### سرور اجرا نمی‌شود
```bash
# بررسی وابستگی‌ها
pip install -r requirements.txt --upgrade
```

### پورت 5000 اشغال است
فایل `.env` را ویرایش کنید:
```
FLASK_PORT=5001
```

### پاسخ‌ها کند هستند
- اولین درخواست: 15-20 ثانیه (Cold Start)
- درخواست‌های بعدی: 5-10 ثانیه

### خطای API
```bash
# تست اتصال API
python -c "from base_agent import BaseAgent; agent = BaseAgent('Test', 'test'); print('OK')"
```

---

## 📊 نتایج تست

✅ **Storage System**: موفق
✅ **API Connection**: موفق
✅ **Complete Workflow**: موفق
✅ **Response Time**: 26 ثانیه (نرمال)

---

## 💡 نکات مهم

1. **دقیق باشید**: سوالات مشخص بهتر از سوالات کلی جواب می‌گیرند
2. **زبان انگلیسی**: نتایج بهتری برای سوالات انگلیسی دارد
3. **صبر کنید**: پردازش 5-20 ثانیه طول می‌کشد
4. **منابع**: همیشه منابع علمی را بررسی کنید

---

## 🎓 ویژگی‌ها

✅ سیستم چند-عامله با LangGraph
✅ استفاده از GPT-4o-mini (Liara AI)
✅ رابط کاربری وب مدرن
✅ ذخیره‌سازی محلی JSON
✅ حافظه 5 پیام برای هر عامل
✅ ارجاع به منابع علمی
✅ REST API کامل
✅ مستندات جامع

---

## 🚀 استفاده فعلی

سرور در حال اجرا است و می‌توانید:

1. **مرورگر**: http://localhost:5000 را باز کنید
2. **Terminal**: `python simple_test.py` را اجرا کنید
3. **API**: از curl یا Postman استفاده کنید

---

## 📞 کمک و پشتیبانی

- مستندات کامل: [README.md](README.md)
- راهنمای سریع: [QUICKSTART.md](QUICKSTART.md)
- نصب: [INSTALLATION.md](INSTALLATION.md)
- ساختار: [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

---

## 🎉 وضعیت پروژه

**✅ کامل و آماده استفاده!**

سرور در حال اجرا است:
```
http://localhost:5000
```

برای توقف سرور: `Ctrl + C` در ترمینال

---

**موفق باشید! 🚀**
