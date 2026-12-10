# Umzug des Hypnose-Tools auf eine neue Seite (Plan, Stand 10.12.2026)

Ziel: Nur das Tool zieht um, auf einen anderen Baukasten, ohne Ausfallzeit. Gebucht wird durch André. Claude kann nichts bestellen oder bezahlen.

## Was das Tool technisch ist
- Eine einzige Datei `index.html` (HTML, CSS, JavaScript), keine Server-Logik, keine Abhängigkeit außer Schriften.
- Alle Daten liegen im Browser (localStorage, IndexedDB), und zwar **pro Adresse**. Neue Adresse heißt: leerer Speicher. Darum gibt es im Live-Start die Karte „Datensicherung und Umzug“ (Export und Import als Datei).
- Audios sind nicht in der Sicherung (zu groß). Aus den Originalen auf dem PC neu importieren.

## Vor dem Buchen: 4 Fragen an jeden Baukasten
1. Kann ich eine **komplette HTML-Datei mit JavaScript** als eigene Seite hochladen oder einfügen, oder nur ein kleines Code-Widget in einem Seitenlayout?
2. Läuft die Seite auf einer **eigenen Adresse** (Domain oder Unterseite) und **nicht** nur eingebettet in einem Rahmen (iframe)? Im Rahmen wird der Browser-Speicher oft getrennt geführt, dann sind Daten weg.
3. Gibt es **Passwortschutz** oder Zugangsschutz für diese Seite?
4. Gibt es ein **Probe-Abo oder Geld-zurück-Frist**?

Wenn Antwort 1 oder 2 „Nein“ lautet, ist der Baukasten für dieses Tool ungeeignet.

## Geprüfte Fakten (Quellen, Stand heute)
- Webador (Tooltester): Tarife Free 0 €, Lite 5,50 €, Pro 10 €, Business 20 € je Monat bei Jahreszahlung. Passwortschutz für Seiten möglich, aber ein gemeinsames Passwort für alle. HTML-Widget vorhanden, JavaScript dort nicht ausdrücklich bestätigt, Einbindung „manchmal kompliziert“. Quelle: https://www.tooltester.com/de/?p=83372
- Cloudflare Pages: Free-Plan, unbegrenzte Anfragen und Bandbreite, bis zu 100 eigene Domains. Ob Passwortschutz (Cloudflare Access) kostenlos passt, steht auf dieser Seite nicht, getrennt prüfen. Quelle: https://www.cloudflare.com/en-gb/developer-platform/pages/
- Carrd: Preise und Code-Funktionen **nicht geprüft** (Seite war nicht abrufbar). Vor dem Buchen auf carrd.co nachlesen.
- Eine Aussage über „bestes Angebot“ ist damit nicht belegt. Entscheidung nach den 4 Fragen.

## Einschätzung (Alternativen, Nutzen, Sicherheit)
| Option | Passt zum Tool | Risiko |
|---|---|---|
| Baukasten mit HTML-Widget (z. B. Webador Pro) | Nur wenn komplette Seite samt JavaScript läuft | Widget in fremdem Layout, Skript-Konflikte, Speicher evtl. getrennt |
| Baukasten mit „eigene Seite per Datei“ | Gut, wenn Frage 1 und 2 Ja | Anbieterabhängigkeit |
| Statisches Hosting (z. B. Cloudflare Pages) | Technisch am besten, Tool ist schon statisch | Kein Baukasten, Einrichtung nötig, Passwortschutz separat |
| Alles lassen wie jetzt (GitHub Pages) | Funktioniert, kostenlos | Kein Passwortschutz, Seite öffentlich auffindbar |

## Ablauf ohne Ausfallzeit
1. Alte Adresse bleibt unverändert aktiv: https://intelligentresponder-max.github.io/hypnosis/
2. Baukasten buchen (André), Probeseite anlegen, **noch nicht** verlinken.
3. `index.html` aus dem Umzugspaket hochladen oder einfügen.
4. Auf der alten Adresse: Live-Start → Datensicherung → „Sicherung herunterladen“ (Klientendaten nur, wenn nötig).
5. Auf der neuen Adresse: „Sicherung importieren“. Audios aus den Originalen neu importieren.
6. Testsitzung auf dem Handy: Skript, Pendel, Notizfeld, Warnwort „Schwindel“ (Pause und Re-Orientierung), Ton.
7. Erst wenn alles geht: Webador-Button, Lesezeichen und Handy-Startbildschirm auf die neue Adresse umstellen.
8. Alte Adresse noch 14 Tage behalten, dann entscheiden. Sicherungsdatei nach dem Umzug löschen.

## Datenschutz
- Klientendaten nur im Browser des genutzten Geräts, nie auf einer öffentlichen Seite.
- Auf der neuen Seite Impressum und Datenschutzerklärung prüfen (Anbieterkennzeichnung).
- Das Tool lädt Schriften von Google Fonts, falls nicht lokal eingebunden: vor dem Livegang prüfen und ggf. lokal hosten.
