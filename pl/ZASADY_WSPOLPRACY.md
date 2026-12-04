[Wersja angielska](../en/CONTRIBUTING.md)

# Projekty indywidualne studentów

1. Utwórz fork repozytorium na swoim osobistym koncie GitHub, sklonuj go i utwórz gałąź projektu.
2. Utwórz dokładnie jeden własny katalog: `experiences/students/<login-github>` (login małymi literami, zgodny z kontem GitHub; `pl` i `en` są zastrzeżone dla dokumentacji, w razie kolizji skontaktuj się z prowadzącym). Skopiuj do niego [szablon](../template/pl/INSTRUKCJA.md) lub [przykład](INSTRUKCJA.md#jak-zacząć). Nie zmieniaj plików poza swoim katalogiem.
3. Zmień nazwę skryptu uruchomieniowego na `main.py`. Dodaj osobne pliki `pl/INSTRUKCJA.md`, `en/README.md`, `pl/LICENCJE_ZASOBOW.md` i `en/ASSETS_LICENSE.md` oraz legalnie pozyskane zasoby. Korzystaj ze [wzoru dokumentacji](../docs/pl/wzor_dokumentacji_doswiadczenia.md) i [rejestru zasobów](../docs/pl/wzor_rejestru_licencji_zasobow.md).
4. Otwórz jeden roboczy Pull Request (Draft) ze swojej gałęzi w forku do gałęzi main głównego repozytorium. W zakładce Files changed sprawdź, czy wszystkie zmiany, również ścieżki źródłowe przenoszonych plików, dotyczą wyłącznie Twojego katalogu. Pull Request kieruje się do gałęzi, nie do folderu.
5. Co tydzień wykonaj commit i push postępu do tej samej gałęzi. Zaktualizuj ten sam Pull Request krótkim opisem zmian, testów i kolejnych kroków. W razie potrzeby synchronizuj fork bez edycji wspólnych plików.
6. Stwórz około pięciominutowe doświadczenie wykorzystujące sztukę. Zapewnij desktop bez gogli, wybór PC VR przy starcie, ścieżki względne, bezpieczne przerwanie i restart oraz opcjonalne markery. BIOPAC nie może być wymagany.
7. Zrealizuj [plan czterech zajęć](../docs/pl/plan_zajec.md) i [testy akceptacyjne](../docs/pl/konfiguracja_i_testowanie_vizarda.md). Po końcowym teście oznacz Pull Request jako Ready for review.
8. Kontrola techniczna sprawdza ścieżki zmian i integralność repozytorium. Prowadzący ocenia działające doświadczenie, projekt psychologiczny i dokumentację oraz decyduje o scaleniu. Nie scalaj własnego zgłoszenia. Zaliczenie kontroli ścieżek nie oznacza potwierdzenia działania ani skuteczności klinicznej.

## Autorzy i prawa

Autorzy zachowują prawa autorskie. Publikacja wymaga świadomej zgody wszystkich autorów i uprawnienia do udzielenia licencji GPL-3.0 na kod. W razie potrzeby uzgodnij z prowadzącym niepubliczną ścieżkę zaliczenia.

Własne materiały artystyczne można udostępniać na CC BY-SA 4.0, a dokumentację na CC BY 4.0, po wyraźnym oznaczeniu. Zasoby osób trzecich wymagają prawa do redystrybucji. Nie publikuj danych identyfikujących uczestników, zastrzeżonych plików SDK ani kluczy licencyjnych. Przed publikacją sprawdź zgodność z licencją Vizarda.
