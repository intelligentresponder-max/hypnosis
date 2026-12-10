# Fehlerprotokoll · hypnosis

Jeder einmal gemachte Fehler kommt hier rein, mit Ursache und Gegenmaßnahme.

## 2026-12-10 · Sessions-Modus (Audio · Visual · Text)

| # | Fehler | Ursache | Fix | Gegenmaßnahme |
|---|--------|---------|-----|---------------|
| 1 | `SyntaxError: Identifier 'labStart' has already been declared` | Variable und Funktion mit gleichem Namen im selben Block | Variable entfernt (ungenutzt) | Vor dem Einbau in die `index.html` den JS-Teil mit `node` auf Syntaxfehler prüfen |
| 2 | Untertitel überlagerten die Beschriftung „ein/aus/halten“ im Atemkreis | Untertitel mittig, Kreis auch mittig | Untertitel nach oben, Kreis tiefer und kleiner | Jedes Visual im Player per Screenshot prüfen, mobil und Desktop |
| 3 | Session „Reset 5“ dauert ca. 3,5 Min | Titel versprach eine Zeit, die nicht berechnet war | Umbenannt in „Atem-Reset“, Dauer wird aus dem Text berechnet | Dauer nie im Titel festschreiben |
| 4 | Ton-Puls hörbar nur im linken Kanal (Messung) | Mono-Signal ohne festgelegte Stereo-Auflösung | Master-Ausgang explizit auf 2 Kanäle (speakers) | Audio nicht nur „läuft“ prüfen, sondern Pegel pro Kanal messen (Analyser im Playwright-Test) |

## Alternativen geprüft
Siehe README, Abschnitt „Alternativen geprüft (Sessions-Modus)“.
