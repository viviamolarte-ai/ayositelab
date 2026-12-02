"""Calendario di dicembre 2026 di AyoSiteLab: spec delle grafiche e testi dei post.
Uso: python3 specs/dicembre-2026.py  ->  specs/<post>.json e specs/dicembre-2026-testi.json"""
import json, os

H = os.path.dirname(os.path.abspath(__file__))
CTA = {"type": "cta"}
HT = "#smallbusiness #webdesign #socialmediamarketing #sitiweb #piccoleimprese"

P = []


def post(id, date, pillar, slug, rubric, slides, en, it, fb_en, fb_it, title, ht=HT, label=None, size=None):
    spec = {"post": slug, "rubric": rubric, "slides": slides}
    if label:
        spec["label"] = label
    elif rubric == "behind":
        spec["label"] = "Behind the lab"
    if size or id >= 14:  # dal post 14: versione piu piena (Carlo, 1/12)
        spec["size"] = "big"
    json.dump(spec, open(os.path.join(H, slug + ".json"), "w"), indent=1, ensure_ascii=False)
    P.append(dict(id=id, date=date, pillar=pillar, slug=slug, n=len(slides), en=en, it=it, fb_en=fb_en, fb_it=fb_it, title=title, hashtags=ht))


post(5, "2026-12-04", "Domande frequenti", "faq-computer", "faq", [
    {"type": "cover", "title": "Do I need to be good *with computers?*"},
    {"type": "text", "eyebrow": "Short answer", "title": "*No.*", "text": "You send photos and a couple of lines by email, even from your phone. To approve, you just reply."},
    {"type": "list", "title": "What you *never* have to do.", "items": ["Learn a new app", "Design the graphics", "Write the captions", "Choose the hashtags", "Remember to post on time"]},
    CTA],
    "Do you need to be good with computers to have a website and active socials? No.\n\nYou send photos and a couple of lines by email, even from your phone. We prepare the website update and the posts. To approve, you just reply.\n\nFree quote at ayositelab.com (link in bio).",
    "Serve essere bravi con il computer per avere un sito e dei social sempre attivi? No.\n\nMandi foto e due righe per email, anche dal telefono. Noi prepariamo l'aggiornamento del sito e i post. Per approvare basta una risposta.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "What would you ask us before starting?", "Cosa ci chiederesti prima di cominciare?",
    "Do I need to be good with computers? No.")

post(6, "2026-12-05", "I pacchetti", "pacchetti-tre-modi", "packages", [
    {"type": "cover", "title": "Three ways to *join the circle.*", "sub": "Three packages, one circle.", "prices": ["from €290", "from €490", "from €49/month"]},
    {"type": "package", "name": "Showcase Website", "price": "from €290", "text": "One page that looks great on mobile too.", "items": ["Your services", "Photos of your work", "Contacts and WhatsApp", "Map", "First draft in a few days"]},
    {"type": "package", "badge": "Most popular", "name": "Website + Social", "price": "from €490", "items": ["A multi-page website", "Instagram set up", "Facebook set up", "Your first posts ready to go", "A quote request form"]},
    {"type": "package", "name": "Always Up to Date", "price": "from €49/month", "items": ["Posts every week", "Website kept up to date", "You approve with a message", "Cancel anytime"]},
    CTA],
    "Three ways to join the circle.\n\nA Showcase Website from €290: one page that looks great on mobile too. Website + Social from €490: a multi-page website with Instagram and Facebook set up in the same style. Always Up to Date from €49 a month: posts every week and a website kept fresh, approved by you with a message.\n\nFree, no-obligation quote at ayositelab.com (link in bio).",
    "Tre modi per entrare nel cerchio.\n\nSito Vetrina da 290 €: una pagina che si vede bene anche sul telefono. Sito + Social da 490 €: un sito di più pagine con Instagram e Facebook impostati nello stesso stile. Sempre Aggiornato da 49 € al mese: post ogni settimana e sito sempre in ordine, approvati da te con un messaggio.\n\nPreventivo gratuito e senza impegno su ayositelab.com (link in bio).",
    "Which one fits your business best?", "Quale si adatta meglio alla tua attività?",
    "Three ways to join the circle: websites and social media")

