# ============================================================
# HAFTA 2 — EGZERSİZ 2
# Konu: elif zinciri
# Süre: ~25 dakika
# ============================================================
#
# ELIF NEDİR?
# İkiden fazla seçenek olduğunda elif kullanılır.
#
#   if koşul1:
#       ...
#   elif koşul2:
#       ...
#   elif koşul3:
#       ...
#   else:
#       ...
#
# Python yukarıdan aşağı bakar. İlk doğru koşulda durur,
# geri kalanına bakmaz.
# ============================================================


# --- BÖLÜM 1: Harf notu ---

# Bu örneği incele:
puan = 90

if puan >= 90:
    harf = "AA"
elif puan >= 80:
    harf = "BA"
elif puan >= 70:
    harf = "BB"
elif puan >= 60:
    harf = "CB"
else:
    harf = "FF"

print(f"Puanın: {puan} → Harf notun: {harf}")

# TODO 1: puan değişkenini 55, 85, 90 yapıp tekrar çalıştır.
# Her seferinde doğru harf notu çıkıyor mu?

puan = int(input ("Puanın "))

# --- BÖLÜM 2: Kullanıcıdan puan al ---

# TODO 2: Yukarıdaki kodu kullanıcıdan puan alacak şekilde yaz.
# int(input(...)) kullan.
# Aynı harf notu sistemini uygula.

if puan >= 90:
    harf = "AA"
elif puan >= 80:
    harf = "BA"
elif puan >= 70:
    harf = "BB"
elif puan >= 60:
    harf = "CB"
else:
    harf = "FF"

print(f"Puanın: {puan} → Harf notun: {harf}")

# --- BÖLÜM 3: Hava durumu ---

# TODO 3: Kullanıcıdan sıcaklık al (int).
# 35 ve üstü    → "Çok sıcak, su iç."
# 25–34 arası   → "Güzel hava."
# 15–24 arası   → "Serin, mont al."
# 14 ve altı    → "Soğuk, kalın giy."

sıcaklık = int(input("Sıcaklığın "))
if sıcaklık >= 35:
    print ("çok sıcak su iç")
elif sıcaklık >= 25:
    print ("hava ılık tişört giy")
elif sıcaklık >= 15:
    print ("serin hırka giy")
else:
    print ("çok soğuk mont giy")

# --- BÖLÜM 4: Gün adı ---

# TODO 4: Kullanıcıdan 1–7 arası bir sayı al.
# 1 → "Pazartesi", 2 → "Salı" ... 7 → "Pazar" yazdır.
# 1–7 dışında bir şey girerse "Geçersiz gün." yazdır.

gun = int(input("Kaçıncı gün? "))
if gun == 1:
    print ("Pazartesi")
elif gun == 2:
    print ("Salı")
elif gun == 3:
    print ("Çarşamba")
elif gun == 4:
    print ("Perşembe")
elif gun == 5:
    print ("Cuma")
elif gun == 6:
    print ("Cumartesi")
elif gun == 7:
    print ("Pazar")
else:
    print ("Geçersiz gün")
# --- BONUS ---
# elif yerine iç içe if kullansaydık ne olurdu?
# Dene ve Claude'a anlat.
