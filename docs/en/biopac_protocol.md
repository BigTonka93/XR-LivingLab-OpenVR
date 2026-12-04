[Polska wersja](../pl/biopac_protocol.md)

# VR Wellbeing Challenge

Educational demonstration, not evidence of clinical efficacy.

Participation is voluntary. Record a five-minute seated baseline and a five-minute VR experience under comparable conditions. Record SCL (EDA), ECG-derived RMSSD and respiration if available. Control artifacts and counterbalance order where feasible; agree on exclusions and scoring before testing. Changes in HRV or EDA do not demonstrate improved well-being. Do not upload identifiable data to GitHub.

## BIOPAC connection

Select one mode in [template/main.py](../../template/main.py).

```python
MARKER_MODE = 'OFF'  # OFF, TTL or NDT
TTL_PORT = None     # verified LPT I/O address
TTL_PULSE_SECONDS = 0.2
TTL_GAP_SECONDS = 0.05
```

- OFF: console only; no hardware.
- TTL: eight-bit digital pulses via a physical LPT port.
- NDT: software events via AcqKnowledge Network Data Transfer.

### TTL

Use a verified physical parallel port, compatible `vizparallel` module/driver, appropriate isolated BIOPAC digital input interface and cable. Set the actual I/O address of your PC, not an address copied from another station. Standard USB printer adapters are unsupported. Compatibility of the legacy module with Vizard 8.3.1/64-bit must be checked. Serial USB-TTL devices need a separate device-specific adapter not included here.

With the instructor, configure the relevant digital lines as inputs and enable acquisition in AcqKnowledge. Verify bit mapping and voltage compatibility. Never connect these outputs directly to participant electrodes. Start recording manually.

Codes 1–255 are written to the data port; zero is idle. Default pulse width is 200 ms, with a 50 ms zero gap. Closely spaced requests are queued and delayed. Width and latency depend on frame scheduling; verify actual timing and receipt.

[ BIOPAC App Note 239](https://www.biopac.com/application-note/vizard-to-acqknowledge-via-parallel-port/).

### NDT

Enable NDT and auto-discovery in AcqKnowledge networking preferences; restart AcqKnowledge and ensure only the intended server is discoverable. Start acquisition manually and enable Events in the Image menu.

The code uses `biopacndt.AcqNdtQuickConnect()` and `insertGlobalEvent()`. Network delay is not guaranteed. [WorldViz documentation](https://docs.worldviz.com/vizard/latest/Biopac_physiological_recording.htm).

## Shared markers

| Code | Event |
|---|---|
| 1 | START |
| 2 | END |
| 3 | TEST |
| 4 | ABORT |
| 5 | RESET |

Use `marker(code, name)` in both modes. SPACE or right trigger sends TEST; ENTER or A starts; E or B ends; R aborts/resets; ESC is intended to drain queued TTL pulses and exit. Forced termination can truncate TTL pulses. Errors are explicit; no automatic switch to another transport. Console or driver calls do not prove receipt. Verify all codes and timing in actual recordings before data collection.

The BIOPAC footer is in the starter. Existing demos do not emit these markers. Copy or adapt the footer and verify event placement for your session.
