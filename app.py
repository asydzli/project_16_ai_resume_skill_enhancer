import os

import streamlit as st
from dotenv import load_dotenv
from google import genai


MODEL_NAME = "gemini-2.5-flash"
MAX_INPUT_CHARACTERS = 12000


def load_api_key() -> str | None:
    """Membaca API key Gemini dari file .env atau environment variable."""
    load_dotenv()
    return os.getenv("GEMINI_API_KEY")


def build_prompt(current_skills: str, target_role: str, experience_level: str) -> str:
    """Menyusun prompt untuk meningkatkan bagian skill resume."""
    return f"""
Anda adalah career coach untuk programmer pemula hingga intermediate.

Tingkatkan bagian skill resume berdasarkan detail berikut:
- Target posisi: {target_role}
- Level pengalaman: {experience_level}
- Skill saat ini: {current_skills}

Aturan output:
- Gunakan bahasa Indonesia.
- Kelompokkan skill menjadi technical skills, tools, soft skills, dan project keywords.
- Berikan versi skill resume yang lebih rapi dan ATS-friendly.
- Berikan saran skill yang perlu dipelajari berikutnya.
- Jangan mengarang pengalaman kerja atau sertifikasi.
"""


def generate_result(api_key: str, prompt: str) -> str:
    """Mengirim prompt ke Gemini dan mengembalikan hasil."""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
    return response.text or ""


def main() -> None:
    st.set_page_config(page_title="AI Resume Skill Enhancer", page_icon="AI", layout="centered")
    st.title("AI Resume Skill Enhancer")
    st.caption("Rapikan dan tingkatkan bagian skill resume agar lebih kuat.")

    api_key = load_api_key()
    if not api_key:
        st.error("GEMINI_API_KEY belum ditemukan. Buat file .env dari .env.example.")
        st.stop()

    with st.sidebar:
        st.header("Pengaturan")
        target_role = st.text_input("Target posisi", value="Python Developer")
        experience_level = st.selectbox("Level pengalaman", ["Pemula", "Junior", "Intermediate"])
        st.info("Model: gemini-2.5-flash")

    with st.form("skill_form"):
        current_skills = st.text_area(
            "Skill saat ini",
            height=260,
            placeholder="Contoh: Python, Streamlit, SQL, Git, membuat project portfolio sederhana.",
        )
        submitted = st.form_submit_button("Tingkatkan Skill Resume")

    if submitted:
        clean_skills = current_skills.strip()
        clean_role = target_role.strip()

        if not clean_skills or not clean_role:
            st.warning("Lengkapi skill saat ini dan target posisi.")
            st.stop()
        if len(clean_skills) < 30:
            st.warning("Daftar skill terlalu pendek. Masukkan minimal 30 karakter.")
            st.stop()
        if len(clean_skills) > MAX_INPUT_CHARACTERS:
            st.warning(f"Input terlalu panjang. Maksimal {MAX_INPUT_CHARACTERS} karakter.")
            st.stop()

        prompt = build_prompt(clean_skills, clean_role, experience_level)
        with st.spinner("Gemini sedang meningkatkan skill resume..."):
            try:
                result = generate_result(api_key, prompt)
            except Exception as error:
                st.error(f"Terjadi error saat menghubungi Gemini: {error}")
                st.stop()

        if not result.strip():
            st.warning("Gemini tidak mengembalikan hasil. Coba lagi.")
            st.stop()

        st.subheader("Hasil Skill Resume")
        st.markdown(result)


if __name__ == "__main__":
    main()
