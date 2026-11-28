# Verificare una coda X prima e dopo il salvataggio

1. Leggi account, data e fuso, testo, media e luogo nella coda. Annota l'articolo da modificare e la sua posizione. Se uno slot contiene più proposte usa un ID stabile o apri l'articolo per individuarlo con certezza.
2. Modifica solo i campi richiesti. Confronta l'anteprima con il testo completo, controlla il conteggio ponderato, la presenza di tutti gli hashtag attesi e la data. Chiudi eventuali suggerimenti automatici con i controlli del compositore prima di salvare.
3. Riapri la coda dal profilo corretto. Per ogni slot rileggi testo e hashtag, ora, allegati e luogo attesi. Controlla che ci sia una sola uscita dove ne era prevista una. Il messaggio di salvataggio è un indizio, la rilettura è la verifica.
4. Con esito ambiguo o errore temporaneo cerca prima il post per ID, orario e testo. Se è presente con un campo diverso, ripara l'articolo esistente quando autorizzato. Se l'operazione originaria risulta assente e il provider consente di riprovare, riusa lo slot effettivo. Con un limite di utilizzo segui l'indicazione del provider.

## Caso sul campo

Il 28 novembre 2026 il compositore web ha proposto un completamento per l'ultimo hashtag mentre si salvava un post programmato. Il numero di hashtag è rimasto corretto, ma una parola era cambiata. La rilettura ha mostrato la differenza. Spostare il focus fuori dal suggerimento, salvare con il controllo di conferma e rileggere la coda ha verificato testo e orari per tutti gli slot. Lo stesso compositore mostrava l'etichetta del luogo disattivata, quindi la sede pubblica è stata riportata nel testo.

## Confronto locale con Python

```powershell
python scripts/check_queue.py atteso.json osservato.json
```

I due file devono rappresentare lo stesso insieme di slot e lo stesso profilo. Compila `osservato.json` da una rilettura nativa o da un export autorizzato, partendo dai valori effettivamente visibili. Registra separatamente l'ora della rilettura e la superficie usata. Lo script accetta slot univoci nel piano e segnala duplicati o righe inattese nella rilevazione.

```json
{
  "account": "@esempio",
  "timezone": "Europe/Rome",
  "posts": [{
    "slot": "2026-12-01T19:00:00+01:00",
    "text": "Un appuntamento confermato a Torino.\n\n#Gioco #TCG #Torino",
    "asset_ids": ["foto-1"],
    "place": "Torino"
  }]
}
```

Per un luogo mancante verificato usa `null`. Quando un campo non è visibile omettilo dall'osservato. Per controllare media o luogo includili nell'atteso. `asset_ids` deve contenere gli stessi identificativi stabili e lo stesso ordine. Se puoi controllarli solo a vista, conserva quella verifica separata. Il confronto preserva testo e righe interne, uniformando terminatori di riga e spazi esterni. Codice di uscita 0 per corrispondenza, 1 per differenze, 2 per input non valido. Lo script legge i file locali.
