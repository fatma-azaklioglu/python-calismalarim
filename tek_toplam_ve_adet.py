# Soru= "14 7 25 3 18" gibi boşlukla ayrılmış sayıları tek input ile alın;
# 10'dan büyük sayıların adedini ve tek sayıların toplamını ekrana yazdırın.

sayilar= input("Sayıları boşlukla girin: ").split()

on_buyuk_adet= 0
tek_toplam= 0

for s in sayilar:
    sayi= int(s)
    if sayi > 10:
        on_buyuk_adet += 1
    if sayi % 2 != 0:
        tek_toplam += sayi

print("10'dan büyük sayı adedi:", on_buyuk_adet)
print("Tek sayıların toplamı:", tek_toplam)