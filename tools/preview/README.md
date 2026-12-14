# Anteprime clienti AyoSiteLab

`python3 tools/preview/make_preview.py spec.json` crea `preview/<cartella>/index.html` con le foto compresse.
Vedi la docstring dello script per i campi di `spec.json`. Mai inventare città o servizi: se non sono noti, ometterli.
Le cartelle in `preview/` sono escluse dai motori di ricerca (robots.txt + meta noindex) e vanno eliminate dopo 60 giorni se il contatto non diventa cliente.

## Cosa contiene ogni anteprima
- In alto una legenda (Instagram, Facebook, TikTok, Website) e sopra ogni mockup un'etichetta che dice cosa si sta guardando: profilo Instagram, post nel feed Instagram, post sulla Pagina Facebook, post TikTok a foto (prima e dopo che si alternano, come uno slideshow nel feed Per te), homepage del sito.
- Il post Facebook usa la seconda didascalia, il post TikTok la prima.
- Accanto a ogni etichetta il pulsante "Comment on this" porta al modulo "Tell us what you think" e sceglie già la parte giusta.
- Il modulo invia le note con Web3Forms (stessa chiave del modulo contatti del sito) a info@ayositelab.com, con oggetto "Preview feedback: <attività>", il nome dell'attività e il link dell'anteprima. Il campo email è precompilato con l'email del cliente (serve per rispondere).
