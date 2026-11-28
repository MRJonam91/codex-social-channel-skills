# Analisi della curva di ritenzione

Apri la curva nel pannello video, annota formato, periodo, fonte del pubblico e durata. Usa lo script solo se hai un CSV reale o due colonne ricavate fedelmente dall'export. Conserva il file sorgente. Prepara intestazione e due colonne, posizione crescente e pubblico rimasto, senza migliaia o righe riepilogative.

```powershell
python scripts/retention.py studio.csv --axis percent --duration 90
python scripts/retention.py studio-it.csv --axis seconds --delimiter ";"
```

Usa `--values ratio` per dati in cui 0,82 rappresenta l'82%. L'asse vale `percent` per percentuale della durata e `seconds` per secondi, anche se il video dura meno di 100 secondi. Il campione iniziale arriva all'ultima rilevazione nei primi 30 secondi, oppure nel primo 10% per un asse percentuale senza durata. Una finestra con meno di due punti è `null`. I valori possono superare 100 per rivisioni. I cali sono riportati in punti percentuali.

Riguarda ogni intervallo nel filmato e annota cosa succede. Un calo o un picco indica dove guardare. Verifica la causa proposta con contesto, sorgente del pubblico e video comparabili prima di cambiare il montaggio.
