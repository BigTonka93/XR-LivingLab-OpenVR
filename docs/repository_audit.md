# Repository audit / Remanent repozytorium

2026-12-04. Static source review, not runtime validation. / Przegląd statyczny kodu, nie walidacja działania.

| Item / Element | Before / Przed | Revised / Po |
|---|---|---|
| Art Portal | OpenXR automatic, external gallery path / automatyczne OpenXR, zewnętrzny model | Startup choice; procedural gallery fallback / wybór trybu, proceduralna galeria |
| Leaves / Liście | Desktop, missing Vizconnect config / brak konfiguracji VR | OpenXR startup and Quest input; moved to examples / OpenXR i kontroler; przeniesiono do examples |
| Template / Szablon | README only / sam README | Minimal standalone scene, optional NDT markers / samodzielna scena, opcjonalne markery NDT |
| Student docs / Instrukcje | Mixed languages, placeholder links / mieszane języki, odsyłacze do pustego szablonu | Parallel PL/EN and actual paths / równolegle PL/EN i rzeczywiste ścieżki |

Known limitations / Ograniczenia: WorldViz runtime and hardware unavailable to the reviewer; all desktop/HMD/BIOPAC tests are NOT TESTED. Verify in class before use. / Brak dostępu do runtime i sprzętu; wszystkie testy desktop/HMD/BIOPAC NIE TESTOWANO. Zweryfikuj przed użyciem. Gallery effects may be GPU intensive; original assets optional and not distributed. / Efekty galerii mogą obciążać GPU; oryginalne zasoby opcjonalne i niedystrybuowane. BIOPAC markers implemented only in template, not the existing demos. / Markery BIOPAC tylko w szablonie, nie w istniejących demach.

2026-12-04: Added selectable OFF/TTL/NDT transport in template/main.py. TTL uses configurable LPT I/O address and legacy vizparallel; compatibility, physical timing and receipt NOT TESTED. / Dodano wybór OFF/TTL/NDT; TTL używa konfigurowalnego adresu LPT i starszego vizparallel; zgodność, czasy i odbiór NIE TESTOWANO.
