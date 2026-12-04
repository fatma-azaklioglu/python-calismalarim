# Soru= Bir tekerlemede s harfi kaç kez geçiyor ? 
# "Şu köşe yaz köşesi, şu köşe kış köşesi, ortada su şişesi."

tekerleme= "Şu köşe yaz köşesi, şu köşe kış köşesi, ortada su şişesi."
hedef_harf= "s"
sayac= 0

for harf in tekerleme.lower():
    if harf == hedef_harf:
        sayac += 1

print(f"Tekerlemede '{hedef_harf}' harfi {sayac} kez geçiyor.")
