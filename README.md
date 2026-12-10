# hypnosis

**Professional Hypnosis Online** — interaktive Live-Session-Checkliste für Fernhypnose-Sitzungen.

## Live
https://intelligentresponder-max.github.io/hypnosis/ (GitHub Pages muss ggf. noch aktiviert werden: Settings → Pages → Branch `main` / Root)

## Was es ist
Eine einzelne, self-contained `index.html`:
- 7 Phasen als aufklappbare Karten (Sicherheits-Setup → Suggestibilitätstest → Schock-Induktion → Somatische Blockaden → Kognitive Blockaden → Posthypnotische Trigger → Ausleitung)
- Jede Phase hat abhakbare Checklist-Items + einblendbare Sprech-Scripte zum Live-Ablesen während der Sitzung
- Fortschrittsbalken oben (sticky), Reset-Button für neue Klienten-Sitzung
- Fortschritt liegt ausschließlich in `localStorage` des Browsers — keine Server-Speicherung, kein Tracking

## Drei Modi
- **Fernsitzung · 7 Phasen** (Standard)
- **Impromptu · 6 Stufen:** Vorgespräch → Set-Up (Magnetische Finger, Buch & Ballon, Steifer Arm, Klebende Hände) → Schnell-Einleitung → Vertiefung → Suggestion → Sicheres Aufwachen. Mit Gesamtablauf-Übersicht, Sprech-Scripten und eigener Sicherheitsleiste (Zustimmung, Ausschlusskriterien, Aufwachen ist Pflicht).
- **Sessions · Audio · Visual · Text** (neu, 10.12.2026): siehe unten.
- Jeder Modus hat einen eigenen Fortschritt in `localStorage` (`pho_checklist_v1`, `pho_impromptu_v1`); der zuletzt gewählte Modus wird gemerkt (`pho_mode`).