post(7, "2026-12-06", "Prima e dopo / curiosità", "curiosita-ayo-gioia", "behind", [
    {"type": "cover", "eyebrow": "Did you know?", "title": "Ayo is a Yoruba word *that means joy.*"},
    {"type": "text", "eyebrow": "Why Ayo", "title": "A website *you enjoy.*", "text": "That's what we want to give you: not one more thing to worry about."},
    {"type": "text", "eyebrow": "Why Lab", "title": "People and AI, *working together.*", "text": "We work like a laboratory. And a real person checks everything before it goes live."},
    CTA],
    "Did you know? Ayo is a Yoruba word that means joy.\n\nThat's what we want to give you: a website you enjoy, not one more thing to worry about. And Lab? Because we work like a laboratory, with people and artificial intelligence experimenting together.\n\nayositelab.com (link in bio).",
    "Lo sapevi? Ayo è una parola yoruba che vuol dire gioia.\n\nÈ quello che vogliamo darti: un sito che ti dà gioia, non un pensiero in più. E Lab? Perché lavoriamo come un laboratorio, con persone e intelligenza artificiale che sperimentano insieme.\n\nayositelab.com (link in bio).",
    "What does your business name mean?", "Che cosa significa il nome della tua attività?",
    "Ayo means joy: the story behind our name",
    "#branding #smallbusiness #webdesign #sitiweb #piccoleimprese")

post(8, "2026-12-10", "Dal portfolio: i social", "social-allyoucanwedding", "social", [
    {"type": "cover", "image": "../media/ayw-post-novembre.jpg", "title": "Weddings, *on social.*", "sub": "AllYouCanWedding, one of our own projects."},
    {"type": "text", "eyebrow": "The look", "title": "One template, *every post.*", "text": "The same colours and style on every post, so the page is recognisable at a glance."},
    {"type": "list", "title": "How the page *keeps going.*", "items": ["Three posts a week", "Instagram, Facebook and TikTok", "Real wedding photos, used with permission", "Each network in its own format", "Every post approved first"]},
    {"type": "cta", "title": "Want your page *to keep going?*"}],
    "A wedding page that keeps going, three times a week.\n\nAllYouCanWedding is one of our own projects. Its Instagram, Facebook and TikTok share one recognisable template, use real wedding photos with permission, and every post is approved before it goes out.\n\nWant the same rhythm for your business? Free quote at ayositelab.com (link in bio).",
    "Una pagina di matrimoni che non si ferma, tre volte a settimana.\n\nAllYouCanWedding è uno dei nostri progetti. Instagram, Facebook e TikTok hanno un solo stile riconoscibile, usano foto vere dei matrimoni con il permesso degli sposi, e ogni post viene approvato prima di uscire.\n\nVuoi lo stesso ritmo per la tua attività? Preventivo gratuito su ayositelab.com (link in bio).",
    "How often does your page post today?", "Quanto spesso pubblica oggi la tua pagina?",
    "Social media for a wedding services brand: AllYouCanWedding")

post(9, "2026-12-11", "Domande frequenti", "faq-ai-pubblica", "faq", [
    {"type": "cover", "title": "Does the AI *publish on its own?*"},
    {"type": "text", "eyebrow": "Short answer", "title": "*Never.*", "text": "We suggest texts and posts, you review them and decide. Nothing goes live without your OK."},
    {"type": "list", "title": "Who does *what.*", "items": ["AI drafts texts and graphics", "A person checks every detail", "You read the preview", "You reply yes, or ask for changes", "Only then does it go live"]},
    CTA],
    "Does the AI publish on its own? Never.\n\nOur team works with AI to draft texts and graphics, a person checks every detail, and you get a preview. Nothing goes live until you reply with a yes.\n\nFree quote at ayositelab.com (link in bio).",
    "L'intelligenza artificiale pubblica da sola? Mai.\n\nLa nostra squadra lavora con l'AI per preparare testi e grafiche, una persona controlla ogni dettaglio e tu ricevi un'anteprima. Non esce niente finché non rispondi di sì.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "Would you let an AI post for you?", "Lasceresti pubblicare un'AI al posto tuo?",
    "Does the AI publish on its own? Never.",
    "#artificialintelligence #smallbusiness #socialmediamarketing #sitiweb #piccoleimprese")

post(10, "2026-12-12", "I pacchetti", "pacchetto-vetrina", "packages", [
    {"type": "cover", "title": "A website that *works on mobile.*", "sub": "Showcase Website.", "prices": ["from €290"]},
    {"type": "package", "name": "Showcase Website", "price": "from €290", "text": "One page, everything that matters.", "items": ["Your services", "Photos of your work", "Contacts and WhatsApp", "Map", "First draft in a few days"]},
    {"type": "text", "eyebrow": "Who it's for", "title": "For those *just starting out.*", "text": "A clear page with what you do and how to reach you. Your first draft arrives within a few days."},
    CTA],
    "A website that works on mobile, from €290.\n\nThe Showcase Website is one clear page with your services, photos of your work, contacts, WhatsApp and a map. The first draft arrives within a few days, and it goes live as soon as you approve it.\n\nFree, no-obligation quote at ayositelab.com (link in bio).",
    "Un sito che funziona sul telefono, da 290 €.\n\nIl Sito Vetrina è una pagina chiara con i tuoi servizi, le foto dei tuoi lavori, i contatti, WhatsApp e la mappa. La prima bozza arriva in pochi giorni e va online appena la approvi.\n\nPreventivo gratuito e senza impegno su ayositelab.com (link in bio).",
    "Does your business have a website yet?", "La tua attività ha già un sito?",
    "Showcase Website from €290: a one-page site for your business")

