# Soru= Bir kullanıcının 7 günlük adım sayılarını sırayla kullanıcıdan alan bir program yazın.
# Her gün için 10.000 adım hedefine ulaşılıp ulaşılmadığını kontrol etsin.
# 7 günün sonunda toplam adımı, günlük ortalamayı ve hedefe ulaşılan gün sayısını yazdırsın.

gunluk_hedef= 10000
toplam_adim= 0
hedef_gun_sayisi= 0

for gun in range(1, 8):
    adim= int(input(f"{gun}. gün adım sayısınızı girin: "))
    toplam_adim += adim

    if adim >= gunluk_hedef:
        hedef_gun_sayisi += 1

ortalama_adim= toplam_adim / 7 

print(f"Haftalık toplam adım: {toplam_adim}")
print(f"Gümlük ortalama adım: {ortalama_adim:.0f}")
print(f"Hedefe ulaşılan gün sayısı: {hedef_gun_sayisi} / 7")
