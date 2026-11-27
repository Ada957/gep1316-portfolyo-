from datetime import datetime

# Kullanıcı bilgilerini al
ad = input("Adınızı giriniz: ")
dogum_yili = int(input("Doğum yılınızı giriniz: "))

# Yaşı hesapla
guncel_yil = datetime.now().year
yas = guncel_yil - dogum_yili

# Sonuçları göster
print(f"Merhaba {ad}!")
print(f"Bu yıl {yas} yaşına giriyorsunuz.")
print("Python dünyasına hoş geldiniz!")