post(11, "2026-12-13", "Prima e dopo / curiosità", "curiosita-due-formati", "behind", [
    {"type": "cover", "eyebrow": "Did you know?", "title": "Every post is made *in two shapes.*"},
    {"type": "text", "eyebrow": "For the feed", "title": "*4:5* for Instagram and Facebook.", "text": "A vertical post takes up more of the screen than a square one."},
    {"type": "text", "eyebrow": "For vertical video", "title": "*9:16* for TikTok, Shorts and stories.", "text": "Full screen on the phone, with the text kept away from the buttons."},
    CTA],
    "Behind the lab: every post we make comes in two shapes.\n\n4:5 for the Instagram and Facebook feed, where a vertical post takes up more of the screen. 9:16 for Shorts, TikTok and stories, full screen, with the text kept clear of the app's buttons. Same content, adapted to each platform.\n\nayositelab.com (link in bio).",
    "Dietro le quinte: ogni post che facciamo nasce in due formati.\n\n4:5 per il feed di Instagram e Facebook, dove un post verticale occupa più spazio sullo schermo. 9:16 per Shorts, TikTok e storie, a tutto schermo, con i testi lontani dai pulsanti dell'app. Lo stesso contenuto, adattato a ogni piattaforma.\n\nayositelab.com (link in bio).",
    "Did you know posts have different sizes?", "Sapevi che i post hanno misure diverse?",
    "Why every post is made in two shapes: 4:5 and 9:16",
    "#socialmediatips #contentcreation #smallbusiness #socialmedia #piccoleimprese")

post(12, "2026-12-14", "Dal portfolio", "portfolio-allyoucanwedding", "portfolio", [
    {"type": "cover", "image": "lavori-allyoucanwedding.jpg", "url": "allyoucan.wedding", "title": "Weddings, *all in one place.*"},
    {"type": "text", "eyebrow": "The project", "title": "Music, photos, flowers *and more.*", "text": "AllYouCanWedding is one of our own projects: wedding services with one contact for everything."},
    {"type": "list", "title": "What the site *does.*", "items": ["Presents every service", "Shows real wedding photos", "Explains the ready-made packages", "Makes getting in touch easy", "Looks great on mobile"]},
    {"type": "cta", "title": "Want a website *that works?*"}],
    "One website for every wedding service.\n\nAllYouCanWedding is one of our own projects: music, photography, flowers and more, with one contact for everything. The site presents every service, shows real weddings and explains the ready-made packages, and it looks great on mobile.\n\nFree quote at ayositelab.com (link in bio).",
    "Un solo sito per tutti i servizi del matrimonio.\n\nAllYouCanWedding è uno dei nostri progetti: musica, foto, fiori e altri servizi, con un solo referente per tutto. Il sito presenta ogni servizio, mostra matrimoni veri e spiega i pacchetti pronti, e si vede bene anche sul telefono.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "What should a good website show first?", "Cosa dovrebbe mostrare per prima cosa un buon sito?",
    "From the portfolio: the AllYouCanWedding website")

post(13, "2026-12-15", "Consiglio pratico", "consiglio-foto-vere", "tip", [
    {"type": "cover", "num": "02", "title": "Real photos *beat stock photos.*"},
    {"type": "text", "eyebrow": "Why it matters", "title": "People want to see *your work.*", "text": "A photo of a job you actually did says more than any picture downloaded from the web.", "visual": "stock-vs-real"},
    {"type": "list", "title": "Five photos *worth taking.*", "items": ["Before and after", "Your workspace", "Your tools or materials", "A detail up close", "You at work, if you like"]},
    {"type": "cta", "title": "We turn your photos *into posts.*", "text": "Website and socials, updated together.\nFree, no-obligation quote."}],
    "Tip: real photos beat stock photos.\n\nPeople want to see your work, not a picture downloaded from the web. Before and after, your workspace, your tools, a detail up close: a phone photo of something you really did is worth more than a perfect image that isn't yours.\n\nSend them to us and we turn them into posts. ayositelab.com (link in bio).",
    "Consiglio: le foto vere battono le foto di repertorio.\n\nLe persone vogliono vedere il tuo lavoro, non un'immagine scaricata dal web. Prima e dopo, il tuo spazio di lavoro, i tuoi attrezzi, un dettaglio da vicino: una foto fatta col telefono a un lavoro vero vale più di un'immagine perfetta che non è tua.\n\nMandacele e le trasformiamo in post. ayositelab.com (link in bio).",
    "Which photo of your work would you post first?", "Quale foto del tuo lavoro pubblicheresti per prima?",
    "Real photos beat stock photos: a tip for small businesses",
    "#smallbusinesstips #photography #socialmediatips #sitiweb #piccoleimprese", size="big")

