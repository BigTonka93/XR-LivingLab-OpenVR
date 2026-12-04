# Vizard setup and testing / Konfiguracja i testowanie Vizarda

Install [Vizard 8](https://www.worldviz.com/vizard) on Windows; target version 8.3.1. Install separately; proprietary runtime is not included. Demo mode is subject to vendor limitations. / Zainstaluj Vizard 8 na Windows; wersja docelowa 8.3.1. Runtime instalujesz osobno, tryb demo podlega ograniczeniom producenta.

**Desktop:** open the script in the IDE, F5, select Desktop; no headset or OpenXR runtime needed. / Otwórz skrypt w IDE, F5, wybierz Desktop; gogle i runtime OpenXR nie są potrzebne.

**PC VR:** connect Quest 3 using Link/Air Link and set Meta Quest Link as active OpenXR runtime; for Vive use the appropriate active runtime (e.g. SteamVR). Start the PC VR session before F5, choose VR, check stereo and tracking. This is not a standalone Quest app. / Połącz Quest 3 przez Link/Air Link, ustaw aktywny runtime Meta Quest Link; dla Vive użyj odpowiedniego runtime (np. SteamVR). Uruchom sesję PC VR przed F5, wybierz VR, sprawdź stereo i tracking. To nie samodzielna aplikacja Quest.

If VR initialization fails, inspect the console; close the app and retry with Desktop if necessary. Fallback is not guaranteed after a runtime-level crash. / Przy błędzie VR sprawdź konsolę; w razie potrzeby zamknij aplikację i ponownie wybierz Desktop. Awaryjne przejście nie jest gwarantowane po awarii runtime.

## Acceptance checks / Testy akceptacyjne

| Check / Test | Expected / Oczekiwane |
|---|---|
| Desktop without headset / Bez gogli | Scene renders; controls work / Scena i sterowanie działają |
| VR with headset / Z goglami | Stereo, correct scale and floor, head tracking, controller actions / Stereo, skala, podłoga, śledzenie głowy i kontrolery |
| Missing runtime / Brak runtime | Clear diagnostic; desktop fallback or manual restart / Komunikat; desktop lub restart |
| Restart and stop / Restart i stop | ESC exits; F5 restarts; documented session controls work / ESC zamyka; F5 restartuje; sterowanie sesją działa |
| Assets / Zasoby | No absolute paths required; fresh clone runs / Bez wymaganych ścieżek bezwzględnych; czysty klon działa |
| BIOPAC off / BIOPAC wyłączony | Template runs without equipment / Szablon działa bez aparatury |
| BIOPAC TTL and NDT / BIOPAC TTL i NDT | Instructor confirms events in recording; no false success / Prowadzący potwierdza markery w zapisie |

Report actual device, Vizard version, PASS/FAIL/NOT TESTED. / Zapisz urządzenie, wersję, PASS/FAIL/NOT TESTED.

## Official documentation / Oficjalna dokumentacja
- [OpenXR](https://docs.worldviz.com/vizard/latest/openxr.htm)
- [Vizconnect](https://docs.worldviz.com/vizard/latest/vizconnect_introduction.htm)
- [Dialogs / Okna wyboru](https://docs.worldviz.com/vizard/latest/vizinput_dialogs.htm)
- [Procedural shapes / Kształty](https://docs.worldviz.com/vizard/latest/Vizshape.htm)
- [Camera controls / Kamera](https://docs.worldviz.com/vizard/latest/vizcam.htm)
- [BIOPAC NDT](https://docs.worldviz.com/vizard/latest/Biopac_physiological_recording.htm)
- [Examples / Przykłady](https://docs.worldviz.com/vizard/latest/Example_scripts.htm)
