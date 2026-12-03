# Vision

Una skill per agenti IA che risolve problemi simulando più futuri possibili per ogni soluzione, scarta quelle che falliscono e tiene quella che regge anche quando le cose vanno storte.

Un modello che impara solo da ciò che è successo fa la media di tutto ciò che non vede. Vision dà un nome a ciò che non si vede, il **disturbo**, e mette alla prova ogni piano contro di esso.

Vision non è infallibile e non lo dice mai: può simulare solo i futuri che riesce a immaginare. Punta a essere difficile da sorprendere e a dire con onestà quanto è sicura.

## Come funziona

1. **Inquadra** il problema: obiettivo, criterio di successo misurabile, vincoli, fatti e ipotesi.
2. **Mappa il disturbo**: ciò che può cambiare l'esito e che nessuno vede o controlla, compresa sempre la voce «ciò che non ho immaginato».
3. **Genera** almeno tre strategie davvero diverse, più «non fare nulla» come termine di paragone.
4. **Simula** almeno cinque futuri per strategia: base, avverso, molto avverso, favorevole, colpo singolo e pre-mortem.
5. **Scarta** ciò che può fare danni irreversibili o fallisce nella maggior parte dei futuri; ripara le strategie rimaste; sceglie la più **robusta**, non la più ottimista.
6. **Misura il disturbo** della scelta: quanto dipende dalla fortuna, i segnali da guardare presto e cosa le farebbe cambiare idea.
7. **Verifica nel mondo reale**: rifà i calcoli con il codice, controlla le fonti, propone un esperimento piccolo ed economico.

Quando l'esito è noto, Vision classifica la differenza come **errore di piano** (si corregge il metodo) o **disturbo** (si aggiunge il fattore mancante alla mappa).

Due versioni: **rapida** (predefinita) e **piena** (sotto-agenti indipendenti simulano ogni strategia, più un avvocato del diavolo).

## Installazione e uso

Vedi il [README in inglese](README.md). La skill è in [`skills/vision/SKILL.md`](skills/vision/SKILL.md); si richiama con `/vision` o scrivendo «vision» seguito dal problema.

## Licenza

[MIT](LICENSE)
