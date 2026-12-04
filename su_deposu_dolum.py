# Soru= Bir su deposuna her saat 750 litre su dolduruluyor. 
# 4 saat boyunca her saatin sonunda depoda o ana kadar biriken toplam su miktarını litre cinsinden yazdırın. 
# İşlem bittiğinde toplam su miktarını metreküp cinsinden de gösterin.

saat_sayisi= 4
saatlik_dolum_lt= 750
toplam_su_lt= 0

for saat in range(1, saat_sayisi + 1):
    toplam_su_lt += saatlik_dolum_lt
    print(f"{saat}. saat sonunda toplam su: {toplam_su_lt} litre")

toplam_su_m3= toplam_su_lt / 1000
print(f"\nToplam su miktarı: {toplam_su_m3} m3")
