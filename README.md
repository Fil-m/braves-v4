# Infinity Braves - Screening

Eine Seite, drei Sprachen: Deutsch, English, Ukrainian. 40 Fragen, 9 Bereiche.
Kostenlos, anonym, ohne Speicherung.

Dateien:

| Datei | Inhalt |
|---|---|
| `index.html` | der Test (eine Seite, Sprachumschalter DE/EN/UK) |
| `impressum.html` | Impressum, Datenschutz, Privacy (DE/EN/UK) |
| `assets/fonts.css`, `assets/fonts/*.woff2` | lokaler Font Outfit (keine Google-Anfragen) |
| `assets/qr-telegram.png` | lokaler QR-Code |
| `build.py` | erzeugt `index.html` (Quelle: eingebettete Fragenliste) |

## Aufbau

| Bereich | Fragen | max. Punkte |
|---|---|---|
| ADHS | 1-5 | 15 |
| Autismus-Spektrum | 6-10 | 15 |
| Dyslexie | 11-15 | 15 |
| Dyskalkulie | 16-20 | 15 |
| Dyspraxie | 21-24 | 12 |
| Trauma / C-PTSD | 25-28 | 12 |
| Angststoerung | 29-32 | 12 |
| Zwangsstoerung | 33-36 | 12 |
| Sensorik | 37-40 | 12 |

## Auswertung

Antworten: Nein = 1, Manchmal = 2, Ja = 3.

Gewertet wird nicht die Summe, sondern die **Zahl der mit "Ja" beantworteten Fragen**
(so zaehlen auch ASRS, AQ-10 und PC-PTSD-5):

- **Starke Hinweise**: mindestens 60 Prozent der Fragen im Block mit "Ja"
  (5 Fragen: 3, 4 Fragen: 3)
- **Hinweise vorhanden**: mindestens 2 mal "Ja" oder mindestens 60 Prozent "Ja/Manchmal"
- **Geringe Hinweise**: alles darunter

Angelehnt an:

| Bereich | Referenz |
|---|---|
| ADHS | ASRS-v1.1, Part A (4 von 6) |
| Autismus | AQ-10 (6 von 10) |
| Trauma | PC-PTSD-5 (3 von 5) |
| Angst | GAD-7 (ab 10 von 21) |
| Zwang | OCI-R (ab 21 von 72) |
| Dyslexie | Adult Dyslexia Checklist |
| Dyspraxie | ADC (Erwachsene) |
| Dyskalkulie | kein kurzes validiertes Instrument, Schwelle vorlaeufig |
| Sensorik | GSQ, oberes Quartil |

**Der Test selbst ist nicht validiert.** Die Schwellen sind an die Zaehlregeln der
genannten Screenings angelehnt, aber nicht an einer klinischen Stichprobe geprueft.
Das steht auch auf der Seite selbst (Abschnitt "Warum diese Schwellen?").

## Naechster Schritt fuer echte Validierung

1. 100+ Personen fuellen den Test aus.
2. Bei einem Teil liegt spaeter eine klinische Diagnose vor.
3. Sensitivitaet und Spezifitaet berechnen, Schwellen verschieben.

## Lokal

```bash
python -m http.server 8765
# http://localhost:8765/index.html
```

Funktioniert auch per Doppelklick (file://), weil nichts nachgeladen wird.
