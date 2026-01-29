from module import Film

filmek:list[Film] = []
file = open('marvel.txt', 'r', encoding='utf-8')
for r in file: filmek.append(Film(r))

print(f'3.1: filmek szama: {len(filmek)}')

gyks:int = 0
for f in filmek: gyks += f.gyartasi_koltseg
print(f'3.2: atlagos gyartasi koltseg: ${gyks/len(filmek):.2f}M')

maxi:int = 0
for i in range(1, len(filmek)):
  if filmek[i].bev_kiad_arany > filmek[maxi].bev_kiad_arany:
    maxi = i
print(f'3.3: legjobb koltsegvetes: {filmek[maxi].cim}')

ev:str = input(f'3.4: irj be egy evszamot: ')
print(f'  {ev} evben bemutatott marvel filmek:')
for f in filmek:
  if f.bemutato.startswith(ev):
    print(f'    - {f.cim}')