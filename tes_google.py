import os
from langchain_google_genai import ChatGoogleGenerativeAI

# ==========================================
# PASTE KUNCI ASLI KAMU DI BAWAH INI
# Pastikan tidak ada spasi di awal/akhir!
# ==========================================
kunci_asli = "AIzaSyCS5TVBn1pdov8ygifGZnktu05PN5SMTM4"

print("Sedang menghubungi Google Gemini...")

try:
    # Kita tes langsung tanpa lewat environment variable biar pasti
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash", 
        google_api_key=kunci_asli
    )
    
    jawaban = llm.invoke("Sebutkan satu nama buah.")
    print("\n✅ BERHASIL! Kuncinya Benar.")
    print("Jawaban Google:", jawaban.content)

except Exception as e:
    print("\n❌ GAGAL! Kuncinya Salah.")
    print("Pesan Error:", e)