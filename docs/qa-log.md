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
