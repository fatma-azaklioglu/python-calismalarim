# Soru= Kullanıcıdan toplam saniye bilgisini alıp bunun kaç saat, kaç dakika ve kaç saniye ettiğini hesaplayıp ekrana yazdıran bir program yazın.
# Denemek için örnek girdi: 3665 -> Çıktı: 1 saat 1 dakika 5 saniye

toplam_saniye= int(input("Toplam saniyeyi giriniz: "))
saat= toplam_saniye // 3600
kalan_saniye= toplam_saniye % 3600
dakika= kalan_saniye // 60
saniye= kalan_saniye % 60

print(f"{saat} saat {dakika} dakika {saniye} saniye")
