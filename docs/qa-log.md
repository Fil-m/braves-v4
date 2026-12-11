# QA-Log: unabhaengige Pruefung des Screenings

Alle Pruefungen wurden von einem separaten Agentenprozess durchgefuehrt
(Hermes, Modell deepseek-v4-flash, Tools file+terminal, ohne Schreibrechte).
Die Berichte sind hier zusammengefasst; die Rohprotokolle wurden nicht versioniert.

## Runde 1 - FAIL

Blockierend:

1. Deutsche Texte mit ASCII-Ersatzschreibung (Vorlaeufige, Fuer, unabhaengig, Staatsangehoerigkeit).
2. Tabelle "Methode, Quellen und Grenzen" war fuer alle drei Sprachen deutsch -
   englische und ukrainische Nutzer sahen deutsche Zellen unter lokalisierten Ueberschriften.

Weitere Befunde:

3. GAD-7: die mittlere Stufe (10-14) war nicht erreichbar, 12 Punkte wurden als "Auffaellig" ausgegeben,
   obwohl die Fusszeile "10-14 mittel" nennt.
4. PC-PTSD-5: bei "kein Trauma" fehlte die Punktanzeige (0 von 5), obwohl die Quelle "score 0" vorgibt.
5. Druck: Browser entfernen Hintergruende, markierte Antworten konnten auf Papier wie unmarkiert aussehen.
6. Ukrainische Tippfehler in den vorlaeufigen Items ("зтрачаєш", fehlendes Komma).
7. Uneinheitliche Anrede (du und Sie gemischt).
8. Vorlaeufige deutsche Items im Telegrammstil, waehrend EN/UK vollstaendige Saetze sind.

## Runde 2 - 6 von 7 behoben, drei Sie-Formen uebersehen

## Runde 3 - PASS

Bestaetigt: keine Grossschreibung von Sie/Ihnen/Ihre/Ihrer in deutschen Strings,
keine ASCII-Umlaute, 47 Items, keine externen Hosts, kein localStorage/fetch.

## Was daraus im Produkt blieb

- Die Methodentabelle wird aus einer Sprachmap gebaut, nicht mehr hart kodiert.
- GAD-7: 0-4 unauffaellig, 5-9 Grenzbereich, 10+ auffaellig; die offiziellen Baender stehen weiter in der Fusszeile.
- PC-PTSD-5 zeigt bei fehlendem Trauma "0 von 5" und den Hinweis "nicht zutreffend".
- Druck erzwingt die Darstellung markierter Antworten (print-color-adjust:exact).
- Einheitliche du-Anrede in allen deutschen Texten.

## Runde 12 - PASS

Pruefer: unabhaengiges QA-Programm (nur lesend). Geprueft und behoben:
- PC-PTSD-5: Zeitfenster "In den letzten 4 Wochen" steht als eigener Absatz zwischen
  Gate-Frage und den fuenf Symptomfragen.
- Auto-Antworten ueberleben den Sprachwechsel (Status in AUTO, nicht im DOM) und werden
  beim Wechsel auf "Ja" geloescht.
- GAD-7 zeigt die Schwellen 5 / 10 / 15 statt einer einzelnen Schwelle.
- Altersauswahl hat einen leeren Default; ohne Auswahl bleibt der Test verborgen.
- Gleichstellung: GdB 30/40 nur im Arbeitsleben, Antrag bei der Bundesagentur fuer Arbeit,
  kein Anspruch auf alle Nachteilsausgleiche.
- Impressum ohne Telefonnummer, Seite auf noindex gesetzt.
- README und Repository-Beschreibung auf 29 Fragen / 4 Bloecke aktualisiert.
Ergebnis: alle sechs Punkte behoben, VERDICT: PASS.

## Runde 13 - PASS nach Nachbesserung

Gepruefter Stand: Commit 790888a. Methode: statische Pruefung plus echtes DOM-Laufen
in Chromium (headless, Playwright) mit den Szenarien Nein->Ja, Ja->Nein, Sprachwechsel,
alle 23 uebrigen Fragen vorab beantwortet.

- Reihenfolge in update(): gateUpdate() laeuft jetzt vor answeredCount(); es gibt keine
  zweite, spaetere Zaehlung mehr (BP 536-544 / IX 378-386).
- Der Fehler ist reproduzierbar behoben: nach Nein->Ja steht der Zaehler auf 24/29 und
  das Ergebnis wird verborgen, statt faelschlich 0/5 anzuzeigen.
- ageChange() ruft update() bei jeder Aenderung auf; unter 18 bleibt der Ergebnisbutton
  gesperrt und die Ergebnisse verborgen.
- Regression der vier Auswertungen ohne Befund: ASRS 4/6, AQ-10 inkl. Umkehrung 6/10,
  GAD-7 5/10/15, PC-PTSD-5 4/5. Unbeantwortete Fragen zaehlen nicht als 0.
- index.html ist byte-identisch zum Ergebnis von build.py.
- Punkt 6 (Telefonnummer) war der einzige Beanstandungspunkt: ein temporaeres
  Hilfsskript enthielt die Nummer im Arbeitsverzeichnis. Skript geloescht, Nummer
  danach weder im Arbeitsbaum noch in der Git-Historie vorhanden.
VERDICT: PASS.
