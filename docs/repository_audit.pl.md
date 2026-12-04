[English version](repository_audit.md)

# Przegląd repozytorium

4 grudnia 2026 r. Przegląd statyczny kodu, nie pełna walidacja działania.

| Element | Przed zmianami | Po zmianach |
|---|---|---|
| Portal sztuki | Automatyczny OpenXR, zewnętrzny model galerii | Wybór trybu przy starcie, galeria proceduralna w razie braku modelu |
| Liście na strumieniu | Desktop, brak konfiguracji Vizconnect | OpenXR i kontrolery Quest, przeniesienie do katalogu przykładów |
| Szablon | Sam README | Samodzielna scena i opcjonalne markery OFF/TTL/NDT |
| Instrukcje | Mieszane języki i odsyłacze do pustego szablonu | Osobne pliki polskie i angielskie z odsyłaczami językowymi |

Prowadzący potwierdził działanie VR przez Quest Link. Nie oznacza to potwierdzenia działania wszystkich demonstracji, kontrolerów, Air Link ani BIOPAC. Pozostałe testy desktopu, gogli i BIOPAC oczekują na wykonanie.

Efekty galerii mogą obciążać GPU; oryginalne zasoby są opcjonalne i nie są dystrybuowane. Markery BIOPAC zaimplementowano tylko w szablonie. TTL wykorzystuje konfigurowalny adres LPT i starszy moduł vizparallel; zgodność, czasy i odbiór nie zostały przetestowane.
