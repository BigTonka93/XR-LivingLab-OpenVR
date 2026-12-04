[English version](README.md)

# XR Living Lab – Otwarte doświadczenia VR

Otwarte prototypy badawcze i dydaktyczne wykorzystujące sztukę i rzeczywistość wirtualną do wspierania dobrostanu psychicznego. XR Living Lab, Instytut Psychologii Polskiej Akademii Nauk (IP PAN).

## Jak zacząć

1. Zainstaluj [WorldViz Vizard 8.3.1](https://www.worldviz.com/vizard) na Windows. Uruchamiaj skrypty w Vizardzie, nie w zwykłym Pythonie.
2. Sklonuj repozytorium lub wybierz **Code → Download ZIP** i rozpakuj cały katalog.
3. Otwórz skrypt przykładu w edytorze Vizarda, naciśnij F5 i wybierz tryb Desktop lub VR.
4. Wybierz punkt wyjścia:

| Przykład | Zastosowanie |
|---|---|
| [Minimalny szablon](template/README.pl.md) | Pusta scena z punktami orientacyjnymi i opcjonalnymi markerami BIOPAC |
| [Portal sztuki](examples/art_portal/README.pl.md) | Galeria i efekty percepcyjne |
| [Liście na strumieniu](examples/leaves_on_stream/README.pl.md) | Pięciominutowe ćwiczenie uważności i defuzji poznawczej |

5. Utwórz fork repozytorium i skopiuj wybrany przykład lub szablon do własnego katalogu w [experiences/students/](experiences/students/README.pl.md). Zmień nazwę skryptu uruchomieniowego na `main.py` i zapoznaj się z [zasadami współpracy](CONTRIBUTING.pl.md).

Co tydzień przesyłaj postęp do swojej gałęzi i aktualizuj jeden roboczy Pull Request. Zobacz [plan czterech zajęć](docs/student_workflow.pl.md).

[Katalog pomysłów na środowiska realistyczne i wykraczające poza realizm](docs/environment_ideas.pl.md)

## Dokumentacja

- [Instalacja, OpenXR i testowanie](docs/vizard_resources.pl.md)
- [BIOPAC i protokół konkursu Wellbeing Challenge](docs/biopac_protocol.pl.md)
- [Wzór dokumentacji doświadczenia](docs/experience_readme_template.pl.md)
- [Wzór rejestru licencji zasobów](docs/assets_license_template.pl.md)
- [Przegląd repozytorium](docs/repository_audit.pl.md)

Wszystkie trzy punkty wyjścia mają zaimplementowany tryb desktop i OpenXR. Prowadzący potwierdził działanie VR przez Quest Link 4 grudnia 2026 r.; pozostałe testy sprzętowe oczekują na wykonanie. Quest działa w trybie PC VR przez Link lub Air Link, a nie jako samodzielna aplikacja APK.

## Licencjonowanie

Kod jest objęty licencją GPL-3.0 (zob. [LICENSE](LICENSE)). Przed dystrybucją sprawdź zgodność z odrębnie licencjonowanym środowiskiem Vizard, w tym ewentualną konieczność wyjątku dotyczącego łączenia. Autorzy zachowują prawa autorskie; publikacja wymaga ich świadomej zgody. Zasoby zewnętrzne mają odrębne licencje i wymagają prawa do redystrybucji. Nie publikuj danych uczestników, kluczy licencyjnych ani zastrzeżonych plików SDK.

Są to prototypy badawcze, a nie zwalidowane interwencje kliniczne.

Projekt finansowany ze środków budżetu państwa, przyznanych przez Ministra Nauki i Szkolnictwa Wyższego w ramach Programu „Nauka dla Rozwoju Społeczeństwa”.
