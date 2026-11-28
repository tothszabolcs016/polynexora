import getpass
import hashlib
import hmac
import os
from datetime import date

def jelszo_hash(jelszo, so):
    return hashlib.scrypt(jelszo.encode('utf-8'), salt=bytes.fromhex(so), n=2**14, r=8, p=1).hex()

def uj_jelszo(user):
    while True:
        jelszo = getpass.getpass('Adja meg a kívánt jelszót (min. 6 karakter) -> ')
        if len(jelszo) < 6:
            print('\n[Figyelmeztetés]: A jelszó túl rövid!')
        elif jelszo != getpass.getpass('Adja meg újra a jelszavát -> '):
            print('\n[Figyelmeztetés]: A két jelszó nem egyezik!')
        else:
            break
    user['jelszo_so'] = os.urandom(16).hex()
    user['jelszo_hash'] = jelszo_hash(jelszo, user['jelszo_so'])

class Regisztracio:
    """ A felhasználó regisztrációjáért felelős osztály """
    def __init__(self, adatkezeles):
        self.adatkezeles = adatkezeles

    def execute(self):
        print('\n=====[REGISZTRÁCIÓ]=====')
        adat = self.adatkezeles.adat_beolvas()
        felhasznalonev = input('Adja meg a kívánt felhasználónevet -> ').strip()

        if not felhasznalonev:
            print('\n[Figyelmeztetés]: A felhasználónév nem lehet üres!')
            return
        
        if felhasznalonev in adat['user']:
            print(f"\n[Hiba]: Ez a felhasználónév ('{felhasznalonev}') már foglalt!")
            return


        teljes_nev = input('Adja meg a teljes nevét (pl.: Tóth Szabolcs László) -> ').strip()
        if not teljes_nev:
            print('\n[Figyelmeztetés]: A teljes név nem lehet üres!')
            return

        nem = ''
        while True:
            print('Adja meg identitását')
            print('1. Férfi')
            print('2. Nő')

            valasztas = input('\nKérem válasszon -> ').strip()

            if valasztas == '1':
                nem = 'ferfi'
                break
            elif valasztas == '2':
                nem = 'no'
                break
            else:
                print('\n[Hiba]: Érvénytelen választás!')

        szuletesi_datum = ''
        while True:
            nap = input('Adja meg születési idejét (pl.: 2006-06-14) -> ').strip().replace('-','')
            if nap.isdigit() and len(nap) == 8:
                try:
                    datum = date.fromisoformat(f'{nap[:4]}-{nap[4:6]}-{nap[6:]}')
                    if datum <= date.today():
                        szuletesi_datum = datum.isoformat()
                        break
                except ValueError:
                    pass
            print('\n[Figyelmeztetés]: Érvénytelen dátum!')

        iskola = input('Adja meg tanulmányait -> ').strip()
        lakhely = input('Adja meg lakhelyét -> ').strip()


        adat['user'][felhasznalonev] = {
            'teljes_nev':teljes_nev,
            'nem':nem,
            'szuletesi_datum':szuletesi_datum,
            'lakhely':lakhely,
            'iskola':iskola,
            'baratok':[],
            'baratjeloles':[],
        }

        uj_jelszo(adat['user'][felhasznalonev])
        self.adatkezeles.adat_mentes(adat)
        print('\n[Információ]: Sikeres regisztráció!')

class Bejelentkezes:
    """ A bejelentkezési folyamatért felelős osztály """

    def __init__(self, adatkezeles):
        self.adatkezeles = adatkezeles

    def execute(self):
        print('\n=====[BEJELENTKEZÉS]=====')
        adat = self.adatkezeles.adat_beolvas()
        felhasznalonev = input('Adja meg a felhasználónevét -> ').strip()

        if felhasznalonev not in adat['user']:
            print('\n[Hiba]: Nem található ilyen felhasználó!')
            return None

        felhasznalo = adat['user'][felhasznalonev]
        if 'jelszo_hash' not in felhasznalo:
            uj_jelszo(felhasznalo)
            self.adatkezeles.adat_mentes(adat)
        else:
            jelszo = getpass.getpass('Adja meg a jelszavát -> ')
            if not hmac.compare_digest(jelszo_hash(jelszo, felhasznalo['jelszo_so']), felhasznalo['jelszo_hash']):
                print('\n[Hiba]: Hibás jelszó!')
                return None

        print(f"\nÜdv újra, {adat['user'][felhasznalonev]['teljes_nev']}!")
        return felhasznalonev