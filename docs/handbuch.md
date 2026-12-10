# Handbuch · Hypnose-Tool (Protokoll on demand)

Stand: wird bei Änderungen von den Agenten aktuell gehalten. Technische Übersicht: `docs/sitemap.md` (automatisch erzeugt).

## 1. Zweck und Grenzen
- Das Tool begleitet eine Sitzung als Protokoll: Vorbereitung, Ablauf, Rückholung, Nachgespräch.
- Es ersetzt keine ärztliche oder psychotherapeutische Abklärung. Das Screening ist ein Hinweis, keine Diagnose, keine Behandlung.
- Die durchführende Person leitet jede Sitzung. Agenten bereiten vor, prüfen und dokumentieren, sie starten keine Sitzung.
- Auf dem Server liegen keine Kundendaten. Alles bleibt im Browser des Geräts (siehe Abschnitt 8).

## 2. Adressen
- Hauptadresse: `https://hypnosis.zukunftfahrschule.workers.dev` (Cloudflare, Deploy bei jedem Push auf `main`).
- Direktlink zur Live-Sitzung: Adresse plus `/#start`.
- Zweite Adresse zur Sicherheit: GitHub Pages `intelligentresponder-max.github.io/hypnosis`.
- Auf dem Handy als Lesezeichen auf den Startbildschirm legen.

## 3. Einfache Ansicht: vier Masken
1. **Onboarding:** Fragebogen hochladen (.txt, .md, .json) oder Felder ausfüllen. Vorlage über "Vorlage laden". Felder: Alias, Anliegen, Ziel, Ort, Ankerwort, Erfahrung, Ausschluss, Wortlaut.
2. **Wortlaut:** Die Sätze des Klienten wörtlich eintragen. Bis zu vier Sätze lassen sich zitieren. Vorher auf Belastendes prüfen.
3. **Medien:** Visual (Pendel, Spirale langsam oder schnell, Drift, Fixpunkt, Atemkreis), Klang (binaural, Ton-Puls, Rauschen) und Ablauf (kurz, Standard, tief).
4. **Start:** Screening-Status, Vorbereitungshaken, Ablaufübersicht, Start. Datensicherung liegt eingeklappt darunter.

"Alle Funktionen" oben schaltet die volle Ansicht ein: Modi Session, Impromptu, Sessions sowie Text-Induktionen, Audio-Labor und Visuals.

## 4. Screening
- **Harte Ausschlüsse** sperren den Start: Epilepsie, Psychose, akute Krise, Substanzeinfluss, minderjährig.
- **Weiche Hinweise** erlauben nur den kurzen Ablauf: Trauma, Herz-Kreislauf, unklare Angabe.
- Sonst ist der tiefe Ablauf möglich. Bei "Erste Sitzung: nur Ruhe" ist die Tiefe gesperrt.

## 5. Ablauf einer Sitzung (Checkliste)
1. Vorgespräch: Rahmen erklären, Einwilligung mündlich, Handzeichen (Hand heben = sofort Ende) üben.
2. Ausschlüsse klären, Sitzposition sichern, Kopfhörer testen.
3. Tool: Maske 1 bis 4, Vorbereitungshaken setzen, Start.
4. Während der Sitzung: Notiz "Klient sagt". Bei Warnwörtern (z. B. Schwindel, Angst, Panik, Übelkeit) pausiert das Tool und bietet die sanfte Re-Orientierung an.
5. Rückholung 1 bis 5 gehört an jedes Ende, außer beim Einschlaf-Übergang.
6. Nachgespräch: Befinden, Fragen, ein Glas Wasser, erst dann aufstehen. Fahren erst, wenn wach.
7. Notfall: Re-Orientierung, Wasser, nicht allein lassen, bei anhaltender Desorientierung 112.

## 6. Erste Sitzung: nur Ruhe
Ablauf: Sicherheitssatz, Augenfixation, Körper-Entspannung, sanfte Utilisation, Auflösung, Rückholung. Keine Tests, keine Phänomene, keine Vertiefung. Visual Drift, Klang binaural.

## 7. Casting Schuhmodel (Sneaks4Seek)
Anliegen "Casting Schuhmodel": kurzer Ablauf plus Skript "Casting-Auftritt" (Stand, Atem, Anker, Posen-Durchgang, ca. 4 Minuten).

## 8. Datenschutz und Anonymität
- Daten liegen im Browser-Speicher des Geräts (Schlüssel siehe `docs/sitemap.md`), nicht auf dem Server.
- Alias statt Klarname. Geplant: QR-Ticket mit verschlüsselter Zuordnung Alias zu Name.
- Sicherung: "Datensicherung und Umzug" in Maske 4. Die Datei ist unverschlüsselt, nicht in Cloud-Ordner legen.
- Das Tool sendet nichts nach außen (Sperre gegen Datenabfluss im Seitenkopf).

## 9. Marke und Sprache
- Nutzen: Vagus-Nerv, klassische Konditionierung, Brainwave-Transition, Beta/Alpha/Theta, messbar, reproduzierbar, on demand, Protokoll, Reset, Anker, Kalibrierung, Stack, HRV.
- Nie: Chakren, Energie, Heilung, Schwingung, Frequenz (als Marketingwort), Universum, Manifestation, Seele, spirituell, göttlich, "lass los", "öffne dein Herz".
- Zahlen nur belegt: Theta 4 bis 8 Hz, Beta 13 bis 30 Hz. Keine 432 Hz.

## 10. Pflege und Agenten
- Quelle der Wahrheit ist `index.html`. `docs/sitemap.md` und `docs/sitemap.json` werden mit `python3 scripts/gen_docs.py` erzeugt.
- Eine GitHub-Aktion prüft bei jedem Push und aktualisiert die Sitemap automatisch.
- Das Handbuch pflegt der Doku-Agent (`.claude/agents/doku-agent.md`): Bei Änderungen an Masken, Skripten, Screening oder Datenschutz passt er dieses Handbuch an und trägt Fehler in `docs/fehlerprotokoll.md` ein.
- Jede Änderung geht über einen Pull Request oder einen Commit, den du freigibst. Keine Kundendaten, Passwörter oder Zugangsschlüssel in Dateien.
- Umzug und Hosting: `docs/umzug.md`.
