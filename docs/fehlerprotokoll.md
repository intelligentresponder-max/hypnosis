# Fehlerprotokoll · hypnosis

Jeder einmal gemachte Fehler kommt hier rein, mit Ursache und Gegenmaßnahme.

## 2026-12-10 · Sessions-Modus (Audio · Visual · Text)

| # | Fehler | Ursache | Fix | Gegenmaßnahme |
|---|--------|---------|-----|---------------|
| 1 | `SyntaxError: Identifier 'labStart' has already been declared` | Variable und Funktion mit gleichem Namen im selben Block | Variable entfernt (ungenutzt) | Vor dem Einbau in die `index.html` den JS-Teil mit `node` auf Syntaxfehler prüfen |
| 2 | Untertitel überlagerten die Beschriftung „ein/aus/halten“ im Atemkreis | Untertitel mittig, Kreis auch mittig | Untertitel nach oben, Kreis tiefer und kleiner | Jedes Visual im Player per Screenshot prüfen, mobil und Desktop |
| 3 | Session „Reset 5“ dauert ca. 3,5 Min | Titel versprach eine Zeit, die nicht berechnet war | Umbenannt in „Atem-Reset“, Dauer wird aus dem Text berechnet | Dauer nie im Titel festschreiben |
| 4 | Ton-Puls hörbar nur im linken Kanal (Messung) | Mono-Signal ohne festgelegte Stereo-Auflösung | Master-Ausgang explizit auf 2 Kanäle (speakers) | Audio nicht nur „läuft“ prüfen, sondern Pegel pro Kanal messen (Analyser im Playwright-Test) |

## 2026-12-10 · Klient-Protokoll

| # | Fehler | Ursache | Fix | Gegenmaßnahme |
|---|--------|---------|-----|---------------|
| 5 | Beim Klientenwechsel überschrieb der Alias des alten Klienten den des neuen | Der Browser feuert beim Entfernen eines fokussierten Feldes noch ein `change`-Ereignis, zu dem Zeitpunkt war schon der neue Klient aktiv | Formular merkt sich seine Klienten-ID (`data-rid`, erst nach dem Neuaufbau gesetzt), offene Eingabe wird vor Wechsel/Neu/Löschen per `blur()` gesichert | Bei Formularen mit Datensatzwechsel immer Datensatz-ID am Formular führen, nie „aktuellen Datensatz“ global lesen. Test: Feld tippen, ohne Verlassen Klient wechseln, Speicher prüfen |
| 6 | Stufennamen unter der Kurve abgeschnitten | Feste Kürzung auf 9 Zeichen | Eigene Kurzbezeichnungen | Chart-Beschriftungen immer per Screenshot mobil prüfen |

## 2026-12-10 · Import

| # | Fehler | Ursache | Fix | Gegenmaßnahme |
|---|--------|---------|-----|---------------|
| 7 | Test „Skript gespeichert“ schlug fehl, Code war korrekt | Selektor „Eigen“ passte auch auf die Überschrift „Eigene Skripte importieren“ | Exakter Selektor | Testselektoren exakt (Regex mit ^$) formulieren, sonst falscher Alarm oder falsches Bestehen |
| 8 | Risiko: Import ohne Persistenz-Hinweis wirkt wie sicher gespeichert | Browserdaten können gelöscht werden | Hinweis in der Oberfläche und README: Originale behalten, gleicher Browser | Lokale Speicherung immer mit Hinweis auf Verlustfälle zeigen |

## Alternativen geprüft
Siehe README, Abschnitt „Alternativen geprüft (Sessions-Modus)“.
