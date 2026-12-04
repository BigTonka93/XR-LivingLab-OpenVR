# VR Wellbeing Challenge / Konkurs VR Wellbeing

Educational demonstration, not evidence of clinical efficacy. / Demonstracja dydaktyczna, nie dowód skuteczności klinicznej.

Voluntary participation; seated baseline 5 min and VR experience 5 min under comparable conditions; record SCL (EDA), ECG-derived RMSSD, respiration if available. Control artifacts, counterbalance order where feasible; agree exclusions and scoring before testing. Changes in HRV or EDA are not equivalent to improvement in well-being. No identifiable data in GitHub. / Dobrowolny udział; 5 min pomiaru bazowego i 5 min VR w porównywalnych warunkach siedzących; rejestruj SCL (EDA), RMSSD z EKG, oddech jeśli dostępny. Kontroluj artefakty i kolejność; wcześniej ustal wykluczenia i punktację. Zmiany HRV lub EDA nie są równoznaczne z poprawą dobrostanu. Bez danych identyfikujących w GitHub.

## BIOPAC connection / Połączenie BIOPAC

In template/main.py select one mode. / W template/main.py wybierz jeden tryb.

```python
MARKER_MODE = 'OFF'  # OFF / TTL / NDT
TTL_PORT = None     # verified LPT I/O address / sprawdzony adres LPT
TTL_PULSE_SECONDS = 0.2
TTL_GAP_SECONDS = 0.05
```

- OFF: console only; no hardware / tylko konsola, bez sprzętu.
- TTL: eight-bit digital pulses via a physical LPT port / 8-bitowe impulsy cyfrowe przez fizyczny port LPT.
- NDT: software events via AcqKnowledge Network Data Transfer / programowe zdarzenia sieciowe AcqKnowledge.

### TTL

Use a verified physical parallel port, compatible `vizparallel` module/driver, appropriate isolated BIOPAC digital input interface and cable. Set the actual I/O address for your PC, not an address copied from another station. Standard USB printer adapters are unsupported. Compatibility of the legacy module with Vizard 8.3.1/64-bit must be checked; serial USB-TTL devices need a separate device-specific adapter not included here. / Użyj sprawdzonego fizycznego portu równoległego, zgodnego modułu/sterownika `vizparallel`, właściwego izolowanego interfejsu cyfrowego BIOPAC i przewodu. Ustaw rzeczywisty adres I/O komputera, nie kopiuj adresu innego stanowiska. Zwykłe adaptery drukarkowe USB nie są obsługiwane. Zgodność starszego modułu z Vizard 8.3.1/64-bit wymaga sprawdzenia; szeregowe urządzenia USB-TTL wymagają osobnego adaptera, którego tu nie ma.

With the instructor, configure the relevant digital lines as inputs and enable acquisition in AcqKnowledge. Verify bit mapping and voltage compatibility; never connect these outputs directly to participant electrodes. Start recording manually. / Z prowadzącym ustaw właściwe linie cyfrowe jako wejścia i włącz ich rejestrację w AcqKnowledge. Sprawdź mapowanie bitów i zgodność napięć; nie podłączaj wyjść bezpośrednio do elektrod uczestnika. Rozpocznij zapis ręcznie.

Codes 1–255 are written to the data port; zero is idle. Default pulse 200 ms, zero gap 50 ms; closely spaced requests are queued and delayed. Width and latency depend on frame scheduling; verify actual timing and receipt. / Kody 1–255 trafiają do portu; stan spoczynkowy to zero. Domyślny impuls 200 ms, przerwa 50 ms; szybkie zgłoszenia są kolejkowane i opóźniane. Czasy zależą od klatek; sprawdź rzeczywiste czasy i odbiór.

Source / Źródło: [BIOPAC App Note 239](https://www.biopac.com/application-note/vizard-to-acqknowledge-via-parallel-port/).

### NDT

Enable NDT and auto-discovery in AcqKnowledge networking preferences; restart AcqKnowledge and ensure only the intended server is discoverable. Start acquisition manually and enable Events in the Image menu. / Włącz NDT i automatyczne wykrywanie w ustawieniach sieciowych AcqKnowledge; zrestartuj program i upewnij się, że wykrywany jest tylko właściwy serwer. Rozpocznij zapis ręcznie i włącz Events w menu Image.

Uses `biopacndt.AcqNdtQuickConnect()` and `insertGlobalEvent()`; network delay is not guaranteed. / Wykorzystuje te funkcje; opóźnienie sieci nie jest gwarantowane. [WorldViz documentation / Dokumentacja](https://docs.worldviz.com/vizard/latest/Biopac_physiological_recording.htm).

## Shared markers / Wspólne markery

| Code / Kod | Event / Zdarzenie |
|---|---|
| 1 | START / początek |
| 2 | END / koniec |
| 3 | TEST / test |
| 4 | ABORT / przerwanie |
| 5 | RESET / reset |

Use `marker(code, name)` in both modes. SPACE/right trigger sends TEST; ENTER/A starts; E/B ends; R aborts/resets; ESC drains queued TTL pulses and exits. Forced termination can truncate TTL. Errors are explicit; no automatic switch to another transport. Console or driver calls do not prove receipt. Verify all codes and timing in actual recordings before data collection. / Użyj `marker(code, name)` w obu trybach. SPACE/prawy spust wysyła TEST; ENTER/A start; E/B koniec; R przerwanie/reset; ESC kończy kolejkę TTL i zamyka. Wymuszone zamknięcie może skrócić impuls. Błędy są jawne; bez automatycznej zmiany metody. Konsola i wywołania sterownika nie dowodzą odbioru. Sprawdź wszystkie kody i czasy w rzeczywistym zapisie przed badaniem.

The BIOPAC footer is in the starter; examples do not yet emit these markers. Copy/adapt it and verify event placement for your session. / Stopka BIOPAC znajduje się w szablonie; przykłady nie wysyłają jeszcze tych markerów. Skopiuj/dostosuj ją i sprawdź momenty zdarzeń.
