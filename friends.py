import random
from notifications import ertesit

class Kereses:

    def __init__(self, adatkezeles, jelenlegi_felhasznalo):
        self.adatkezeles = adatkezeles
        self.jelenlegi_felhasznalo = jelenlegi_felhasznalo

    def execute(self):
        while True:
            print('\n=====[KERESÉS]=====')
            print('1. Név szerint')
            print('2. Iskola szerint')
            print('3. Lakhely szerint')
            print('4. Vissza a főmenübe')

            valasztas = input('\nKérem válasszon -> ').strip()
            adat = self.adatkezeles.adat_beolvas()

            if valasztas == '4':
                break
            elif valasztas not in ('1', '2', '3'):
                print('\n[Hiba]: Érvénytelen választás!')
                continue
            else:
                kifejezes = input('\nAdja meg a keresési kifejezést -> ').strip().lower()
                if not kifejezes:
                    print('\n[Figyelmeztetés]: A kifejezés nem lehet üres!')
                    continue
                else:

                    talalatok = []

                    for felhasznalonev, adatok in adat['user'].items():
                        if felhasznalonev == self.jelenlegi_felhasznalo:
                            continue
                        if valasztas == '1' and kifejezes in adatok['teljes_nev'].lower():
                            talalatok.append((felhasznalonev, adatok))
                        elif valasztas == '2' and kifejezes in adatok['iskola'].lower():
                            talalatok.append((felhasznalonev, adatok))
                        elif valasztas == '3' and kifejezes in adatok['lakhely'].lower():
                            talalatok.append((felhasznalonev, adatok))


                    if not talalatok:
                        print('\n[Figyelmeztetés]: Nincs találat!')
                    else:
                        print('\n=====[TALÁLATOK]=====')
                        for felhasznalonev, adatok in talalatok:
                            print(f"\n-> Felhasználónév: {felhasznalonev}\n-> Teljes név: {adatok['teljes_nev']}")

class IsmerosokKezelese:
    """ Az ismerősök kezeléséért felelős osztály """
    def __init__(self, adatkezeles, jelenlegi_felhasznalo):
        self.adatkezeles = adatkezeles
        self.jelenlegi_felhasznalo = jelenlegi_felhasznalo

    def execute(self):
        while True:
            adat = self.adatkezeles.adat_beolvas()
            felhasznalo_info = adat['user'][self.jelenlegi_felhasznalo]

            print(f'\n=====[ISMERŐSÖK ({self.jelenlegi_felhasznalo})]=====')
            print('1. Jelenlegi ismerősök listája')
            print('2. Bejövő ismerős kérelmek')
            print('3. Ismerős jelölése')
            print('4. Ismerős törlése')
            print('5. Vissza a főmenübe')

            valasztas = input('\nKérem válasszon -> ').strip()

            if valasztas == '1':
                print('\n=====[ISMERŐSÖK]=====')
                if not felhasznalo_info['baratok']:
                    print('-> Még nincsenek ismerősei.')
                else:
                    for barat in felhasznalo_info['baratok']:
                        print(f"-> {barat} ({adat['user'][barat]['teljes_nev']})")

            elif valasztas == '2':
                print('\n=====[BEJÖVŐ ISMERŐS KÉRELMEK]=====')
                if not felhasznalo_info['baratjeloles']:
                    print('-> Nincs új kérelem')
                else:
                    for index, kerelem in enumerate(felhasznalo_info['baratjeloles']):
                        print(f"{index+1}. {adat['user'][kerelem]['teljes_nev']} ({kerelem}) szeretne a barátja lenni.")

                    kerelmezo = input('\nAdja meg a kezelendő felhasználónevet (vagy hagyja üresen) -> ').strip()

                    if not kerelmezo:
                        continue
                    if kerelmezo not in felhasznalo_info['baratjeloles']:
                        print('\n[Figyelmeztetés]: Nincs ilyen nevű kérelem!')
                        continue

                    print('1. Elfogadás')
                    print('2. Elutasítás')
                    print('3. Mégse')
                    dontes = input('\nKérem válasszon -> ').strip()

                    if dontes == '1':
                        felhasznalo_info['baratjeloles'].remove(kerelmezo)
                        felhasznalo_info['baratok'].append(kerelmezo)
                        adat['user'][kerelmezo]['baratok'].append(self.jelenlegi_felhasznalo)
                        if self.jelenlegi_felhasznalo in adat['user'][kerelmezo]['baratjeloles']:
                            adat['user'][kerelmezo]['baratjeloles'].remove(self.jelenlegi_felhasznalo)
                        ertesit(adat, kerelmezo, self.jelenlegi_felhasznalo, 'elfogadta az ismerős jelölését.')
                        self.adatkezeles.adat_mentes(adat)
                        print(f'\n[Információ]: Mostantól {kerelmezo} az ismerőse!')
                    elif dontes == '2':
                        felhasznalo_info['baratjeloles'].remove(kerelmezo)
                        ertesit(adat, kerelmezo, self.jelenlegi_felhasznalo, 'elutasította az ismerős jelölését.')
                        self.adatkezeles.adat_mentes(adat)
                        print(f'\n[Információ]: {kerelmezo} kérelmét elutasította.')
                    elif dontes != '3':
                        print('\n[Hiba]: Érvénytelen választás!')

            elif valasztas == '3':
                celpont = input('\nAdja meg annak a felhasználónak a nevét akit ismerősnek jelölne -> ').strip()
                if celpont not in adat['user']:
                    print('\n[Figyelmeztetés]: Nincs ilyen felhasználó.')
                elif celpont == self.jelenlegi_felhasznalo:
                    print('\n[Figyelmeztetés]: Önmagát nem jelölheti be.')
                elif celpont in felhasznalo_info['baratok']:
                    print(f'\n[Információ]: Már ismerősök {celpont} felhasználóval.')
                elif celpont in felhasznalo_info['baratjeloles']:
                    print(f'\n[Információ]: {celpont} már bejelölte Önt, fogadja el a 2. menüpontban.')
                elif self.jelenlegi_felhasznalo in adat['user'][celpont]['baratjeloles']:
                    print(f'\n[Információ]: {celpont} felhasználónak már küldött ismerős jelölést.')
                else:
                    adat['user'][celpont]['baratjeloles'].append(self.jelenlegi_felhasznalo)
                    ertesit(adat, celpont, self.jelenlegi_felhasznalo, 'ismerősnek jelölte Önt.')
                    self.adatkezeles.adat_mentes(adat)
                    print('\n[Információ]: Ismerős kérelem sikeresen elküldve!')

            elif valasztas == '4':
                print('\n=====[ISMERŐS TÖRLÉSE]=====')
                if not felhasznalo_info['baratok']:
                    print('-> Még nincsenek ismerősei.')
                    continue

                for barat in felhasznalo_info['baratok']:
                    print(f"-> {barat} ({adat['user'][barat]['teljes_nev']})")

                torlendo = input('\nAdja meg a törlendő felhasználónevet (vagy hagyja üresen) -> ').strip()
                if not torlendo:
                    continue
                if torlendo not in felhasznalo_info['baratok']:
                    print('\n[Figyelmeztetés]: Nincs ilyen nevű ismerőse!')
                    continue

                megerosites = input(f'Biztosan törli {torlendo} felhasználót? (i/n) -> ').strip().lower()
                if megerosites != 'i':
                    print('\n[Információ]: A törlés megszakítva.')
                    continue

                felhasznalo_info['baratok'].remove(torlendo)
                if self.jelenlegi_felhasznalo in adat['user'][torlendo]['baratok']:
                    adat['user'][torlendo]['baratok'].remove(self.jelenlegi_felhasznalo)

                ertesit(adat, torlendo, self.jelenlegi_felhasznalo, 'törölte Önt az ismerősei közül.')
                self.adatkezeles.adat_mentes(adat)
                print(f'\n[Információ]: {torlendo} törölve az ismerősei közül.')

            elif valasztas == '5':
                break
            else:
                print('\n[Hiba]: Érvénytelen választás!')

