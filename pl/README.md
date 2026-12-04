[English version](../en/README.md)

# XR Living Lab – Otwarte doświadczenia VR

Otwarte prototypy badawcze i dydaktyczne wykorzystujące sztukę i rzeczywistość wirtualną do wspierania dobrostanu psychicznego. XR Living Lab, Instytut Psychologii Polskiej Akademii Nauk (IP PAN).

## Jak zacząć

1. Zainstaluj [WorldViz Vizard 8.3.1](https://www.worldviz.com/vizard) na Windows. Uruchamiaj skrypty w Vizardzie, nie w zwykłym Pythonie.
2. Utwórz fork na swoim koncie GitHub i sklonuj go (np. przez GitHub Desktop). Do samego testowania możesz pobrać ZIP.
3. Otwórz skrypt przykładu w edytorze Vizarda, naciśnij F5 i wybierz tryb Desktop lub VR.
4. Wybierz punkt wyjścia:

| Przykład | Zastosowanie |
|---|---|
| [Minimalny szablon](../template/pl/README.md) | Pusta scena z punktami orientacyjnymi i opcjonalnymi markerami BIOPAC |
| [Portal sztuki](../examples/art_portal/pl/README.md) | Galeria i efekty percepcyjne |
| [Liście na strumieniu](../examples/leaves_on_stream/pl/README.md) | Pięciominutowe ćwiczenie uważności i defuzji poznawczej |

5. Skopiuj wybrany przykład lub szablon do własnego katalogu w [experiences/students/](../experiences/students/pl/README.md). Zmień nazwę skryptu uruchomieniowego na `main.py` i zapoznaj się z [zasadami współpracy](CONTRIBUTING.md).

Co tydzień przesyłaj postęp do swojej gałęzi i aktualizuj jeden roboczy Pull Request. Zobacz [plan czterech zajęć](../docs/pl/student_workflow.md).

[Katalog pomysłów na środowiska realistyczne i wykraczające poza realizm](../docs/pl/environment_ideas.md)

## Dokumentacja

- [Instalacja, OpenXR i testowanie](../docs/pl/vizard_resources.md)
- [BIOPAC i protokół konkursu Wellbeing Challenge](../docs/pl/biopac_protocol.md)
- [Wzór dokumentacji doświadczenia](../docs/pl/experience_readme_template.md)
- [Wzór rejestru licencji zasobów](../docs/pl/assets_license_template.md)
- [Przegląd repozytorium](../docs/pl/repository_audit.md)

Wszystkie trzy punkty wyjścia mają zaimplementowany tryb desktop i OpenXR. Prowadzący potwierdził działanie VR przez Quest Link 4 grudnia 2026 r.; pozostałe testy sprzętowe oczekują na wykonanie. Quest działa w trybie PC VR przez Link lub Air Link, a nie jako samodzielna aplikacja APK.

## Licencjonowanie

Kod jest objęty licencją GPL-3.0 (zob. [LICENSE](../LICENSE)). Przed dystrybucją sprawdź zgodność z odrębnie licencjonowanym środowiskiem Vizard, w tym ewentualną konieczność wyjątku dotyczącego łączenia. Autorzy zachowują prawa autorskie; publikacja wymaga ich świadomej zgody. Zasoby zewnętrzne mają odrębne licencje i wymagają prawa do redystrybucji. Nie publikuj danych uczestników, kluczy licencyjnych ani zastrzeżonych plików SDK.

Są to prototypy badawcze, a nie zwalidowane interwencje kliniczne.

Projekt finansowany ze środków budżetu państwa, przyznanych przez Ministra Nauki i Szkolnictwa Wyższego w ramach Programu „Nauka dla Rozwoju Społeczeństwa”.
