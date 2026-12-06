# Soru= Bir tekerlemede "l" harfi kaç kez geçiyor ?
# "Dal sarkar kartal kalkar, kartal kalkar dal sarkar."

tekerleme= "Dal sarkar kartal kalkar, kartal kalkar dal sarkar."
hedef_harf= "l"
sayac= 0

for karakter in tekerleme.lower():
    if karakter == hedef_harf:
        sayac += 1

print(f"Tekerlemede '{hedef_harf}' harfi {sayac} kez geçiyor.")