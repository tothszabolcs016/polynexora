import json
import os

class Adatkezeles:
    """ A használt adatok beolvasásáért és mentéséért felelős osztály """
    def __init__(self, fajlnev=None):
        mappa = os.path.dirname(os.path.abspath(__file__))
        self.fajlnev = fajlnev or os.path.join(mappa, 'adatok.json')

    def adat_beolvas(self):
        if not os.path.exists(self.fajlnev):
            return {'user':{}, 'message':[], 'posts':[]}
        
        try:
            with open(self.fajlnev, 'r', encoding='utf-8') as f:
                adat = json.load(f)
        except (json.JSONDecodeError, UnicodeDecodeError) as hiba:
            raise SystemExit(f'[Hiba]: Sérült adatfájl ({self.fajlnev}): {hiba}')
        if not isinstance(adat, dict):
            raise SystemExit(f'[Hiba]: Hibás szerkezetű adatfájl ({self.fajlnev})')

        adat.setdefault('user', {})
        adat.setdefault('message', [])
        adat.setdefault('posts', [])
        return adat

    def adat_mentes(self, adat):
        ideiglenes = self.fajlnev + '.tmp'
        with open(ideiglenes, 'w', encoding='utf-8') as f:
            json.dump(adat, f, ensure_ascii=False, indent=4)
        os.replace(ideiglenes, self.fajlnev)