# Art Portal 0.9 / Portal sztuki 0.9

September 2026 perception/interaction prototype; Vizard 8.3.1; Windows; Quest 3 PC VR via Link/Air Link. / Prototyp percepcji i interakcji z września 2026; Vizard 8.3.1; Windows; Quest 3 PC VR przez Link/Air Link.

Open [gallery_hands_art_hallucination_quest3_09.py](gallery_hands_art_hallucination_quest3_09.py), F5, select Desktop or VR (OpenXR). Missing default gallery model uses a procedural room with geometric panels. / Otwórz skrypt, F5, wybierz Desktop lub VR (OpenXR). Jeśli brak domyślnego modelu galerii, zostanie utworzone proceduralne pomieszczenie z geometrycznymi panelami.

Optional original model / Opcjonalny oryginalny model: put legally obtained gallery.osgb and its dependencies in VizardEnvironments/worldviz_builtin/ next to the script, or set VIZARD_ENV_ROOT to the parent folder. / Umieść legalnie pozyskany gallery.osgb i zależności w VizardEnvironments/worldviz_builtin/ obok skryptu lub ustaw VIZARD_ENV_ROOT. Other environment selections require their models. / Inne środowiska wymagają odpowiednich modeli.

| Desktop / Monitor | Action / Działanie |
|---|---|
| 1/2, LMB / LPM | Select and move hand / Wybór i ruch dłoni |
| Wheel / Kółko, Q/E | Depth and finger gap / Głębia i rozstaw palców |
| H, R | Hand/navigation toggle, reset simulated hands / Dłoń/nawigacja, reset symulacji dłoni |
| F/G, V, B, 0 | Next/previous effect, portal toggle, boost, clear stereo test / Efekt, portal, wzmocnienie, czysty test stereo |
| ESC, F5 | Exit, restart / Wyjście, ponowne uruchomienie |

VR: optical hand tracking if supported, otherwise controllers in AUTO mode; triggers change effect, A toggles portal, B boost, X resets size. Keyboard available for operator. / VR: śledzenie dłoni jeśli dostępne, inaczej kontrolery w AUTO; spusty zmieniają efekt, A portal, B wzmocnienie, X reset rozmiaru. Klawiatura dostępna dla operatora.

Stop if uncomfortable; no clinical efficacy claim. / Przerwij przy dyskomforcie; brak deklaracji skuteczności klinicznej. BIOPAC not integrated; see starter. / BIOPAC niezintegrowany; zobacz szablon.

Tests / Testy: desktop NOT TESTED, VR NOT TESTED after revision; GPU-intensive stereo shaders require testing. / Desktop i VR NIE TESTOWANO po zmianie; shadery stereo wymagają testów GPU.
