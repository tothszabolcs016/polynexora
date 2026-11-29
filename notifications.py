from datetime import datetime

def ertesit(adat, cimzett, kitol, szoveg):
    """ Értesítést ad a címzettnek. A mentés a hívó feladata. """
    if cimzett == kitol or cimzett not in adat['user']:
        return

    nev = adat['user'].get(kitol, {}).get('teljes_nev', kitol)
    adat['user'][cimzett].setdefault('ertesitesek', []).append({
        'szoveg': f'{nev} ({kitol}) {szoveg}',
        'idopont': datetime.now().strftime('%Y-%m-%d %H:%M'),
        'olvasott': False
    })

def olvasatlan_db(adat, felhasznalonev):
    """ Visszaadja a felhasználó olvasatlan értesítéseinek számát. """
    ertesitesek = adat['user'][felhasznalonev].get('ertesitesek', [])
    return sum(1 for ertesites in ertesitesek if not ertesites['olvasott'])

def rovidit(szoveg, hossz=30):
    """ A hosszú szöveget lerövidíti, hogy elférjen az értesítésben. """
    return szoveg if len(szoveg) <= hossz else szoveg[:hossz] + '...'

class Ertesitesek:
    """ Az értesítések megtekintését és törlését kezelő osztály. """

    def __init__(self, adatkezeles, jelenlegi_felhasznalo):
        self.adatkezeles = adatkezeles
        self.jelenlegi_felhasznalo = jelenlegi_felhasznalo

    def kiir(self, ertesitesek):
        # A legfrissebb értesítés kerül legfelülre
        for ertesites in reversed(ertesitesek):
            jeloles = '' if ertesites['olvasott'] else '[ÚJ] '
            print(f"-> {jeloles}{ertesites['idopont']} | {ertesites['szoveg']}")

    def execute(self):
        while True:
            adat = self.adatkezeles.adat_beolvas()
            ertesitesek = adat['user'][self.jelenlegi_felhasznalo].get('ertesitesek', [])

            print(f'\n=====[ÉRTESÍTÉSEK ({olvasatlan_db(adat, self.jelenlegi_felhasznalo)} új)]=====')
            print('1. Új értesítések megtekintése')
            print('2. Összes értesítés megtekintése')
            print('3. Értesítések törlése')
            print('4. Vissza a főmenübe')

            valasztas = input('\nKérem válasszon -> ').strip()

            if valasztas in ('1', '2'):
                if valasztas == '1':
                    lista = [e for e in ertesitesek if not e['olvasott']]
                else:
                    lista = ertesitesek

                if not lista:
                    print('\n[Információ]: Nincs megjeleníthető értesítés.')
                    continue

                print()
                self.kiir(lista)

                # A megjelenített értesítések olvasottá válnak
                for ertesites in lista:
                    ertesites['olvasott'] = True
                self.adatkezeles.adat_mentes(adat)

            elif valasztas == '3':
                adat['user'][self.jelenlegi_felhasznalo]['ertesitesek'] = []
                self.adatkezeles.adat_mentes(adat)
                print('\n[Információ]: Az értesítések törölve.')

            elif valasztas == '4':
                break

            else:
                print('\n[Hiba]: Érvénytelen választás!')
