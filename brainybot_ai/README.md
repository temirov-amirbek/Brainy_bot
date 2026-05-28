# BrainyBot AI - Professional Telegram Bot

BrainyBot AI - bu universal AI yordamchi bo'lib, u savollarga javob berish, rasmlarni tahlil qilish va PDF hujjatlar bilan ishlash imkoniyatiga ega.

## Imkoniyatlar

- **AI Chat:** Professional va aniq javoblar (ChatGPT uslubida).
- **Image Solver:** Rasmdagi savol va masalalarni tahlil qilish.
- **PDF AI:** PDF, DOCX va TXT fayllarini tahlil qilish va summary qilish.
- **Ko'p tilli:** O'zbek, Rus va Ingliz tillari.
- **Premium Tizim:** Limitlar va qo'shimcha imkoniyatlar.
- **Admin Panel:** Statistika va foydalanuvchilarni boshqarish.

## Texnologiyalar

- Python 3.11
- Aiogram 3
- OpenAI API (GPT-4o, GPT-4o-mini)
- PostgreSQL (SQLAlchemy + Alembic)
- Redis (FSM & Caching)
- Docker & Docker Compose

## O'rnatish

1. Repozitoriyani yuklab oling.
2. `.env.example` faylini `.env` ga o'zgartiring va API keylarni kiriting.
3. Docker orqali ishga tushiring:
   ```bash
   docker-compose up -d --build
   ```

## Arxitektura

- `handlers/`: Telegram xabarlarini qayta ishlash.
- `services/`: Tashqi API va biznes mantiq.
- `database/`: DB modellari va migratsiyalar.
- `middlewares/`: Avtorizatsiya va boshqa qatlamlar.
- `keyboards/`: Inline va Reply tugmalar.
- `states/`: FSM holatlari.
- `utils/`: Yordamchi funksiyalar.
