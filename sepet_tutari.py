# Soru= Bir alışveriş sepetindeki ürünlerin fiyatları bir listede tutulmaktadır.
# for döngüsü kullanarak sepetteki tüm ürünlerin toplam tutarını hesaplayın.
# Ayrıca fiyatı 100 TL ve üzerinde olan kaç adet ürün olduğunu bularak ekrana yazdırın.

fiyatlar= [45, 120, 85, 250, 30, 150]
toplam_tutar= 0
yuz_tl_uzeri_sayisi= 0

for fiyat in fiyatlar:
    toplam_tutar += fiyat

    if fiyat >= 100:
        yuz_tl_uzeri_sayisi += 1

print(f"Sepet toplam tutarı: {toplam_tutar} TL")
print(f"100 TL ve üzeri ürün sayısı: {yuz_tl_uzeri_sayisi}")
