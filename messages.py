from notifications import ertesit, rovidit

class Uzenetek:
    """ Az üzenetküldési és olvasási funkciót kezelő osztály. """
    
    def __init__(self, adatkezeles, jelenlegi_felhasznalo):
        self.adatkezeles = adatkezeles
        self.jelenlegi_felhasznalo = jelenlegi_felhasznalo

    def execute(self):
        while True:
            adat = self.adatkezeles.adat_beolvas()
            print(f'\n==========[ÜZENETEK ({self.jelenlegi_felhasznalo})]==========')
            print('1. Üzenetek megtekintése')
            print('2. Új üzenet küldése')
            print('3. Vissza a főmenübe')

            valasztas = input('\nKérem válasszon -> ').strip()

            if valasztas == '1':
                print('\n=====[ÜZENET ELŐZMÉNYEK]=====')
                sajat_uzenetek = [
                    uzenet for uzenet in adat['message'] 
                    if uzenet['kinek'] == self.jelenlegi_felhasznalo or uzenet['kitol'] == self.jelenlegi_felhasznalo
                ]

                if not sajat_uzenetek:
                    print('[Információ]: Még nincsenek üzenetei.')
                else:
                    for uzenet in sajat_uzenetek:
                        if uzenet['kitol'] == self.jelenlegi_felhasznalo:
                            print(f"[Elküldve -> {uzenet['kinek']}]: {uzenet['szoveg']}")
                        else:
                            print(f"[Beérkezett {uzenet['kitol']}-től]: {uzenet['szoveg']}")

            elif valasztas == '2':
                cimzett = input('\nAdja meg a címzett felhasználónevét -> ').strip()
                if cimzett not in adat['user']:
                    print('\n[Figyelmeztetés]: Nem létezik ilyen felhasználó!')
                    continue
                if cimzett == self.jelenlegi_felhasznalo:
                    print('\n[Figyelmeztetés]: Önmagának nem küldhet üzenetet!')
                    continue
                szoveg = input('\nAdja meg az üzenet szövegét -> ').strip()
                if not szoveg:
                    print('\n[Figyelmeztetés]: Az üzenet nem lehet üres!')
                    continue
                adat['message'].append(
                    {'kitol': self.jelenlegi_felhasznalo, 'kinek': cimzett, 'szoveg': szoveg}    
                )
                ertesit(adat, cimzett, self.jelenlegi_felhasznalo, 'üzenetet küldött Önnek.')
                self.adatkezeles.adat_mentes(adat)
                print('\n[Információ]: Üzenet sikeresen elküldve!')
            
            elif valasztas == '3':
                break
            else:
                print('\n[Hiba]: Érvénytelen választás!')

