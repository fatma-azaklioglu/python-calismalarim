# Soru= Fiyatı 35 TL olan bir kahveyi almak için kullanıcıdan para girişi isteyen bir program yazın. 
# Kullanıcı ödemeyi tek seferde veya parça parça yapabilsin; atılan toplam tutar 35TL'ye ulaşana kadar eksik kalan miktarı ekranda göstererek para istemeye devam etsin.
# Toplam tutar 35 TL'ye ulaştığında veya geçtiğinde döngüyü sonlandırıp varsa para üstünü hesaplayarak ekrana yazdırsın.

kahve_fiyati= 35
atilan_para= 0

while atilan_para < kahve_fiyati:
    kalan= kahve_fiyati - atilan_para
    eklenen= int(input(f"Eksik tutar {kalan} TL. Para atın: "))

    if eklenen <= 0:
        print("Geçersiz tutar! Lütfen pozitif bir miktar girin.")
        continue
    
    atilan_para += eklenen

para_ustu= atilan_para - kahve_fiyati
print(f"Kahveniz hazırlanıyor! Para üstünü: {para_ustu} TL")
