# VR Wellbeing Challenge / Konkurs VR Wellbeing

Educational demonstration, not evidence of clinical efficacy. / Demonstracja dydaktyczna, nie dowód skuteczności klinicznej.

Voluntary participation; seated baseline 5 min and VR experience 5 min under comparable conditions; record SCL (EDA), ECG-derived RMSSD, respiration if available. Control artifacts, counterbalance order where feasible; agree exclusions and scoring before testing. Changes in HRV or EDA are not equivalent to improvement in well-being. No identifiable data in GitHub. / Dobrowolny udział; 5 min pomiaru bazowego i 5 min VR w porównywalnych warunkach siedzących; rejestruj SCL (EDA), RMSSD z EKG, oddech jeśli dostępny. Kontroluj artefakty i kolejność; wcześniej ustal wykluczenia i punktację. Zmiany HRV lub EDA nie są równoznaczne z poprawą dobrostanu. Bez danych identyfikujących w GitHub.

## BIOPAC connection / Połączenie BIOPAC

The starter uses the [official Vizard AcqKnowledge NDT API](https://docs.worldviz.com/vizard/latest/Biopac_physiological_recording.htm): biopacndt.AcqNdtQuickConnect() and insertGlobalEvent(). These are network software events, NOT hardware TTL pulses. / Szablon korzysta z oficjalnego API NDT: są to programowe zdarzenia sieciowe, NIE impulsy sprzętowe TTL.

1. With the instructor, enable Network Data Transfer and auto-recovery in AcqKnowledge Display > Preferences > Networking, then restart AcqKnowledge. / Z prowadzącym włącz NDT i auto-recovery w ustawieniach AcqKnowledge, następnie zrestartuj program.
2. Ensure only the intended AcqKnowledge server is discoverable; set ENABLE_BIOPAC=True in template/main.py. / Upewnij się, że wykrywany jest wyłącznie właściwy serwer; ustaw ENABLE_BIOPAC=True.
3. Start acquisition in AcqKnowledge manually; enable Events in Image menu. / Ręcznie rozpocznij rejestrację w AcqKnowledge; włącz Events w menu Image.
4. Press SPACE (or right trigger) and verify the TEST event in the actual recording. / Naciśnij SPACE lub prawy spust i potwierdź znacznik TEST w rzeczywistym zapisie.
5. ENTER/A starts; E/B ends; R aborts/resets; ESC aborts active session and exits. / ENTER/A start; E/B koniec; R przerwanie/reset; ESC przerywa aktywną sesję i zamyka.
6. Check actual event timing against stimulus onset; network delay is not guaranteed. / Sprawdź czas markerów względem bodźca; opóźnienie sieci nie jest gwarantowane.

| Code / Kod | Event / Zdarzenie |
|---|---|
| 1 | START / początek |
| 2 | END / koniec |
| 3 | TEST / test |
| 4 | ABORT / przerwanie |
| 5 | RESET / reset |

Default: console-only, no network connection. Connection/send failures are reported; a console line is not proof of receipt. Do not use for data collection until tested. / Domyślnie tylko konsola, bez sieci. Błędy połączenia i wysyłania są raportowane; wpis w konsoli nie dowodzi odbioru. Nie stosuj do zbierania danych przed testem.

The BIOPAC footer is in the starter; examples do not yet emit these markers. Copy/adapt it and verify event placement for your session. / Stopka BIOPAC znajduje się w szablonie; przykłady nie wysyłają jeszcze tych markerów. Skopiuj/dostosuj ją i sprawdź momenty zdarzeń.
