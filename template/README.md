# Minimal Vizard starter / Minimalny szablon Vizard

Open [main.py](main.py) in Vizard 8.3.1 and press F5. Choose Desktop or VR. / Otwórz main.py w Vizard 8.3.1, F5, wybierz Desktop lub VR.

The scene contains only a floor, grid and three colored landmarks. No external files required. / Scena zawiera tylko podłogę, siatkę i trzy kolorowe punkty orientacyjne. Bez plików zewnętrznych.

| Keyboard / Klawiatura | Quest controller / Kontroler | Action / Działanie |
|---|---|---|
| Arrows / Strzałki | Head movement / Ruch głowy | Look / Rozglądanie |
| ENTER | A | Start 5-min timer / Start 5 min |
| SPACE | Right trigger / Prawy spust | TEST marker / Znacznik testowy |
| E | B | End / Koniec |
| R | — | Abort/reset / Przerwij/reset |
| HOME | — | Reset desktop view / Reset widoku |
| ESC | — | Abort and exit / Przerwij i wyjdź |

Copy this folder into experiences/<team>; add your code between the scene section and BIOPAC footer. / Skopiuj katalog do experiences/<zespół>; dodaj kod w sekcji sceny przed stopką BIOPAC.

Select `MARKER_MODE = 'OFF'`, `'TTL'` or `'NDT'` in main.py (OFF by default); for TTL set the verified `TTL_PORT`. / Wybierz `MARKER_MODE = 'OFF'`, `'TTL'` lub `'NDT'` w main.py (domyślnie OFF); dla TTL ustaw sprawdzony `TTL_PORT`. See [protocol / protokół](../docs/biopac_protocol.md). Controller bindings target Quest; keyboard is the operator fallback. / BIOPAC domyślnie wyłączony; przyciski dotyczą Quest, klawiatura stanowi zapas dla operatora.

Status / Status: code reviewed against documentation; desktop, HMD and BIOPAC hardware tests pending / kod sprawdzony z dokumentacją; testy na sprzęcie oczekują.