post(14, "2026-12-16", "Come gira il cerchio", "cerchio-02-creiamo", "circle", [
    {"type": "cover", "step": 2, "title": "Then *we create everything.*", "sub": "Step 02 of the circle."},
    {"type": "text", "eyebrow": "Step 02", "title": "One email, *every format.*", "visual": "email-formats", "text": "Your email becomes a website update and a post made for each social network: the right format, text and design for each one."},
    {"type": "list", "title": "What we *prepare.*", "items": ["A new project in your website gallery", "A post for Instagram", "A post for Facebook", "A vertical version for Shorts", "Texts in English and Italian, if you want"]},
    {"type": "steps", "active": 2, "title": "Next: *you approve.*"},
    CTA],
    "Step 02 of the circle: we create everything.\n\nYour email becomes a new project in your website gallery and a post made for each social network, with the right format, text and design for each one. You don't have to open an app or choose a hashtag.\n\nFree quote at ayositelab.com (link in bio).",
    "Passo 02 del cerchio: creiamo tutto noi.\n\nLa tua mail diventa un nuovo progetto nella galleria del sito e un post pensato per ogni social, con il formato, il testo e la grafica giusti per ciascuno. Non devi aprire nessuna app né scegliere un hashtag.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "Which part of posting takes you the most time?", "Quale parte della pubblicazione ti porta via più tempo?",
    "Step 02: one email becomes a website update and posts")

post(15, "2026-12-17", "Dal portfolio: i social", "social-calcioallday", "social", [
    {"type": "cover", "image": "../media/cad-anteprima.jpg", "title": "Football, *every day on social.*", "sub": "CalcioAllDay, one of our own projects."},
    {"type": "text", "eyebrow": "The design", "title": "Different content, *different look.*", "visual": "four-looks", "text": "Previews, results, articles and match reports each have their own design, so followers recognise them at a glance."},
    {"type": "list", "title": "What keeps it *on schedule.*", "items": ["A post every day", "Fixed times for each type of content", "Instagram, Facebook and TikTok", "Vertical versions made for TikTok", "Every post leads back to the website"]},
    {"type": "cta", "title": "Want a page *that never goes quiet?*"}],
    "A football page that posts every day.\n\nCalcioAllDay is one of our own projects. Previews, results, articles and match reports each have their own design and a fixed time, with vertical versions made for TikTok. Every post leads back to the website.\n\nWant a page that never goes quiet? Free quote at ayositelab.com (link in bio).",
    "Una pagina di calcio che pubblica ogni giorno.\n\nCalcioAllDay è uno dei nostri progetti. Anteprime, risultati, articoli e cronache hanno ognuno la sua grafica e il suo orario fisso, con le versioni verticali pensate per TikTok. Ogni post riporta al sito.\n\nVuoi una pagina che non si ferma mai? Preventivo gratuito su ayositelab.com (link in bio).",
    "How do your followers recognise your posts?", "Come fanno i tuoi follower a riconoscere i tuoi post?",
    "Social media every day: the CalcioAllDay project")

post(16, "2026-12-18", "Domande frequenti", "faq-tempi", "faq", [
    {"type": "cover", "title": "How long *does it take?*"},
    {"type": "text", "eyebrow": "Short answer", "title": "*A few days.*", "visual": "timeline", "text": "The first draft arrives within a few days. Your website goes live as soon as you approve texts and photos."},
    {"type": "list", "title": "What *speeds it up.*", "items": ["Your logo, if you have one", "A few photos of your work", "Your opening hours", "Your contacts", "The services you want to show"]},
    CTA],
    "How long does it take? A few days.\n\nThe first draft of your website arrives within a few days, and it goes live as soon as you approve texts and photos. Having your logo, a few photos, your opening hours and your contacts ready makes it even quicker.\n\nFree quote at ayositelab.com (link in bio).",
    "Quanto ci vuole? Pochi giorni.\n\nLa prima bozza del sito arriva in pochi giorni e va online appena approvi testi e foto. Se hai già pronti il logo, qualche foto, gli orari e i contatti, si fa ancora prima.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "What's stopping you from starting your website?", "Cosa ti frena dal fare il tuo sito?",
    "How long does a website take? First draft in a few days.")