class IsmerosAjanlo:
    """ Az ismerősök ajánlásáért felelős osztály. """
    
    def __init__(self, adatkezeles, jelenlegi_felhasznalo):
        self.adatkezeles = adatkezeles
        self.jelenlegi_felhasznalo = jelenlegi_felhasznalo

    def egyezik(self, egyik, masik):
        """ Igaz, ha a két szöveg nem üres és (kis- és nagybetűtől függetlenül) azonos. """
        return bool(egyik.strip()) and egyik.strip().lower() == masik.strip().lower()

    def ajanlasok_keszitese(self, adat):
        """ Pontszám szerint csökkenő sorrendben adja vissza az ajánlható felhasználókat. """
        sajat = adat['user'][self.jelenlegi_felhasznalo]
        sajat_baratok = set(sajat['baratok'])
        ajanlasok = []

        for felhasznalonev, adatok in adat['user'].items():
            # Kimarad: saját maga, a meglévő ismerősök és a függőben lévő kérelmek
            if (felhasznalonev == self.jelenlegi_felhasznalo
                    or felhasznalonev in sajat_baratok
                    or felhasznalonev in sajat['baratjeloles']
                    or self.jelenlegi_felhasznalo in adatok['baratjeloles']):
                continue

            pontszam = 0
            indokok = []

            kozos = sorted(sajat_baratok & set(adatok['baratok']))
            if kozos:
                pontszam += 3 * len(kozos)
                nevek = ', '.join(adat['user'][barat]['teljes_nev'] for barat in kozos)
                indokok.append(f'{len(kozos)} közös ismerős ({nevek})')

            if self.egyezik(sajat['iskola'], adatok['iskola']):
                pontszam += 2
                indokok.append('közös iskola')

            if self.egyezik(sajat['lakhely'], adatok['lakhely']):
                pontszam += 1
                indokok.append('közös lakhely')

            if pontszam > 0:
                ajanlasok.append((pontszam, felhasznalonev, indokok))

        # Keverés a rendezés előtt: azonos pontszámnál véletlenszerű a sorrend
        random.shuffle(ajanlasok)
        ajanlasok.sort(key=lambda ajanlas: ajanlas[0], reverse=True)
        return ajanlasok

    def execute(self):
        print('\n=====[ISMERŐS AJÁNLÓ]=====')
        adat = self.adatkezeles.adat_beolvas()
        ajanlasok = self.ajanlasok_keszitese(adat)[:5]

        if not ajanlasok:
            print('[Információ]: Jelenleg nincs olyan felhasználó, akit ismerhet!')
            return

        print(f'Íme {len(ajanlasok)} felhasználó, akit ismerhet:')
        for pontszam, ajanlott, indokok in ajanlasok:
            felhasznalo_adat = adat['user'][ajanlott]
            print(
                f'\n-> Felhasználónév: {ajanlott} | Név: {felhasznalo_adat["teljes_nev"]}'
                f'\nIskola: {felhasznalo_adat["iskola"]} | Lakóhely: {felhasznalo_adat["lakhely"]}'
                f'\nAjánlás oka: {"; ".join(indokok)}'
            )