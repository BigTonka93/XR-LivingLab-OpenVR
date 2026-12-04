# XR Living Lab – Open VR Experiences / Otwarte doświadczenia VR

Open-source research and teaching prototypes for psychological well-being using art and VR, XR Living Lab IP PAS.  
Otwarte prototypy badawcze i dydaktyczne wykorzystujące sztukę i VR dla dobrostanu psychicznego, XR Living Lab IP PAN.

## Start here / Rozpocznij tutaj

1. Install WorldViz Vizard 8.3.1 on Windows from [WorldViz](https://www.worldviz.com/vizard); do not use ordinary Python to run Vizard scripts. / Zainstaluj WorldViz Vizard 8.3.1 na Windows; skryptów nie uruchamiaj zwykłym Pythonem.
2. Clone or download this repository (Code → Download ZIP); extract the entire folder. / Sklonuj lub pobierz repozytorium (Code → Download ZIP); rozpakuj cały folder.
3. Open an example script in the Vizard IDE and press F5. Select Desktop or VR. / Otwórz skrypt przykładu w IDE Vizarda, naciśnij F5 i wybierz Desktop lub VR.
4. Choose a starting point / Wybierz punkt wyjścia:

| Example / Przykład | Use / Zastosowanie |
|---|---|
| [Minimal starter / Minimalny szablon](template/README.md) | Empty scene, landmarks, optional BIOPAC / Pusta scena, punkty orientacyjne, opcjonalny BIOPAC |
| [Art Portal](examples/art_portal/README.md) | Gallery and visual effects / Galeria i efekty percepcyjne |
| [Leaves on a stream / Liście na strumieniu](examples/leaves_on_stream/README.md) | Five-minute mindfulness/defusion / Pięć minut uważności i defuzji |

5. Copy the chosen example or starter to your own folder under [experiences/](experiences/README.md). Rename the executable to main.py; follow [contribution rules / zasady współpracy](CONTRIBUTING.md). / Skopiuj wybrany przykład lub szablon do własnego katalogu; zmień nazwę skryptu na main.py i przestrzegaj zasad współpracy.

## Documentation / Dokumentacja

- [Installation, OpenXR and testing / Instalacja, OpenXR i testowanie](docs/vizard_resources.md)
- [BIOPAC and challenge protocol / BIOPAC i protokół konkursu](docs/biopac_protocol.md)
- [Experience README template / Wzór opisu](docs/experience_readme_template.md)
- [Asset licensing / Licencje zasobów](docs/assets_license_template.md)
- [Current audit / Aktualny przegląd](docs/repository_audit.md)

All three starting points have desktop and OpenXR code paths; hardware execution is not yet verified after these changes. Quest uses PC VR (Link/Air Link), not an APK. / Wszystkie trzy punkty wyjścia mają kod trybu desktop i OpenXR; uruchomienie na sprzęcie po zmianach nie zostało jeszcze zweryfikowane. Quest działa jako PC VR (Link/Air Link), nie APK.

## Licensing / Licencjonowanie

Code: GPL-3.0 (LICENSE); confirm compatibility with the separately licensed proprietary Vizard runtime before redistribution, including any needed linking exception. Authors retain copyright; publication requires their agreement. Assets have separate licenses. No participant data, keys or proprietary SDK files. / Kod: GPL-3.0 (LICENSE); przed dystrybucją sprawdź zgodność z odrębnie licencjonowanym środowiskiem Vizard, w tym ewentualny wyjątek dotyczący łączenia. Autorzy zachowują prawa; publikacja wymaga zgody. Zasoby mają odrębne licencje. Nie publikuj danych uczestników, kluczy ani plików SDK.

Research prototypes, not clinically validated interventions. / Prototypy badawcze, nie zwalidowane interwencje kliniczne.

Projekt finansowany ze środków budżetu państwa, przyznanych przez Ministra Nauki i Szkolnictwa Wyższego w ramach Programu „Nauka dla Rozwoju Społeczeństwa”.
