from module import Bolygo

bolygok:list[Bolygo] = []
file = open('solsys.txt', 'r', encoding='utf-8')
for r in file: bolygok.append(Bolygo(r))

print(f'\t3.1: bolygok szama: {len(bolygok)} db')

hsz:int = 0
for b in bolygok: hsz += b.holdak_szama
print(f'\t3.2: holdak szamanak atlaga: {hsz/len(bolygok)}')

maxi:int = 0
for i in range(1, len(bolygok)):
  if bolygok[i].terfogat_arany > bolygok[maxi].terfogat_arany:
    maxi = i
print(f'\tlegnagyobb terfogatu bolygo: {bolygok[maxi].nev}')

keresett:str = input(f'\t3.3: irj be valamit: ')
i:int = 0
while i < len(bolygok) and bolygok[i].nev.lower() != keresett.lower():
  i += 1
if i < len(bolygok): print(f'\t\tvan {keresett} nevu bolygo')
else: print(f'\t\tnincs {keresett} nevu bolygo')

mhsz:int = int(input('\t3.4: irj be egy szamot: '))
thv:list[str] = []
for b in bolygok:
  if b.holdak_szama > mhsz:
    thv.append(b.nev)
print(f'\ta kovetkezo bolygoknak van tobb holdja, mint {mhsz}')
print(f'\t{thv}')