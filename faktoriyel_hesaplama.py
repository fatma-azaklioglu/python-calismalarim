# Soru= Kullanıcıdan bir tam sayı alıp bu sayının faköriyelini for döngüsü kullanarak hesaplayan ve ekrana yazdıran bir program yazın.
# Denemek için örnek girdi: 5 -> Çıktı: 5! = 120

sayi= int(input("Fakröriyeli hesaplanacak sayıyı giriniz: "))

if sayi < 0:
    print("Negarif sayıların faktöriyeli hesaplanmaz.")
else:
    faktöriyel = 1
    for i in range(1, sayi + 1):
        faktöriyel *= i

    print(f"{sayi}! = {faktöriyel}")
    
