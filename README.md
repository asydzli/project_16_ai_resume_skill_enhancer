# Project 16 - AI Resume Skill Enhancer

AI Resume Skill Enhancer adalah aplikasi Streamlit untuk merapikan dan meningkatkan bagian skill resume agar lebih relevan dengan target posisi. Project ini menggunakan Google Gemini API melalui package `google-genai`.

## Fitur

- Input skill saat ini
- Input target posisi
- Pilihan level pengalaman
- Validasi input
- Error handling saat API gagal
- Output skill resume yang lebih rapi dan ATS-friendly

## Teknologi

- Python 3.13+
- Streamlit
- Google Gemini API (`google-genai`)
- python-dotenv
- VS Code
- Virtual Environment

## Cara Menjalankan

1. Buat virtual environment.

```bash
python -m venv venv
```

2. Aktifkan virtual environment.

```bash
venv\Scripts\activate
```

3. Install dependency.

```bash
pip install -r requirements.txt
```

4. Buat file `.env` berdasarkan `.env.example`, lalu isi API key Gemini.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

5. Jalankan aplikasi.

```bash
streamlit run app.py
```

## Catatan

Jangan upload file `.env` ke repository. File tersebut sudah masuk ke `.gitignore`.
