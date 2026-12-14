# Anteprime clienti AyoSiteLab

`python3 tools/preview/make_preview.py spec.json` crea `preview/<cartella>/index.html` con le foto compresse.
Vedi la docstring dello script per i campi di `spec.json`. Mai inventare città o servizi: se non sono noti, ometterli.
Le cartelle in `preview/` sono escluse dai motori di ricerca (robots.txt + meta noindex) e vanno eliminate dopo 60 giorni se il contatto non diventa cliente.
