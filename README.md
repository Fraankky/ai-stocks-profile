# AI Stock Profile - BEI Analyzer

Aplikasi web sederhana untuk menganalisis profil fundamental saham di Bursa Efek Indonesia (BEI) menggunakan AI.

## Fitur

- Input kode emiten (contoh: `BBCA`, `BBRI`, `TLKM`)
- AI menganalisis dan menampilkan profil fundamental saham
- Informasi yang ditampilkan: sektor, pemilik, kekuatan utama, perkembangan terkini, dan insight investasi

## Tech Stack

- **Backend**: FastAPI + Python 3.13
- **AI**: OpenAI SDK via OpenRouter (`openai/gpt-oss-120b` with reasoning)
- **Templating**: Jinja2
- **Frontend**: HTML template

## Setup

1. Clone repo dan masuk ke direktori:
   ```bash
   cd openai-sdk-stocks
   ```

2. Install dependencies:
   ```bash
   uv sync
   ```

3. Buat file `.env` dan isi API key:
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key
   ```

4. Jalankan server:
   ```bash
   uvicorn app.main:app --reload
   ```

5. Buka browser di `http://localhost:8000/stocks`

## Struktur Proyek

```
app/
├── main.py                  # Entry point FastAPI
├── modules/
│   └── stocks/
│       ├── router.py        # Route handler
│       └── prompt.py        # System prompt untuk AI
└── utils/
    └── openai.py            # OpenAI client setup
templates/
├── index.html               # Halaman input
└── stocks.html              # Halaman hasil analisis
```