class Bejegyzesek:
    """ A nyilvános posztok/bejegyzések kezelésére szolgáló osztály. """
    def __init__(self, adatkezeles, jelenlegi_felhasznalo):
        self.adatkezeles = adatkezeles
        self.jelenlegi_felhasznalo = jelenlegi_felhasznalo

    def execute(self):
        while True:
            adat = self.adatkezeles.adat_beolvas()

            if 'posts' not in adat:
                adat['posts'] = []
                self.adatkezeles.adat_mentes(adat)

            print(f'\n==========[BEJEGYZÉSEK ({self.jelenlegi_felhasznalo})]==========')
            print('1. Összes bejegyzés megtekintése')
            print('2. Új bejegyzés írása')
            print('3. Vissza a főmenübe')

            valasztas = input('\nKérem válasszon -> ').strip()

            if valasztas == '1':
                print(f'\n==========[HÍRFOLYAM - ÖSSZES BEJEGYZÉS]==========')
                adat = self.adatkezeles.adat_beolvas()
                bejegyzesek = adat.get('posts', [])

                if not bejegyzesek:
                    print('\n[Információ]: Még nincsenek bejegyzések a rendszerben.')
                    continue

                for index, poszt in enumerate(bejegyzesek):
                    szerzo_nev = adat['user'].get(poszt['szerzo'], {}).get('teljes_nev', poszt['szerzo'])
                    like_db = len(poszt['likeok'])
                    likeolta_e = ' (Ön már like-olta ezt a bejegyzést)' if self.jelenlegi_felhasznalo in poszt['likeok'] else ''

                    print(f'\n-----({index+1}. BEJEGYZÉS)-----')
                    print(f"Létrehozó -> {szerzo_nev} ({poszt['szerzo']})")
                    print(f"Szöveg -> {poszt['szoveg']}")
                    print(f'Like-ok -> {like_db} db{likeolta_e}')

                    if not poszt['valaszok']:
                        print('\n[Információ]: Még nincsenek válaszok.')
                    else:
                        print('\n-----[VÁLASZOK]-----')
                        for valasz in poszt['valaszok']:
                            valaszolo_nev = adat['user'].get(valasz['szerzo'], {}).get('teljes_nev', valasz['szerzo'])
                            print(f"\n-> {valaszolo_nev} ({valasz['szerzo']}): {valasz['szoveg']}")

                while True:
                    print('\n=====[Műveletek]=====')
                    print('1. Bejegyzés like-olása / like visszavonása')
                    print('2. Válasz írása egy bejegyzésre')
                    print('3. Vissza a bejegyzésekhez')

                    muvelet = input('\nKérem válasszon -> ').strip()

                    if muvelet == '1':
                        sorszam = input('Adja meg a bejegyzés sorszámát -> ').strip()
                        if sorszam.isdecimal() and 1 <= int(sorszam) <= len(bejegyzesek):
                            kivalasztott = bejegyzesek[int(sorszam) - 1]
                            if self.jelenlegi_felhasznalo in kivalasztott['likeok']:
                                kivalasztott['likeok'].remove(self.jelenlegi_felhasznalo)
                                print('\n[Információ]: Like sikeresen visszavonva.')
                            else:
                                kivalasztott['likeok'].append(self.jelenlegi_felhasznalo)
                                ertesit(adat, kivalasztott['szerzo'], self.jelenlegi_felhasznalo,
                                        f"kedvelte a bejegyzését: \"{rovidit(kivalasztott['szoveg'])}\"")
                                print('\n[Információ]: Bejegyzés sikeresen like-olva.')
                            self.adatkezeles.adat_mentes(adat)
                        else:
                            print('\n[Hiba]: Érvénytelen sorszám!')

                    elif muvelet == '2':
                        sorszam = input('Adja meg a bejegyzés sorszámát, amire válaszolni szeretne -> ').strip()
                        if sorszam.isdecimal() and 1 <= int(sorszam) <= len(bejegyzesek):
                            valasz_szoveg = input('Írja be a válaszát -> ').strip()
                            if not valasz_szoveg:
                                print('\n[Figyelmeztetés]: A válasz nem lehet üres!')
                            else:
                                poszt = bejegyzesek[int(sorszam) - 1]
                                poszt['valaszok'].append({
                                    'szerzo': self.jelenlegi_felhasznalo,
                                    'szoveg': valasz_szoveg
                                })
                                reszlet = rovidit(poszt['szoveg'])
                                ertesit(adat, poszt['szerzo'], self.jelenlegi_felhasznalo,
                                        f'válaszolt a bejegyzésére: "{reszlet}"')
                                # A korábbi hozzászólók is értesítést kapnak
                                hozzaszolok = {valasz['szerzo'] for valasz in poszt['valaszok']}
                                for hozzaszolo in hozzaszolok - {poszt['szerzo']}:
                                    ertesit(adat, hozzaszolo, self.jelenlegi_felhasznalo,
                                            f'is hozzászólt ehhez a bejegyzéshez: "{reszlet}"')
                                self.adatkezeles.adat_mentes(adat)
                                print('\n[Információ]: Válasz sikeresen elküldve.')
                        else:
                            print('\n[Hiba]: Érvénytelen sorszám!')

                    elif muvelet == '3':
                        break
                    else:
                        print('\n[Hiba]: Érvénytelen választás!')

            elif valasztas == '2':
                print('\n==========[ÚJ BEJEGYZÉS]==========')
                szoveg = input('\nÍrja be a bejegyzés szövegét -> ').strip()

                if not szoveg:
                    print('\n[Figyelmeztetés]: A bejegyzés nem lehet üres!')
                    continue

                uj_poszt = {
                    'szerzo': self.jelenlegi_felhasznalo,
                    'szoveg': szoveg,
                    'likeok': [],
                    'valaszok': []
                }

                adat['posts'].append(uj_poszt)
                # Az új bejegyzésről a szerző ismerősei kapnak értesítést
                for barat in adat['user'][self.jelenlegi_felhasznalo]['baratok']:
                    ertesit(adat, barat, self.jelenlegi_felhasznalo,
                            f'új bejegyzést tett közzé: "{rovidit(szoveg)}"')
                self.adatkezeles.adat_mentes(adat)
                print('\n[Információ]: Bejegyzés sikeresen közzétéve.')

            elif valasztas == '3':
                break

            else:
                print('\n[Hiba]: Érvénytelen választás!')