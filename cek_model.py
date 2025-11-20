import os
import google.generativeai as genai

# TEMPEL KUNCI ASLI KAMU DI SINI
os.environ["GOOGLE_API_KEY"] = "AIzaSyCS5TVBn1pdov8ygifGZnktu05PN5SMTM4"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

print("Sedang mengambil daftar model dari Google...")
print("="*40)

try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"- {m.name}")
            
    print("="*40)
    print("✅ Koneksi Sukses! Pilih salah satu nama di atas.")

except Exception as e:
    print("❌ Gagal connect ke Google.")
    print("Error:", e)