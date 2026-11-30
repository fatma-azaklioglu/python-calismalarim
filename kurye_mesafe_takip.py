# Soru= Bir kurye her teslimatta ortalama 750 metre yol gitmektedir.
# Gün içinde toplam 10 teslimat yapan bu kuryenin;
# - Her teslimat sonunda o ana kadar katettiği toplam mesafeyi metre cinsinden yazdıran,
# - En sonda toplam mesafeyi kilometre olarak da gösteren programı yazınız.

teslimat_mesafesi= 750 #(m)
toplam_teslimat= 10
toplam_mesafe= 0

for teslimat in range(1, toplam_teslimat + 1):
    toplam_mesafe += teslimat_mesafesi
    print(f"{teslimat}. teslimat sonunda toplam mesafe: {toplam_mesafe} metre")

toplam_km= toplam_mesafe / 1000

print("-" * 45)
print(f"Gün sonunda katedilen toplam mesafe: {toplam_km} km ")