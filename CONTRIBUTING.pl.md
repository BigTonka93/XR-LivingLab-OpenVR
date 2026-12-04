[English version](CONTRIBUTING.md)

# Zasady współpracy

1. Utwórz fork repozytorium i osobną gałąź zespołu.
2. Skopiuj [Portal sztuki](examples/art_portal/README.pl.md), [Liście na strumieniu](examples/leaves_on_stream/README.pl.md) lub [minimalny szablon](template/README.pl.md) do `experiences/<nazwa-zespołu>`. Nie zmieniaj oryginalnych przykładów.
3. Zmień nazwę skryptu uruchomieniowego na `main.py`. Dodaj osobne pliki dokumentacji w obu językach: `README.md`, `README.pl.md`, `ASSETS_LICENSE.md`, `ASSETS_LICENSE.pl.md` oraz potrzebne legalnie pozyskane zasoby. Korzystaj ze [wzoru dokumentacji](docs/experience_readme_template.pl.md) i [rejestru zasobów](docs/assets_license_template.pl.md).
4. Zaprojektuj około pięciominutowe mikrodoświadczenie wykorzystujące sztukę. Opisz mechanizm psychologiczny, funkcję sztuki i hipotezę.
5. Zapewnij tryb desktop bez gogli, wybór trybu PC VR przy uruchomieniu, ścieżki względne, możliwość przerwania i restartu oraz opcjonalne markery. BIOPAC nie może być wymagany do uruchomienia.
6. Wykonaj [testy akceptacyjne](docs/vizard_resources.pl.md). Osobno podaj wynik dla desktopu, VR i BIOPAC: zaliczono, nie zaliczono lub nie testowano.
7. Otwórz Pull Request, kopiując [polski szablon](.github/PULL_REQUEST_TEMPLATE/polish.md) lub korzystając z [angielskiego szablonu](.github/pull_request_template.md). Prowadzący sprawdzi kod, dokumentację i prawa do materiałów.

## Autorzy i prawa

Autorzy zachowują prawa autorskie. Publikacja wymaga świadomej zgody wszystkich autorów i uprawnienia do udzielenia licencji GPL-3.0 na kod. W razie potrzeby uzgodnij z prowadzącym niepubliczną ścieżkę zaliczenia.

Własne materiały artystyczne można udostępniać na CC BY-SA 4.0, a dokumentację na CC BY 4.0, po wyraźnym oznaczeniu. Zasoby osób trzecich wymagają prawa do redystrybucji. Nie publikuj danych identyfikujących uczestników, zastrzeżonych plików SDK ani kluczy licencyjnych. Przed publikacją sprawdź zgodność z licencją Vizarda.
