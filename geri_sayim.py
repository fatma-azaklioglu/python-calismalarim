# Soru= 5'ten 1'e kadar geri sayın;
# 3'e gelince "3 - Hazır!", döngü bitince "Başla!" yazdırın.

sayac= 5

while sayac > 0:
    if sayac == 3:
        print("3 - Hazır!")
    else:
        print(sayac)
    sayac -= 1

print("Başla!")