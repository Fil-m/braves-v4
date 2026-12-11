# Infinity Braves — Screening

Eine Seite, drei Sprachen (Deutsch, English, Українська). Kostenlos, anonym, ohne Speicherung.
**47 Fragen, 8 Bereiche.**

Live: https://fil-m.github.io/braves-v4/

## Aufbau

| Bereich | Fragen | Grundlage | Schwelle |
|---|---|---|---|
| ADHS | 6 | ASRS-v1.1, Teil A (Kessler et al. 2005) | 4 von 6 markierten Antworten |
| Autismus-Spektrum | 10 | AQ-10 (Allison et al. 2012, NICE CG142) | 6 von 10 Punkten |
| Angststörung | 7 | GAD-7 (Spitzer et al. 2006) | 5-9 leicht, 10-14 mittel, 15-21 schwer |
| Trauma / PTBS | 1 + 5 | PC-PTSD-5 (Prins et al. 2015, VA), Zeitfenster letzte 4 Wochen | 4 von 5 "Ja" |
| Dyslexie | 5 | eigene Fragen | vorläufig: 3 von 5 |
| Dyskalkulie | 5 | eigene Fragen | vorläufig: 3 von 5 |
| Dyspraxie | 4 | eigene Fragen | vorläufig: 3 von 4 |
| Sensorik | 4 | eigene Fragen | vorläufig: 3 von 4 |

PC-PTSD-5 bildet PTBS nach DSM-5 ab, nicht die komplexe PTBS (ICD-11) - das steht auch im Ergebnis.

Die ersten vier Bereiche verwenden die Originalinstrumente (englischer Wortlaut) mit den dort
veröffentlichten Auswertregeln. Die deutschen und ukrainischen Fassungen sind eigene Übersetzungen
und **nicht validiert**; verbindlich ist das englische Original.

## Dateien

| Datei | Inhalt |
|---|---|
| `index.html` | der Test (generiert, nicht direkt bearbeiten) |
| `build.py` | erzeugt `index.html` aus den eingebetteten Fragen |
| `impressum.html` | Impressum, Datenschutz, Privacy (DE/EN/UK) |
| `assets/fonts.css`, `assets/fonts/*.woff2` | lokaler Font Outfit, keine Google-Anfragen |
| `assets/qr-telegram.png` | lokaler QR-Code |
| `assets/items_provisional.json` | die 18 eigenen Fragen (Quelle fuer `build.py`) |

## Zielgruppe

Erwachsene ab 18 Jahren. ASRS, AQ-10, GAD-7 und PC-PTSD-5 sind nicht fuer Kinder und
Jugendliche validiert. Die Seite fragt das Alter ab und zeigt bei "unter 18" einen Hinweis
auf Kinder- und Jugendpsychiatrie, SPZ oder Kinderarzt, statt den Test freizugeben.

## Auswertung

Jedes Instrument behaelt seine eigene Logik:

- **ASRS-v1.1 A**: 1 Punkt pro markierter Antwort (Items 1-3: Manchmal/Oft/Sehr oft; Items 4-6: Oft/Sehr oft), ab 4 positiv.
- **AQ-10**: 1 Punkt fuer "stimme zu" bei 1, 7, 8, 10 und fuer "stimme nicht zu" bei 2, 3, 4, 5, 6, 9; ab 6 Abklärung.
- **GAD-7**: Summe 0-21.
- **PC-PTSD-5**: Eingangsfrage; bei "Nein" wird der Block nicht gewertet. Ab 4 von 5 positiv.
- **Eigene Bereiche**: 3 von 5 bzw. 3 von 4 "Ja" (die real möglichen Werte; die Anzeige nennt
  die konkrete Zahl, nicht "60 Prozent"), ausdrücklich als vorläufig markiert.

Die Ergebnisse zeigen Punkte, Schwelle und eine Stufe - keine prozentualen Balken, weil ein
Prozentwert bei diesen Instrumenten keine Schwere oder Wahrscheinlichkeit bedeutet. Ein Ergebnis
unter der Schwelle schließt Besonderheiten nicht aus; das steht unter jedem Ergebnis. Ein Diagnose
allein gibt keine Rechte: GdB wird separat beantragt, Schutzrechte greifen ab GdB 50 bzw. mit
Gleichstellung ab GdB 30, Therapie nur bei Indikation und Genehmigung.

## Bauen

```bash
python build.py          # schreibt index.html
python -m http.server 8765
```

## Quellen und Lizenzen

- ASRS-v1.1: Kessler RC et al. (2005), Psychological Medicine 35(2):245-256. WHO / Harvard. Frei fuer klinische und Forschungsnutzung mit Quellenangabe.
- AQ-10: Allison C, Auyeung B, Baron-Cohen S (2012), JAACAP 51(2):202-212. Autism Research Centre, Cambridge. Frei fuer Non-Profit-Nutzung.
- GAD-7: Spitzer RL et al. (2006), Archives of Internal Medicine 166(10):1092-1097. Freie Nutzung mit Quellenangabe.
- PC-PTSD-5: Prins A et al. (2015), US Department of Veterans Affairs. Public Domain.

## Nächster Schritt: echte Validierung

1. 100+ Personen fuellen den Test aus.
2. Bei einem Teil liegt spaeter eine klinische Diagnose vor.
3. Sensitivität und Spezifität berechnen, Schwellen der eigenen Bereiche verschieben.

Bis dahin sind die eigenen Bereiche ausdrücklich als vorläufig gekennzeichnet — auf der Seite
selbst und im Ergebnis.