post(17, "2026-12-19", "I pacchetti", "pacchetto-sito-social", "packages", [
    {"type": "cover", "title": "Website and socials, *ready together.*", "sub": "Website + Social.", "prices": ["from €490"]},
    {"type": "package", "badge": "Most popular", "name": "Website + Social", "price": "from €490", "items": ["A multi-page website", "Instagram set up", "Facebook set up", "Your first posts ready to go", "A quote request form"]},
    {"type": "text", "eyebrow": "Why together", "title": "One look, *everywhere.*", "visual": "one-look", "text": "Website, Instagram and Facebook share the same colours and style, so customers recognise you wherever they find you."},
    CTA],
    "Website and socials, ready together, from €490.\n\nOur most popular package: a multi-page website, Instagram and Facebook set up in the same style, your first posts ready to go and a quote request form. One look, wherever customers find you.\n\nFree, no-obligation quote at ayositelab.com (link in bio).",
    "Sito e social, pronti insieme, da 490 €.\n\nIl pacchetto più scelto: un sito di più pagine, Instagram e Facebook impostati nello stesso stile, i primi post pronti e un modulo per le richieste di preventivo. Un'unica immagine, ovunque ti trovino i clienti.\n\nPreventivo gratuito e senza impegno su ayositelab.com (link in bio).",
    "Do your website and socials look alike today?", "Oggi il tuo sito e i tuoi social si somigliano?",
    "Website + Social from €490: one look everywhere")

post(18, "2026-12-20", "Prima e dopo / curiosità", "curiosita-due-lingue", "behind", [
    {"type": "cover", "eyebrow": "Behind the lab", "title": "Why we write *in two languages.*", "visual": "bubbles"},
    {"type": "text", "eyebrow": "Our posts", "title": "English first, *Italian right after.*", "visual": "caption-two", "text": "We speak to people in Italy and abroad, and we make websites and socials in both languages."},
    {"type": "text", "eyebrow": "Your business", "title": "Your customers *may not speak Italian.*", "visual": "welcome", "text": "If you work with tourists or clients from abroad, your website can speak their language too."},
    CTA],
    "Behind the lab: why our posts are in two languages.\n\nWe speak to people in Italy and abroad, so we write in English first and Italian right after. We can do the same for you: if you work with tourists or foreign customers, your website and socials can speak their language too.\n\nayositelab.com (link in bio).",
    "Dietro le quinte: perché i nostri post sono in due lingue.\n\nParliamo a persone in Italia e all'estero, quindi scriviamo prima in inglese e subito dopo in italiano. Possiamo farlo anche per te: se lavori con turisti o clienti stranieri, il tuo sito e i tuoi social possono parlare anche la loro lingua.\n\nayositelab.com (link in bio).",
    "Do you have customers from abroad?", "Hai clienti che arrivano dall'estero?",
    "Why we write in English and Italian",
    "#multilingual #smallbusiness #webdesign #sitiweb #piccoleimprese")

post(19, "2026-12-21", "Dal portfolio", "portfolio-crescendobooks", "portfolio", [
    {"type": "cover", "image": "lavori-crescendobooks.jpg", "url": "crescendobooks.it", "title": "Books for young readers, *online.*"},
    {"type": "text", "eyebrow": "The project", "title": "A publisher *for children.*", "visual": "shelf", "text": "Crescendo Books is one of our own projects: books for children and young readers, workbooks and resources for teachers."},
    {"type": "list", "title": "Inside *the bookshelf.*", "items": ["Presents every book", "Shows the right age for each one", "Offers a free colouring page", "Links to where to buy", "Easy to browse on the phone"]},
    {"type": "cta", "title": "Got something *to show online?*"}],
    "A website for a children's publisher.\n\nCrescendo Books is one of our own projects: books for children and young readers, workbooks and resources for teachers. The site presents every book with the right age, offers a free colouring page and links straight to where to buy.\n\nFree quote at ayositelab.com (link in bio).",
    "Un sito per una casa editrice per bambini e ragazzi.\n\nCrescendo Books è uno dei nostri progetti: libri per bambini e ragazzi, quaderni e materiali per gli insegnanti. Il sito presenta ogni libro con l'età giusta, offre un disegno da colorare gratis e porta dritto a dove comprarlo.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "What's the first thing a customer looks for on your site?", "Qual è la prima cosa che un cliente cerca sul tuo sito?",
    "From the portfolio: the Crescendo Books website")

