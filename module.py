class Bolygo:
  def __init__(self, sor:str):
    v:list[str] = sor.strip().split(';')
    self.nev:str = v[0]
    self.holdak_szama:int = int(v[1])
    self.terfogat_arany:float = float(v[2])


class Film:
  def __init__(self, sor:str):
    tmp:list[str] = sor.strip().split(';')
    self.cim:str = tmp[0]
    self.fazis:int = int(tmp[1])
    self.bemutato:str = tmp[2]
    self.gyartasi_koltseg:int = int(tmp[3])
    self.mozijegy_bevetel:int = int(tmp[4])
    
    self.bev_kiad_arany:float = self.mozijegy_bevetel / self.gyartasi_koltseg