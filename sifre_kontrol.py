# Soru= Doğru şifresi "1234" olan bir sistemde kullanıcıya en fazla 3 giriş hakkı verin.
# Doğru girerse "Giriş başarılı!", 3 hakkında da bilemezse "Hesap bloke edildi!" yazdırın.

dogru_sifre= "1234"
hak= 3

while hak > 0:
    girilen= input("Şifrenizi girin: ")
    if girilen == dogru_sifre:
        print("Giriş başarılı!")
        break
    else:
        hak -= 1
        print("Hatalı şifre! Kalan hak:", hak)

if hak == 0:
    print("Hesap bloke edildi!")