post(20, "2026-12-22", "Consiglio pratico", "consiglio-contatti", "tip", [
    {"type": "cover", "num": "03", "title": "Make contacting you *one tap away.*"},
    {"type": "text", "eyebrow": "Why it matters", "title": "Every extra step *is a reason to give up.*", "visual": "tap-buttons", "text": "On the phone, people want to call or write right away. If they have to search, they may move on."},
    {"type": "list", "title": "Five buttons *worth having.*", "items": ["Call", "WhatsApp", "Email", "Directions", "Request a quote"]},
    {"type": "cta", "title": "We set it up *for you.*", "text": "Website and socials, updated together.\nFree, no-obligation quote."}],
    "Tip: make contacting you one tap away.\n\nOn the phone, people want to call, write or find you right away. If your number is hidden at the bottom of a page, they may move on. Call, WhatsApp, email, directions and a quote request: five buttons worth having on your website.\n\nFree quote at ayositelab.com (link in bio).",
    "Consiglio: fatti contattare con un tocco.\n\nDal telefono le persone vogliono chiamare, scrivere o trovarti subito. Se il numero è nascosto in fondo alla pagina, potrebbero rinunciare. Chiama, WhatsApp, email, indicazioni e richiesta di preventivo: cinque pulsanti che vale la pena avere sul sito.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "How many taps does it take to contact you today?", "Quanti tocchi servono oggi per contattarti?",
    "Make contacting you one tap away: website tip",
    "#smallbusinesstips #webdesign #ux #sitiweb #piccoleimprese")

post(21, "2026-12-23", "Come gira il cerchio", "cerchio-03-approvi", "circle", [
    {"type": "cover", "step": 3, "title": "Then *you approve.*", "sub": "Step 03 of the circle."},
    {"type": "text", "eyebrow": "Step 03", "title": "A preview, *then a yes.*", "visual": "preview-yes", "text": "You get a preview and reply with a yes. Or tell us what to change."},
    {"type": "list", "title": "What you *can ask.*", "items": ["Change a word", "Swap a photo", "Move the date", "Skip a network", "Start again"]},
    {"type": "steps", "active": 3, "title": "Next: *it goes out everywhere.*"},
    CTA],
    "Step 03 of the circle: you approve.\n\nBefore anything goes live you get a preview. Reply with a yes, or tell us what to change: a word, a photo, the date. Nothing goes out without your OK.\n\nFree quote at ayositelab.com (link in bio).",
    "Passo 03 del cerchio: approvi tu.\n\nPrima che esca qualsiasi cosa ricevi un'anteprima. Rispondi di sì, oppure dicci cosa cambiare: una parola, una foto, la data. Non esce niente senza il tuo ok.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "How do you prefer to approve: a quick yes or a few notes?", "Come preferisci approvare: un sì veloce o qualche nota?",
    "Step 03: you see a preview and reply with a yes")

post(22, "2026-12-24", "Dal portfolio: i social", "social-crescendobooks", "social", [
    {"type": "cover", "image": "../media/cb-uscito.jpg", "title": "Christmas, *told on social.*", "sub": "Crescendo Books, one of our own projects."},
    {"type": "text", "eyebrow": "The story", "title": "One book, *many posts.*", "images": ["../media/cb-uscito.jpg", "../media/cb-maestre.jpg"], "text": "From the launch to the reading sheets for teachers, each post tells one part of the story."},
    {"type": "list", "title": "What the season *looked like.*", "items": ["Regular posts on Facebook", "Seasonal content, like Christmas", "Resources for teachers and families", "A link back to the website", "Christmas posts ready in advance"]},
    {"type": "cta", "title": "Got a story *for the holidays?*"}],
    "A Christmas book, told on social.\n\nCrescendo Books is one of our own projects. For its Christmas story we prepared a series of posts, from the launch to the reading sheets for teachers, each one leading back to the website.\n\nHave something to tell this season? Free quote at ayositelab.com (link in bio).",
    "Un libro di Natale, raccontato sui social.\n\nCrescendo Books è uno dei nostri progetti. Per il suo racconto di Natale abbiamo preparato una serie di post, dall'uscita alle schede di lettura per gli insegnanti, e ognuno riporta al sito.\n\nHai qualcosa da raccontare in queste feste? Preventivo gratuito su ayositelab.com (link in bio).",
    "What would you tell your customers this Christmas?", "Cosa racconteresti ai tuoi clienti a Natale?",
    "Social media for a children's publisher at Christmas")