## Design-System
Bewusst am Stil von [mindful7777](https://intelligentresponder-max.github.io/mindful7777/) orientiert (Playfair Display / DM Sans / DM Mono, Beige/Gold/Cyan-Palette, gleiche Radius-/Schatten-Tokens), aber **nicht** auf `mindful7777/assets/style.css` verlinkt — CSS ist lokal in der `index.html` eingebettet.

## Entscheidungen & Alternativen (geprüft)
- **Ein File statt Repo-Struktur mit `assets/style.css`:** Für Mobile-Uploads über die GitHub-Weboberfläche ist eine einzelne Datei robuster (kein Pfad-Bruch, kein zweiter Upload-Schritt). Nachteil: CSS lässt sich nicht repo-übergreifend cachen — akzeptiert, da Seite klein bleibt.
- **Kein Cross-Repo-Link auf mindful7777/assets/style.css geprüft und verworfen:** Hätte harte Abhängigkeit zwischen zwei eigenständigen Marken/Repos erzeugt (bricht, sobald mindful7777 die Datei umbenennt/verschiebt). Stattdessen eigene, lokale Kopie der Design-Tokens.
- **localStorage statt Server-Backend geprüft:** Kein Backend nötig, keine Klientendaten verlassen das Gerät — sicherer und einfacher für ein reines Live-Tool während der Sitzung. Nachteil: kein geräteübergreifender Sync, für den Einzel-Anwendungsfall (ein Laptop während der Sitzung) nicht relevant.
- **`noindex, nofollow` gesetzt:** Seite enthält vollständige Sitzungs-Scripte, ist ein internes Arbeitswerkzeug — bewusst nicht für Suchmaschinen optimiert (anders als mindful7777-Seiten).

- **Modus-Umschalter statt zweiter Seite:** Bleibt ein File (Mobile-Upload-Workflow), kein doppelter CSS-Block. Nachteil: `index.html` wird größer, bei Bedarf später auslagern.
- **Impromptu mit Sicherheitsleiste:** Ausschlusskriterien und Abfangen/Aufwachen sind Pflicht-Checks, da der Ablauf ohne lange Vorbereitung läuft.

## Sessions-Modus (Audio · Visual · Text)
Vier Bereiche, alles lokal im Browser, keine Audiodateien im Repo:
- **Sessions:** 4 fertige Abläufe (Atem-Reset, Tiefe Ruhe, Anker-Kalibrierung, Einschlafen) im Vollbild-Player: Visual + live erzeugter Klang + Untertitel, optional mit Gerätestimme. Der Beat folgt einem Verlauf (z. B. Alpha → Theta → zurück zu Alpha), jede Session außer „Einschlafen“ endet mit Rückholung 1–5.
- **Text-Induktionen:** 7 Skripte (Augenfixation, Körper-Scan, Atem-Anker 4:6, Fraktionierung, Anker-Kalibrierung, Rückholung, Einschlaf-Übergang) zum Lesen, als großer scrollender **Prompter** (Live-Vorlesen, Leertaste = Pause), zum Kopieren oder als Einzel-Session.
- **Audio-Labor:** eigener Beat-Verlauf (Start → Ziel über 5–30 Min), Trägerton, Rosa/Braunes Rauschen, optional eigene Audiodatei (bleibt lokal), Voreinstellungen Beta/Alpha/Theta.
- **Visuals:** Spirale, Ringe, Atemkreis (4:6 u. a.), Fixpunkt; Tempo und Klang live regelbar.
- Technik: Web Audio API (Binaural = links Trägerton, rechts Trägerton + Beat; „Ton-Puls“ = weich pulsierender Ton, funktioniert ohne Kopfhörer), Canvas 2D, Sprachausgabe des Geräts. Einstellungen in `pho_lab_v1` (localStorage). Esc beendet jedes Vollbild.
- Texte stehen als Daten (`SCRIPTS`, `SESSIONS`) im zweiten Script-Block der `index.html` und lassen sich dort ergänzen.

### Alternativen geprüft (Sessions-Modus)
- **Fertige MP3-Sessions ins Repo:** hätte echte Stimme, aber Binärdateien blähen das Repo auf, Beat-Verläufe wären fest, jede Textänderung erfordert neue Aufnahme. Verworfen. Eigene MP3 lässt sich im Audio-Labor trotzdem lokal abspielen.
- **Cloud-Stimme (z. B. ElevenLabs) direkt in der Seite:** API-Schlüssel wären im Browser sichtbar, also ein Sicherheitsrisiko. Nur über einen eigenen Proxy (wie im Projekt trance-forge) vertretbar. Vorerst nicht umgesetzt, Gerätestimme als Standard.
- **Video/GIF-Spirale:** schwer, nicht regelbar, Flimmer-Risiko schwer prüfbar. Canvas ist leicht, regelbar, und alle Muster-Wechsel liegen unter 0,3 pro Sekunde.
- **Binaurale Beats als Wirkversprechen:** Studienlage uneinheitlich. Deshalb in der Oberfläche als Hilfsmittel für den Rahmen ausgewiesen, ohne medizinische Versprechen. „Messbar“ gilt nur mit EEG/HRV-Gerät. Die Anker-Session nutzt stattdessen einen echten Messwert (Skala 0–10 vorher/nachher).
- **Eigene Dateien:** werden nur über `URL.createObjectURL` lokal abgespielt, nichts wird hochgeladen.

### Sicherheit
- Kein Blitzen oder Flackern, bei `prefers-reduced-motion` stark verlangsamt.
- Warnleiste (Kopfhörer, Straßenverkehr, Epilepsie/Lichtempfindlichkeit, akute Krise); Wake-Lock hält den Bildschirm an, ohne Daten zu senden.
- Keine Fremd-Skripte, keine externen Audio-/Bildquellen, nur Systemschriften (Georgia, System-Sans, Monospace), keine Anfrage an Google.

### Offen (Sessions-Modus)
- Gerätestimme klingt je nach Gerät unterschiedlich (iOS/Android gut, Desktop teils roboterhaft). Echte Stimmaufnahmen wären der nächste Qualitätssprung (Proxy oder eigene Aufnahme als lokale Datei).
- Englische Fassung der Skripte fehlt.
- Kein Test auf einem echten iPhone/Android-Gerät mit Kopfhörern: bitte einmal anhören.

## Vorbereitung (Impromptu-Modus, neu 10.12.2026)
Einklappbare Checkliste über dem Klient-Protokoll: Raum und Rahmen, Tool und Material, Vorgespräch (Ausschluss, Handzeichen, Ziel), Sicherheit (Wake-Up, Notfallplan, Nachgespräch) und ein Zeitplan als Richtwert (ca. 45–60 Min). Haken lokal in `pho_prep_v1`, mit „Haken zurücksetzen“ für den nächsten Termin. Die Seite ist eine einzelne Datei: Nach dem Laden läuft sie auch bei Verbindungsabbruch weiter, solange sie nicht neu geladen wird.

## Klient-Protokoll (Impromptu-Modus, neu 10.12.2026)
Karte oben im Impromptu-Modus, mehrere Klienten, automatisch gespeichert (nur lokal, `pho_clients_v1`):
- Alias statt Klarname, Datum, Ziel; Sicherheits-Checks (Zustimmung, Ausschlusskriterien, sicher sitzend)
- **Ruhe vorher/nachher (0–10)** mit Differenz als Messwert
- Reaktion auf die Set-Up-Tests, verwendete Induktion, beobachtete Phänomene (Lidschwere, Katalepsie, Namensamnesie, Anker, Unsichtbarkeit) nach der Analyse „Blitzhypnose & Phänomene“
- **Warnung**, solange Phänomene notiert sind, aber nicht „alle Suggestionen aufgelöst“ bestätigt wurde
- Trancetiefe je Stufe 0–10 als Kurve
- Export: als Text kopieren oder als .txt speichern; Löschen mit Doppelklick-Bestätigung
- Datenschutz: keine Server-Speicherung, keine Übertragung. Daten sind gesundheitsnah, deshalb Alias nutzen und nach der Sitzung löschen. Browser-Daten löschen entfernt auch die Klienten.
- Alternative geprüft: Speicherung in Google Sheets/Cloud wäre bequemer über Geräte hinweg, verletzt aber die Datensparsamkeit (Auftragsverarbeitung, Einwilligung). Verworfen. Geräteübergreifend bleibt nur der Text-Export.

## Import: eigene Skripte und Audios (neu 10.12.2026)
- **Skripte** (Sessions → Text-Induktionen → „Eigene Skripte importieren“): .txt/.md vom PC (mehrere gleichzeitig) oder Text einfügen. Absatz = Sprechabschnitt, `[Pause 8]` als eigene Zeile oder am Absatzende = Pause in Sekunden (sonst 5 s), `# Titel` in der ersten Zeile, sonst Dateiname. Lange Absätze werden an Satzenden geteilt. UTF-8, UTF-16 und Windows-1252 werden erkannt. Max. 300 KB je Datei. Speicherort: localStorage `pho_custom_scripts_v1`.
- **Audios** (Audio-Labor → „Meine Audios“): MP3/WAV/M4A/OGG/FLAC, in IndexedDB `pho_media_v1` (nur dieser Browser, nichts wird hochgeladen). „▶ Mit Visual“ spielt die Datei einmal mit gewähltem Visual, oder sie dient als Klangbett im Audio-Labor.
- **Wichtig:** Daten liegen im Browserprofil. Immer denselben Browser (kein privates Fenster), Websitedaten nicht löschen. Originale auf dem PC behalten.
- **Alternativen geprüft:** Upload auf einen Server (verworfen: Datenschutz, Zahlweg/Hosting offen), Dateien ins Repo (verworfen: öffentlich sichtbar auf GitHub Pages), Word-Import (verworfen: bräuchte Fremdbibliothek, Text einfügen reicht).
- **Offen:** Sicherungsexport als Datei, Bild/Video-Import.

## Live-Start (neu 10.12.2026)
- Direktlink: `https://intelligentresponder-max.github.io/hypnosis/#start` öffnet Sessions → „Live-Start“ und springt zum Eingabefeld (Handy: „Zum Home-Bildschirm“).
- **Vorgespräch im Wortlaut:** Textfeld plus Ziel, Ort/Bild, Ankerwort. Bis zu 4 Sätze des Klienten lassen sich wörtlich im Skript zitieren (Utilisation). Analyse: häufige Wörter (Tippen setzt das Ankerwort) und eine grobe Zählung visuell/auditiv/kinästhetisch, ausdrücklich keine Diagnose.
- **Medien:** Pendel (4 s Periode), Spirale langsam/schnell, Drift, Fixpunkt, Ringe, Atemkreis, Spirale. Klang: Binaural, Ton-Puls, Rauschen, ohne.
- **Ablauf:** Kurz (Augenfixation, Utilisation, Rückholung), Standard (+ Körper-Scan), Tief (+ Fraktionierung und Anker). Rückholung ist immer am Ende.
- **Sicherheitsschranke:** „Sitzung starten“ ist erst nach dem Haken „Vorbereitung erledigt“ aktiv. Der Haken wird mit „Eingaben löschen“ zurückgesetzt, damit er nicht von einem Klienten zum nächsten mitwandert.
- **Live-Notiz:** Im Player Feld „Klient sagt“, Enter speichert den Satz mit Zeit. Er erscheint danach im Live-Start und in der Analyse.
- **Sicherheits-Fallback:** Enthält ein Live-Satz Wörter wie Schwindel, Angst, Panik, Übelkeit, Atemnot, Schmerz, Zittern, Hilfe oder Stopp, pausiert der Player sofort, zeigt eine rote Warnung und bietet „Sanfte Re-Orientierung jetzt“ (eigenes Skript, danach Rückholung) oder „Unkritisch, weiter“. Es ist eine Wortliste, kein Ersatz für Beobachtung.
- **Daten:** nur im Browser (`pho_live_v1`), nach der Sitzung löschen. Die Webador-Seite enthält keine Klientendaten.
- **Alternativen geprüft:** Formular in Webador (verworfen: Daten bei Drittanbieter, keine Logik), Tool in Webador einbetten (verworfen: getrennter Browser-Speicher), KI-Auswertung des Wortlauts (verworfen: Daten würden den Browser verlassen).

## Einfache Ansicht: eine Maske nach der anderen (neu 10.12.2026)
Standard ist jetzt die einfache Ansicht „Live-Sitzung“ mit vier Masken: **1 Onboarding** (Fragebogen hochladen), **2 Wortlaut**, **3 Medien**, **4 Start**. Der Knopf „Alle Funktionen“ oben schaltet die volle Oberfläche (Tabs, Modi) wieder ein, „Einfache Ansicht“ zurück.

**Onboarding-Fragebogen:** Vorlage über „Vorlage laden“. Format `Schlüssel: Wert` pro Zeile (`#` = Kommentar, JSON ebenfalls möglich): Alias, Anliegen, Ziel, Ort, Ankerwort, Erfahrung, Ausschluss, Wortlaut (mehrzeilig). Upload als .txt, .md oder .json. Alles bleibt im Browser dieses Geräts.

**Screening (Hinweis, keine Diagnose, keine Behandlung):** Harte Ausschlüsse (Epilepsie, Psychose, akute Krise, Substanzeinfluss, minderjährig) sperren den Start. Weiche (Trauma, Herz-Kreislauf, unklare Angabe) erlauben nur den kurzen Ablauf. Sonst ist der tiefe Ablauf frei. Das Anliegen (Ruhe, Schlaf, Fokus, Selbstbild, Gewohnheit) setzt Empfehlung für Ablauf, Visual und Klang, in Maske 3 änderbar. Die Verantwortung für Indikation und Abklärung liegt bei der durchführenden Person.

## Casting Schuhmodel (neu 10.12.2026)
Im Onboarding gibt es das Anliegen „Casting Schuhmodel (Sneaks4Seek)“ (auch erkannt aus Wörtern wie Casting, Model, Shooting, Kamera). Es setzt den kurzen Ablauf mit Punkt-Visual und Isochron-Klang und hängt das Skript „Casting-Auftritt“ (Stand, Atem, Anker, Posen-Durchgang, ca. 4 Min) vor die Utilisation. Es ist auch einzeln in der vollen Ansicht unter den Text-Skripten. Das Skript ersetzt keine Rückholung, sie hängt immer am Ende.

## Erste Sitzung: nur Ruhe (neu 10.12.2026)
Anliegen „Erste Sitzung: nur Ruhe“ im Onboarding: Ablauf Sicherheitssatz (Handzeichen), Augenfixation, Körper-Entspannung, sanfte Utilisation (Sätze des Klienten ohne Vertiefung, Ankerwort nur als Angebot), Auflösung, Rückholung 1 bis 5. Tiefe Stufe ist gesperrt, Visual Drift, Klang binaural. Die Agenten bereiten und prüfen, die Sitzung leitet immer die durchführende Person. Prüfung des Ablaufs durch einen Lese-Agenten, Fundstellen umgesetzt.

## Umzug (Stand 10.12.2026)
Plan, Prüffragen und Ablauf ohne Ausfallzeit: `docs/umzug.md`. Datensicherung: Live-Start → „Datensicherung und Umzug“.

## Offene Punkte
- GitHub Pages Branch/Root bestätigen bzw. aktivieren
- Favicon aktuell inline als Daten-URI (Spirale wie mindful7777) — bei Bedarf eigene SVG-Datei
- Bilingual (DE/EN) bisher nicht umgesetzt — Tool ist reines Arbeitswerkzeug für dich selbst, EN nur bei Bedarf ergänzen
