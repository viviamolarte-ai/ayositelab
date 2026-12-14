# Piano editoriale del cliente

Il registro ufficiale dei post è la scheda "Piano" del foglio Google AyoSiteLab (una riga per post): il repository è pubblico, quindi qui finiscono solo la pagina e le immagini dei post. La pagina la aggiorna ogni mattina il compito "AyoSiteLab – Clienti: piano editoriale". L'email del cliente non viene scritta nella pagina.

`python3 tools/plan/make_plan.py plan.json` crea la pagina privata del cliente con tutti i suoi post (vedi la docstring per i campi).

- Indirizzo: dentro la cartella della sua anteprima, `preview/<cartella>/plan/`. Così il link che il cliente ha già resta valido e la pagina del piano ci sta accanto. Le cartelle dei contatti che diventano "Cliente" non vengono cancellate dopo 60 giorni.
- Sezioni: "Waiting for your OK" (da approvare o in modifica), "Coming up" (approvati e programmati), "Already out" (pubblicati, con il link vero al post quando c'è). In alto un calendario del mese con un pallino colorato per ogni post.
- Approvazione: il cliente può rispondere "ok" all'email di Carlo, come promette il sito, oppure premere "Looks good" / "Change something" sulla pagina. Il pulsante manda un'email via Web3Forms a info@ayositelab.com con oggetto "Plan: <attività> – <data> – APPROVED" oppure "change requested", con l'id del post e il testo della modifica.
- Stati nel foglio → pagina: Da approvare → to_approve, In modifica → changes, Approvato e Programmato → scheduled, Pubblicato → published, Annullato → cancelled (nascosto).
- In Metricool il compito crea solo BOZZE dei post approvati dal cliente, nel brand del cliente: le conferma Carlo.
- Ogni volta che lo stato di un post cambia (approvato, programmato, pubblicato), si aggiorna plan.json e si rigenera la pagina. Non inventare mai date di pubblicazione o link: "published" solo quando il post è davvero uscito.
- `example: true` mostra una striscia gialla "Example plan" (solo per le demo).
