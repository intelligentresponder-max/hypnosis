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

## 2026-12-10 · Live-Start

| # | Fehler | Ursache | Fix | Gegenmaßnahme |
|---|--------|---------|-----|---------------|
| 9 | Patch brach ab, nichts wurde geschrieben | Annahme über Code-Zeile (`window.PHOLab = { show }`) stimmte nicht | Zeile nachgeschlagen (`show: Lab.show`) | Patchskripte prüfen jede Ersetzung per Zählung und schreiben erst am Ende, so bleibt die Datei bei Fehlern unverändert |
| 10 | Regressionstest meldete 4 Fehler | Test erwartete 4 Tabs und 4 Visual-Karten, jetzt 5 und 8 | Erwartungen angepasst | Bei neuen Tabs/Karten die Tests mit anpassen, nicht den Code zurückbauen |
| 11 | Direktlink `#start` zeigte erst die lange Sicherheitsbox | Seite startete oben | Sprung zum Lab-Bereich beim Laden und bei `hashchange` | Direktlinks immer auf dem Handy-Format prüfen |
| 12 | Test „7 Textkarten“ schlug nach neuem Skript fehl | Re-Orientierung ist ein 8. Skript | Erwartung angepasst | Zählende Tests bei neuen Inhalten mitziehen |
| 13 | Risiko Umzug: Daten bleiben an der alten Adresse zurück | Browser-Speicher gilt pro Adresse | Export/Import als Datei, nur Schlüssel mit Präfix `pho_` erlaubt | Jede Browser-Speicher-App braucht von Anfang an eine Sicherung |

## 2026-12-10 · Einfache Ansicht

| # | Fehler | Ursache | Fix | Gegenmaßnahme |
|---|--------|---------|-----|---------------|
| 14 | Backup-Test fand `#bkClients` nicht | Karte liegt jetzt in eingeklapptem `<details>` | Test öffnet zuerst die Zusammenfassung | Tests nach UI-Umbau auf verschachtelte/ausgeblendete Elemente prüfen |
| 15 | „Weiter“ blieb nach dem letzten Schritt sichtbar | `visibility` per Inline-Style wird von der Button-Transition verzögert | `hidden`-Attribut statt `visibility` | Zum Ein-/Ausblenden `hidden` nutzen, nicht animierte Eigenschaften |
| 16 | Screening wirkte erst in Maske 4, in Maske 3 waren gesperrte Abläufe noch wählbar | `lsGate()` lief nur beim Aufbau der letzten Maske | `lsGate()` bei jedem Maskenwechsel | Sicherheitsprüfungen an jeder Stelle ausführen, an der die Auswahl möglich ist |

## 2026-12-10 · Agenten-Review (Code, Sicherheit, Marke)

| # | Fund | Fix | Gegenmaßnahme |
|---|------|-----|---------------|
| 17 | Gespeicherte Werte (Labor-Einstellungen, eigene Skripte, Klienten-Schlüssel) gingen ungeprüft in innerHTML: Einschleusen über manipulierte Sicherung möglich | Alles beim Laden normalisiert (Zahlen begrenzt, Skript-ID per Muster, Klienten-Schlüssel per Muster, `esc()` bei Optionen) | Jede Datenquelle aus dem Browser-Speicher oder aus Dateien beim Laden validieren, nicht erst beim Anzeigen |
| 18 | Kein Schutz gegen Datenabfluss | CSP-Meta: `connect-src 'none'`, `form-action 'none'`, kein Referrer | Neue externe Ziele nur bewusst in die CSP aufnehmen. Offen: Schriften lokal einbinden, dann fällt Google Fonts weg |
| 19 | Backup-Import konnte halb importieren | Erst prüfen, dann schreiben, bei Fehler Rollback | Importe immer atomar |
| 20 | Labor-Timer konnte laufende Session stoppen; Stimme sprach trotz Pause; „Unkritisch, weiter“ hob eigene Pause auf; Risiko-Wörter trafen Teilwörter (z. B. „Nachbarschaftshilfe“) | Labor vor Player-Start stoppen, Pause in `say()` beachtet, Alarm merkt sich eigene Pause, Wortgrenzen in RISK | Zustandsautomaten (Pause, Alarm, Timer) mit Tests absichern |
| 21 | Gespeicherte, nicht mehr sichtbare Klientensätze wurden weiter vorgesprochen | `LIVE.sel` wird bei Textänderung bereinigt | Auswahllisten immer gegen den aktuellen Text abgleichen |
| 22 | Marken- und Sicherheitslücken in Skripten (u. a. „Energie“, „Universum“, „lass los“, „SCHLAF!“, kein Notfallplan) | Texte ersetzt, Notfallplan in Phase 1, „nicht orientiert“-Schritt in Impromptu-Wake-Up, Screening um Herz-Kreislauf/Schwindel/Schwangerschaft erweitert | Vor jedem Commit Marken-Grep über alle Texte |

## Alternativen geprüft
Siehe README, Abschnitt „Alternativen geprüft (Sessions-Modus)“.
