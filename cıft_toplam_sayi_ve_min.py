# Soru= "8 3 12 5" gibi boşlukla ayrılmış sayıları tek input ile alın;
# çift sayıların toplamını ve en küçük sayıyı ekrana yazdırın.

sayilar= input("Sayıları boşlukla girin: ").split()

cift_toplam= 0
en_kucuk= int(sayilar[0])

for s in sayilar:
    sayi= int(s)
    if sayi % 2 == 0:
        cift_toplam += sayi
    if sayi < en_kucuk:
        en_kucuk= sayi

print("Çiftlerin toplamı:", cift_toplam)
print("En küçük sayı:", en_kucuk)
