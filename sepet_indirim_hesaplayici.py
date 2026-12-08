# Soru= Bir e-ticaret sitesi için kullanıcıdan sepet tutarını (TL) alan ve aşağıdaki kurallara göre ödenecek net tutarı hesaplayan bir Python programı yazın:
# 250 TL'nin altı: İndirim uygulanmaz, sepete 40 TL kargo ücreti eklenir.
# 250 TL - 499.99 TL arası: Kargo ücretsizdir, indirim uygulanmaz.
# 500 TL - 999.99 TL arası: Kargo ücretsizdir ve %10 indirim uygulanır.
# 1000 TL ve üzeri: Kargo ücretsizdir ve %20 indirim uygulanır.
# Program; uygulanan kampanyaı, indirim miktarını ve toplam ödenecek tutarı ekrana yazdırmalıdır.

sepet_tutari= float(input("Sepet tutarını giriniz (TL): "))

kargo_ucreti= 0.0
indirim_orani= 0.0

if sepet_tutari < 0:
    print("Hata: Sepet tutarı negatif olamaz.")
elif sepet_tutari < 250:
    kargo_ucreti= 40.0
    kampanya_bilgisi= "250 TL altı siparişlerde 40 TL kargo ücreti uygulanır."
elif sepet_tutari < 500:
    kampanya_bilgisi= "Kargo bedava!"
elif sepet_tutari < 1000:
    indirim_orani= 0.10
    kampanya_bilgisi= "Kargo bedava + %10 süper indirimi kazandınız!"
else:
    indirim_orani= 0.20
    kampanya_bilgisi= "Kargo bedava + %20 süper indirim kazandınız!"


if sepet_tutari >= 0:
    indirim_tutari= sepet_tutari * indirim_orani
    odenecek_tutar= sepet_tutari - indirim_tutari + kargo_ucreti

    print(f"\nKampanya Durumu : {kampanya_bilgisi}")
    print(f"İndirim Tutaru : -{indirim_tutari:.2f} TL")
    print(f"Kargo Ücreti : +{kargo_ucreti:.2f} TL")
    print(f"Ödenecek Tutar : {odenecek_tutar:.2f} TL")
