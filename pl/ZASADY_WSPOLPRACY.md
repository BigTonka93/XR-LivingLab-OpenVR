[Wersja angielska](../en/CONTRIBUTING.md)

# Projekty indywidualne studentów

1. Przed utworzeniem publicznego forka zapoznaj się z zasadami publikacji poniżej. Utwórz fork repozytorium na swoim osobistym koncie GitHub, sklonuj go i utwórz gałąź projektu.
2. Utwórz dokładnie jeden własny katalog: `experiences/students/<login-github>` (login małymi literami, zgodny z kontem GitHub; `pl` i `en` są zastrzeżone dla dokumentacji, w razie kolizji skontaktuj się z prowadzącym). Skopiuj do niego [szablon](../template/pl/INSTRUKCJA.md) lub [przykład](INSTRUKCJA.md#jak-zacząć). Kopiuj zawartość wybranego katalogu, nie dodatkowy katalog nadrzędny. Nie zmieniaj plików poza swoim katalogiem.
3. Zmień nazwę skryptu uruchomieniowego na `main.py`. Dodaj osobne pliki `pl/INSTRUKCJA.md`, `en/README.md`, `pl/LICENCJE_ZASOBOW.md` i `en/ASSETS_LICENSE.md` oraz legalnie pozyskane zasoby. Korzystaj ze [wzoru dokumentacji](../docs/pl/wzor_dokumentacji_doswiadczenia.md) i [rejestru zasobów](../docs/pl/wzor_rejestru_licencji_zasobow.md).
4. Otwórz jeden roboczy Pull Request (Draft) ze swojej gałęzi w forku do gałęzi main głównego repozytorium. W zakładce Files changed sprawdź, czy wszystkie zmiany, również ścieżki źródłowe przenoszonych plików, dotyczą wyłącznie Twojego katalogu. Pull Request kieruje się do gałęzi, nie do folderu.
5. Co tydzień wykonaj commit i push postępu do tej samej gałęzi. Zaktualizuj ten sam Pull Request krótkim opisem zmian, testów i kolejnych kroków. W razie potrzeby synchronizuj fork bez edycji wspólnych plików.
6. Stwórz około pięciominutowe doświadczenie wykorzystujące sztukę. Zapewnij desktop bez gogli, wybór PC VR przy starcie, ścieżki względne, bezpieczne przerwanie i restart oraz programową obsługę markerów START, END, ABORT i zdarzeń istotnych dla hipotezy. Tryb OFF musi działać bez sprzętu; podłączenie i pomiary BIOPAC są opcjonalne.
7. Zrealizuj [plan czterech zajęć](../docs/pl/plan_zajec.md) i [testy akceptacyjne](../docs/pl/konfiguracja_i_testowanie_vizarda.md). Po końcowym teście oznacz Pull Request jako Ready for review.
8. Kontrola techniczna sprawdza ścieżki zmian i integralność repozytorium. Prowadzący ocenia działające doświadczenie, projekt psychologiczny i dokumentację oraz decyduje o scaleniu. Nie scalaj własnego zgłoszenia. Zaliczenie kontroli ścieżek nie oznacza potwierdzenia działania ani skuteczności klinicznej.

## Autorzy i prawa

Udostępnienie własnego wkładu na wolnej licencji GPL-3.0 nie oznacza przeniesienia praw autorskich na XR Living Lab, Instytut Psychologii PAN ani innych użytkowników. Zachowujesz przysługujące Ci prawa autorskie, w tym niezbywalne prawo do autorstwa i wyboru sposobu oznaczenia utworu (art. 16 [ustawy o prawie autorskim i prawach pokrewnych](https://eli.gov.pl/eli/DU/2025/24/ogl)).

Inni mogą korzystać z kodu, modyfikować go i rozpowszechniać, również komercyjnie, na warunkach [GPL-3.0](https://www.gnu.org/licenses/gpl-3.0.html). Przy rozpowszechnianiu muszą zachować wymagane informacje o prawach autorskich i licencji; rozpowszechniane wersje zmodyfikowane muszą zawierać oznaczenie zmian i ich datę oraz pozostawać na GPL-3.0 w zakresie wymaganym przez licencję. Nie wolno przypisywać sobie autorstwa cudzego wkładu. Zalecamy również cytowanie projektu i podanie odsyłacza do oryginału; preferowany format cytowania nie jest dodatkowym warunkiem GPL.

Możesz prezentować własny wkład w portfolio i CV oraz rozwijać go po zakończeniu zajęć, z poszanowaniem praw innych autorów i licencji wykorzystanych materiałów. Udzielone wcześniej uprawnienia na GPL-3.0 pozostają w mocy zgodnie z jej warunkami.

W obu wersjach dokumentacji projektu podaj autora lub autorów (nazwisko, pseudonim albo wybrane oznaczenie respektujące anonimowość), rok, tytuł, licencję, adres oryginału i preferowany sposób cytowania. W kodzie własnego autorstwa umieść informację o prawach autorskich i licencji; zachowaj istniejące oznaczenia cudzych wkładów. Skorzystaj z [wzoru nagłówka i instrukcji kopiowania dokumentacji](../docs/pl/wzor_dokumentacji_doswiadczenia.md).

Publiczny fork, push do publicznego forka i otwarcie Pull Requesta (także Draft) mogą ujawnić pliki i metadane commitów przed scaleniem. Przed pierwszym publicznym pushem uzyskaj świadomą zgodę wszystkich autorów i upewnij się, że masz prawo udzielić licencji GPL-3.0 na kod. Jeżeli nie chcesz publikować projektu lub danych autora, uzgodnij z prowadzącym niepubliczną ścieżkę zaliczenia przed umieszczeniem jakichkolwiek własnych materiałów w publicznym forku. Możesz skonfigurować adres noreply GitHub w metadanych commitów; sam pseudonim w dokumentacji nie gwarantuje anonimowości.

Własne materiały artystyczne można udostępniać na CC BY-SA 4.0, a dokumentację na CC BY 4.0, po wyraźnym oznaczeniu. Zasoby osób trzecich wymagają prawa do redystrybucji. Nie publikuj danych identyfikujących uczestników, zastrzeżonych plików SDK ani kluczy licencyjnych. Przed publikacją sprawdź zgodność z licencją Vizarda.