post(23, "2026-12-25", "Auguri", "auguri-natale", "behind", [
    {"type": "cover", "eyebrow": "Merry Christmas", "title": "Enjoy your free time, *today more than ever.*", "visual": "xmas", "sub": "Buon Natale da AyoSiteLab."}],
    "Merry Christmas from AyoSiteLab.\n\nToday, enjoy your free time more than ever. See you tomorrow, in the circle.",
    "Buon Natale da AyoSiteLab.\n\nOggi goditi il tuo tempo più che mai. Ci rivediamo domani, nel cerchio.",
    "", "", "Merry Christmas from AyoSiteLab",
    "#merrychristmas #buonnatale #smallbusiness #piccoleimprese #ayositelab", label="Season's greetings")

post(24, "2026-12-26", "I pacchetti", "pacchetto-sempre-aggiornato", "packages", [
    {"type": "cover", "title": "Posts every week, *without having to think about it.*", "sub": "Always Up to Date.", "prices": ["from €49/month"]},
    {"type": "package", "name": "Always Up to Date", "price": "from €49/month", "items": ["Posts every week", "Website kept up to date", "You approve with a message", "Useful tips when you have nothing to send", "Cancel anytime"]},
    {"type": "text", "eyebrow": "How it works", "title": "You only *say yes.*", "visual": "week", "text": "We prepare posts and website updates, you approve with a message. When there's nothing to send, we keep the page alive with useful, genuine content."},
    CTA],
    "Posts every week, without having to think about it, from €49 a month.\n\nWith Always Up to Date we prepare posts and website updates, and you approve with a message. When you have nothing to send, we keep your page alive with useful tips and genuine content, never fake projects. Cancel anytime.\n\nFree quote at ayositelab.com (link in bio).",
    "Post ogni settimana, senza pensarci, da 49 € al mese.\n\nCon Sempre Aggiornato prepariamo noi i post e gli aggiornamenti del sito, e tu approvi con un messaggio. Quando non hai niente da mandare, teniamo viva la pagina con consigli utili e contenuti veri, mai lavori finti. Disdici quando vuoi.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "When was your last post?", "A quando risale il tuo ultimo post?",
    "Always Up to Date from €49/month: posts every week")

post(25, "2026-12-27", "Prima e dopo / curiosità", "curiosita-persona-vera", "behind", [
    {"type": "cover", "eyebrow": "Behind the lab", "title": "Behind every project, *a real person.*", "visual": "person-ai"},
    {"type": "text", "eyebrow": "How we work", "title": "AI drafts. *People decide.*", "visual": "drafts", "text": "Our editorial team works alongside connected AI systems that write, design and double-check everything."},
    {"type": "text", "eyebrow": "And then", "title": "You have *the last word.*", "visual": "check", "text": "A real person reads your emails and checks everything before it goes live. Nothing goes out without your OK."},
    CTA],
    "Behind the lab: every project has a real person behind it.\n\nOur editorial team works alongside connected AI systems that write, design and double-check everything. That's how the first draft arrives within a few days. But a person reads your emails and checks every detail, and you always have the last word.\n\nayositelab.com (link in bio).",
    "Dietro le quinte: ogni progetto ha una persona vera.\n\nLa nostra redazione lavora insieme a diversi sistemi di AI collegati, che scrivono, impaginano e ricontrollano tutto. Così la prima bozza arriva in pochi giorni. Ma una persona legge le tue mail e controlla ogni dettaglio, e l'ultima parola è sempre tua.\n\nayositelab.com (link in bio).",
    "Would you trust AI with your posts?", "Ti fideresti dell'AI per i tuoi post?",
    "Behind every project, a real person",
    "#artificialintelligence #smallbusiness #webdesign #sitiweb #piccoleimprese")

post(26, "2026-12-28", "Dal portfolio", "portfolio-viviamolarte", "portfolio", [
    {"type": "cover", "image": "lavori-viviamolarte.jpg", "url": "viviamolarte.com", "title": "Opera and music, *on the web.*"},
    {"type": "text", "eyebrow": "The project", "title": "Concerts, school *and inclusion.*", "visual": "arts", "text": "ViViAmol'Arte is one of our own projects: a cultural association for opera, concerts, a music school and inclusion."},
    {"type": "list", "title": "Inside *the association.*", "items": ["Presents the association", "Lists concerts and events", "Introduces the music school", "Shares the inclusion projects", "Easy to read on the phone"]},
    {"type": "cta", "title": "Got a project *to share?*"}],
    "A website for a cultural association.\n\nViViAmol'Arte is one of our own projects: opera, concerts, a music school and inclusion. The site presents the association, lists concerts and events, introduces the school and shares its inclusion projects, all easy to read on mobile.\n\nFree quote at ayositelab.com (link in bio).",
    "Un sito per un'associazione culturale.\n\nViViAmol'Arte è uno dei nostri progetti: opera, concerti, scuola di musica e inclusione. Il sito presenta l'associazione, elenca concerti ed eventi, racconta la scuola e i progetti di inclusione, tutto facile da leggere sul telefono.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "Does your association have a website yet?", "La tua associazione ha già un sito?",
    "From the portfolio: the ViViAmol'Arte website")

