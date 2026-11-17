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

## Zwei Modi
- **Fernsitzung · 7 Phasen** (Standard)
- **Impromptu · 6 Stufen:** Vorgespräch → Set-Up (Magnetische Finger, Buch & Ballon, Steifer Arm, Klebende Hände) → Schnell-Einleitung → Vertiefung → Suggestion → Sicheres Aufwachen. Mit Gesamtablauf-Übersicht, Sprech-Scripten und eigener Sicherheitsleiste (Zustimmung, Ausschlusskriterien, Aufwachen ist Pflicht).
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

## Offene Punkte
- GitHub Pages Branch/Root bestätigen bzw. aktivieren
- Favicon aktuell inline als Daten-URI (Spirale wie mindful7777) — bei Bedarf eigene SVG-Datei
- Bilingual (DE/EN) bisher nicht umgesetzt — Tool ist reines Arbeitswerkzeug für dich selbst, EN nur bei Bedarf ergänzen
