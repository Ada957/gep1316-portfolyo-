from datetime import datetime

# Kullanıcı bilgilerini al
ad = input("Adınızı giriniz: ")
dogum_yili = int(input("Doğum yılınızı giriniz: "))

# Güncel yılı öğren
guncel_yil = datetime.now().year

# Doğum yılı kontrolü
if dogum_yili > guncel_yil:
    print("Hata: Doğum yılı gelecekte olamaz!")
    exit()

# Yaşı hesapla
yas = guncel_yil - dogum_yili

# Sonuçları göster
print(f"Merhaba {ad}!")
print(f"Bu yıl {yas} yaşına giriyorsunuz.")
print("Python dünyasına hoş geldiniz!")
