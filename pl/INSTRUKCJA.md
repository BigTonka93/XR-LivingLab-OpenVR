[Wersja angielska](../en/README.md)

# XR Living Lab – Otwarte doświadczenia VR

Otwarte prototypy badawcze i dydaktyczne wykorzystujące sztukę i rzeczywistość wirtualną do wspierania dobrostanu psychicznego. XR Living Lab, Instytut Psychologii Polskiej Akademii Nauk (IP PAN).

## Jak zacząć

1. Zainstaluj [WorldViz Vizard 8.3.1](https://www.worldviz.com/vizard) na Windows. Uruchamiaj skrypty w Vizardzie, nie w zwykłym Pythonie.
2. Utwórz fork na swoim koncie GitHub i sklonuj go (np. przez GitHub Desktop). Do samego testowania możesz pobrać ZIP.
3. Otwórz skrypt przykładu w edytorze Vizarda, naciśnij F5 i wybierz tryb Desktop lub VR.
4. Wybierz punkt wyjścia:

| Przykład | Zastosowanie |
|---|---|
| [Minimalny szablon](../template/pl/INSTRUKCJA.md) | Pusta scena z punktami orientacyjnymi i opcjonalnymi markerami BIOPAC |
| [Portal sztuki](../examples/art_portal/pl/INSTRUKCJA.md) | Galeria i efekty percepcyjne |
| [Liście na strumieniu](../examples/leaves_on_stream/pl/INSTRUKCJA.md) | Pięciominutowe ćwiczenie uważności i defuzji poznawczej |

5. Skopiuj wybrany przykład lub szablon do własnego katalogu w [experiences/students/](../experiences/students/pl/INSTRUKCJA.md). Zmień nazwę skryptu uruchomieniowego na `main.py` i zapoznaj się z [zasadami współpracy](ZASADY_WSPOLPRACY.md).

Co tydzień przesyłaj postęp do swojej gałęzi i aktualizuj jeden roboczy Pull Request. Zobacz [plan czterech zajęć](../docs/pl/plan_zajec.md).

[Katalog pomysłów na środowiska realistyczne i wykraczające poza realizm](../docs/pl/pomysly_na_srodowiska.md)

## Wymagania na kolejne etapy

- [Zajęcia 3 – wersja beta doświadczenia](../docs/pl/wymagania_zajecia_03.md)
- [Zajęcia 4 – gotowa aplikacja i ewaluacja](../docs/pl/wymagania_zajecia_04.md)
- [Etap 5 – końcowe przekazanie projektu (jeśli potrzebne)](../docs/pl/wymagania_etap_05.md)

## Dokumentacja

- [Instalacja, OpenXR i testowanie](../docs/pl/konfiguracja_i_testowanie_vizarda.md)
- [BIOPAC i protokół konkursu Wellbeing Challenge](../docs/pl/protokol_biopac.md)
- [Wzór dokumentacji doświadczenia](../docs/pl/wzor_dokumentacji_doswiadczenia.md)
- [Wzór rejestru licencji zasobów](../docs/pl/wzor_rejestru_licencji_zasobow.md)
- [Przegląd repozytorium](../docs/pl/przeglad_repozytorium.md)

Wszystkie trzy punkty wyjścia mają zaimplementowany tryb desktop i OpenXR. Prowadzący potwierdził działanie VR przez Quest Link 4 grudnia 2026 r.; pozostałe testy sprzętowe oczekują na wykonanie. Quest działa w trybie PC VR przez Link lub Air Link, a nie jako samodzielna aplikacja APK.

## Licencjonowanie

Kod jest objęty licencją GPL-3.0 (zob. [LICENSE](../LICENSE)). Przed dystrybucją sprawdź zgodność z odrębnie licencjonowanym środowiskiem Vizard, w tym ewentualną konieczność wyjątku dotyczącego łączenia. Autorzy zachowują prawa autorskie; publikacja wymaga ich świadomej zgody. Zasoby zewnętrzne mają odrębne licencje i wymagają prawa do redystrybucji. Nie publikuj danych uczestników, kluczy licencyjnych ani zastrzeżonych plików SDK.

Są to prototypy badawcze, a nie zwalidowane interwencje kliniczne.

Projekt finansowany ze środków budżetu państwa, przyznanych przez Ministra Nauki i Szkolnictwa Wyższego w ramach Programu „Nauka dla Rozwoju Społeczeństwa”.