post(27, "2026-12-29", "Consiglio pratico", "consiglio-gennaio", "tip", [
    {"type": "cover", "num": "04", "title": "Plan January *before it starts.*"},
    {"type": "text", "eyebrow": "Why it matters", "title": "Steady *beats sudden.*", "visual": "steady", "text": "One post a week for months does more than ten posts in a week and then silence."},
    {"type": "list", "title": "Five ideas *for January.*", "items": ["Your opening hours after the holidays", "A project you finished this year", "A tip for your customers", "Your plans for the new year", "A thank you to your customers"]},
    {"type": "cta", "title": "We keep the rhythm *for you.*", "text": "Website and socials, updated together.\nFree, no-obligation quote."}],
    "Tip: plan January before it starts.\n\nOn social media, consistency pays off. One post a week for months does more than ten posts in a week and then silence. Start with five easy ideas: your opening hours after the holidays, a project from this year, a tip, your plans and a thank you.\n\nFree quote at ayositelab.com (link in bio).",
    "Consiglio: prepara gennaio prima che cominci.\n\nSui social la costanza paga. Un post a settimana per mesi vale più di dieci post in una settimana e poi il silenzio. Parti da cinque idee facili: gli orari dopo le feste, un lavoro di quest'anno, un consiglio, i tuoi progetti e un grazie.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "What will your first post of 2027 be?", "Quale sarà il tuo primo post del 2027?",
    "Plan your January posts: five easy ideas",
    "#smallbusinesstips #contentplan #socialmediatips #sitiweb #piccoleimprese")

post(28, "2026-12-30", "Come gira il cerchio", "cerchio-04-ovunque", "circle", [
    {"type": "cover", "step": 4, "title": "And *it goes out everywhere.*", "sub": "Step 04 of the circle."},
    {"type": "text", "eyebrow": "Step 04", "title": "Website and socials, *at the same time.*", "visual": "one-look", "text": "Every post leads back to your website, where customers get in touch."},
    {"type": "list", "title": "Where *it goes.*", "items": ["Your website gallery", "Instagram", "Facebook", "YouTube Shorts or TikTok", "A link back to your website"]},
    {"type": "steps", "active": 4, "title": "And the circle *starts again.*"},
    CTA],
    "Step 04 of the circle: it goes out everywhere, together.\n\nWebsite and socials update at the same time, and every post leads back to your website, where customers get in touch. Then the circle starts again with your next email.\n\nFree quote at ayositelab.com (link in bio).",
    "Passo 04 del cerchio: esce ovunque, insieme.\n\nSito e social si aggiornano insieme, e ogni post riporta al tuo sito, dove i clienti ti contattano. Poi il cerchio riparte con la tua prossima mail.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "Where do most of your customers find you?", "Dove ti trovano di solito i tuoi clienti?",
    "Step 04: website and socials update together")

post(29, "2026-12-31", "Auguri", "auguri-anno-nuovo", "behind", [
    {"type": "cover", "eyebrow": "Happy New Year", "title": "See you in 2027, *in the circle.*", "visual": "fireworks", "sub": "Buon anno da AyoSiteLab."},
    {"type": "cta", "title": "Start the year *with a website that stays up to date.*"}],
    "Happy New Year from AyoSiteLab.\n\nThank you for following us in our first month. In 2027 we'll keep the circle turning: if you want to start the year with a website and socials that stay up to date, write to us.\n\nFree quote at ayositelab.com (link in bio).",
    "Buon anno da AyoSiteLab.\n\nGrazie di averci seguito nel nostro primo mese. Nel 2027 il cerchio continua a girare: se vuoi cominciare l'anno con un sito e dei social sempre aggiornati, scrivici.\n\nPreventivo gratuito su ayositelab.com (link in bio).",
    "What's your goal for 2027?", "Qual è il tuo obiettivo per il 2027?",
    "Happy New Year from AyoSiteLab",
    "#happynewyear #buonanno #smallbusiness #piccoleimprese #ayositelab", label="Season's greetings")

json.dump(P, open(os.path.join(H, "dicembre-2026-testi.json"), "w"), indent=1, ensure_ascii=False)
print(len(P), "post")
