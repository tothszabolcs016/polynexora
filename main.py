import datamanager
import reglog
import friends
import messages
import notifications

class Program:
    def __init__(self):
        self.adatkezeles = datamanager.Adatkezeles()
        self.jelenlegi_felhasznalo = None

    def run(self):
        while True:
            if not self.jelenlegi_felhasznalo:
                print('\n=====[POLYNEXORA - FŐMENÜ]=====')
                print('1. Regisztráció')
                print('2. Bejelentkezés')
                print('3. Kilépés')

                valasztas = input('\nKérem válasszon -> ').strip()

                if valasztas == '1':
                    self.jelenlegi_felhasznalo = reglog.Regisztracio(self.adatkezeles).execute()
                elif valasztas == '2':
                    self.jelenlegi_felhasznalo = reglog.Bejelentkezes(self.adatkezeles).execute()
                elif valasztas == '3':
                    print('\nViszont látásra!')
                    break
                else:
                    print('\n[Hiba]: Érvénytelen választás!')
            else:
                adat = self.adatkezeles.adat_beolvas()
                uj_db = notifications.olvasatlan_db(adat, self.jelenlegi_felhasznalo)
                print(f'\n=====[POLYNEXORA - FŐOLDAL (Bejelentkezve: {self.jelenlegi_felhasznalo})]=====')
                print('1. Keresés')
                print('2. Ismerősök kezelése')
                print('3. Ismerős ajánló')
                print('4. Üzenetek')
                print('5. Bejegyzések')
                print(f'6. Értesítések ({uj_db} új)')
                print('7. Kijelentkezés')

                valasztas = input('\nKérem válasszon -> ').strip()

                if valasztas == '1':
                    friends.Kereses(self.adatkezeles, self.jelenlegi_felhasznalo).execute()
                elif valasztas == '2':
                    friends.IsmerosokKezelese(self.adatkezeles, self.jelenlegi_felhasznalo).execute()
                elif valasztas == '3':
                    friends.IsmerosAjanlo(self.adatkezeles, self.jelenlegi_felhasznalo).execute()
                elif valasztas == '4':
                    messages.Uzenetek(self.adatkezeles, self.jelenlegi_felhasznalo).execute()
                elif valasztas == '5':
                    messages.Bejegyzesek(self.adatkezeles, self.jelenlegi_felhasznalo).execute()
                elif valasztas == '6':
                    notifications.Ertesitesek(self.adatkezeles, self.jelenlegi_felhasznalo).execute()
                elif valasztas == '7':
                    self.jelenlegi_felhasznalo = None
                    print('\n[Információ]: Sikeres kijelentkezés!')
                else:
                    print('\n[Hiba]: Érvénytelen választás!')

if __name__ == '__main__':
    program = Program()
    try:
        program.run()
    except (KeyboardInterrupt, EOFError):
        print('\nViszont látásra!')