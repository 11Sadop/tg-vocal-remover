# 🎤 بوت عزل الصوت الاحترافي (AI Vocal Remover)

بوت تليجرام متطور يقوم بفصل صوت المغني عن الموسيقى بجودة استوديو باستخدام تقنية **MDX-Net**.

## 🚀 المميزات
- فصل عالي الجودة بدون ضجيج أو تسريب للموسيقى.
- دعم الملفات الصوتية ومقاطع الفيديو.
- استخدام نموذج `UVR-MDX-NET-Voc_FT` المتطور.

## 🛠️ التشغيل على Hugging Face (مجاناً 16GB RAM)
1. افتح [Hugging Face New Space](https://huggingface.co/new-space).
2. اختر اسماً للـ Space.
3. اختر **Docker** كـ SDK.
4. اضغط **Create Space**.
5. اذهب إلى **Settings** -> **Connected GitHub Repository**.
6. اربط هذا المستودع: `11Sadop/tg-vocal-remover`.
7. انتظر دقيقتين وسيعمل البوت تلقائياً!

## ⚙️ المتغيرات المطلوبة
يجب إضافة التوكن في كود `bot.py` أو كـ Environment Variable في السيرفر:
- `BOT_TOKEN`: توكن البوت الخاص بك.
