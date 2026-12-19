# Grafiche Instagram/Facebook — @stefano_sanvincenti_seo

## Regola principale: ogni giorno una grafica DIVERSA
Il feed non deve sembrare fatto con lo stesso stampo. Ogni giorno si sceglie un layout di
`template/layouts/` adatto al contenuto e diverso dai giorni precedenti, con schemi e disegni
(frecce, assi, piramidi, mappe, finte interfacce), non solo titolo + elenco.

Regole di rotazione (controlla `posts/log.csv` prima di scegliere):
- layout del POST: mai uno usato negli ultimi 5 post;
- layout della STORY: mai quello usato ieri;
- palette: mai quella di ieri; alterna sfondi scuri e chiari/colorati (almeno 2 chiari a settimana);
- la story NON è il post rimpicciolito: è una grafica a sé, nata per il 9:16, che anticipa il post.
- dopo la pubblicazione aggiungi una riga a `posts/log.csv`.

Si possono (e devono, ogni tanto) modificare liberamente i layout: spostare blocchi, aggiungere un
disegno SVG pertinente al tema (scudo, lucchetto, grafico, server, lente, documento...), cambiare il
numero di elementi. Un layout nuovo creato per un post si salva in `template/layouts/` con un nome
chiaro e una riga di commento in testa che spiega a cosa serve.

## Layout POST (1080x1350)
| file | cosa è | quando usarlo |
|---|---|---|
| flow.html | schema a processo, 4 nodi con frecce a serpentina | procedure, "come funziona", percorsi |
| versus.html | due colonne Mito/Realtà con VS | sfatare miti, errori vs pratica giusta |
| bigstat.html | numero gigante + grafico a barre + fonte | dati, sanzioni, percentuali (solo dati verificati) |
| matrix.html | matrice 2x2 con punti | priorità, impatto/sforzo, rischio/probabilità |
| timeline.html | linea orizzontale con 4 tappe sopra/sotto | scadenze, piani 30/60/90 giorni |
| pyramid.html | piramide SVG a 4 livelli con note | gerarchie, fondamenta, livelli di difesa |
| chat.html | finta conversazione con un assistente AI e fonti | SEO for AI, come rispondono le AI |
| hub.html | mappa mentale: centro + 6 nodi | "6 fattori", ecosistemi, aree di un audit |
| poster.html | manifesto tipografico + illustrazione | un solo concetto forte, opinioni |
| checklist.html | foglio di quaderno con spunte disegnate | controlli pratici, "prima di..." |
| **network.html** ★ | schema di rete con firewall, VLAN, attacco bloccato, backup air gap | segmentazione, ransomware, zero trust, backup |
| **killchain.html** ★ | catena d'attacco a 6 scalini + scudi dove si spezza | come avviene un attacco, quali controlli NIS2 servono |
| **terminal.html** ★ | console/log di sicurezza con righe evidenziate e callout | SOC, monitoraggio, brute force, MFA, log (NIS2) |
| **anatomy.html** ★ | oggetto "anatomizzato" (es. mail di phishing) con 5 segnali numerati | phishing, frodi IBAN, smishing, red flag |
| **promo-geo.html** ★ | locandina servizio stile campagna: GEO gigante, chat AI in vetro, laptop con grafico, servizi, KPI, CTA sanvincenti.com | promozione di un servizio (GEO, NIS2, SEO tecnica): max 1 ogni 5 post |
| **supplychain.html** ★ | data gigante + schema cliente NIS2 → fornitori (uno ESCLUSO) + "cosa potrebbero chiederti" | NIS2 e fornitori, scadenze |
| **fakecaptcha.html** ★ | finto browser con "Non sono un robot", tasti da premere, finestra Esegui | ClickFix, truffe che fanno eseguire comandi |
| **otattack.html** ★ | termometro gigante, "cosa è successo", catena internet → pannello esposto → impianto, misure | attacchi a impianti OT/IoT (frigoriferi, HVAC, PLC) |
| **valuecurve.html** ★ | metafora forte + grafico a curve (es. pubblicità vs SEO vs SEO+GEO) + 3 schede valore | valore di SEO/GEO, confronti nel tempo (grafico sempre dichiarato illustrativo) |
| **weekwall.html** ★ | muro di notizie: titolo forte + 4 schede incidente + banner | riepiloghi settimanali di attacchi/notizie |
| **returns.html** | foglio regole con spunte + freccia verso scheda prodotto in stile ricerca con riga evidenziata | e-commerce, fiducia, policy chiare (resi, spedizioni, pagamenti) |
| **dots.html** | percentuale gigante "X su 10" + 10 pallini colorati + legenda + fonte | dati verificati in proporzione (es. infostealer 6 su 10) |
| **switches.html** | due interruttori a confronto + mini robots.txt di esempio | GEO, SEO tecnica, impostazioni da attivare/scegliere |
| **canonical.html** | 4 indirizzi doppi → un indirizzo ufficiale + riga di codice | URL duplicati, canonical, consolidamento |
| **delivery.html** | titolo gigante + finta scheda con 3 risposte sulla consegna + dato con fonte | e-commerce, consegne e scadenze di ordine |
| **callscreen.html** ★ | finto telefono con chiamata in arrivo "dalla banca" + 3 segnali + 3 passi "cosa fare" | vishing, spoofing, truffe telefoniche |
| **waittime.html** | titolo gigante + linea del tempo verticale a 3 tappe (ore, settimane, mesi) con la centrale evidenziata + fonte | tempi di attesa, "quanto ci vuole", fasi |
| **guestcheckout.html** | titolo gigante + finta schermata di checkout con "compra come ospite" evidenziato + dato con fonte | e-commerce, checkout, attriti d'acquisto |
| **smsfine.html** | titolo gigante + chip con dato + finto SMS con timbro FALSA + 3 mosse + fonte | smishing, false multe, truffe con messaggio d esempio |
| **natale-rete.html** | albero di Natale disegnato come rete di nodi collegati, stella luminosa, neve, "Buon Natale" corsivo dorato, firma | SOLO auguri di Natale |
| **capodanno-ricerca.html** | fuochi d'artificio, "Buon 2027" gigante dorato, barra di ricerca con suggerimenti-augurio | SOLO auguri di buon anno (cambiare l'anno) |
| **pricedata.html** | titolo gigante + scheda prodotto con prezzo → 3 righe di dati strutturati Product evidenziate + fonte | e-commerce, dati strutturati, prezzo/disponibilità |
| **vincita.html** | titolo gigante + finta notifica "Hai vinto" con timbro FALSA + numero con fonte + 3 mosse | false vincite, concorsi, smishing/phishing stagionali |
| **trustpay.html** | titolo gigante + finto riquadro di pagamento con lucchetto e 3 segnali di fiducia + dato con fonte | e-commerce, fiducia al checkout, pagamenti |
| **fakesummons.html** | titolo gigante + chip con la minaccia + finto documento ufficiale con timbro FALSA + 3 mosse "non..." + fonte | finte comunicazioni di autorità (convocazioni, notifiche), documento di esempio inventato |
| **switches3.html** | titolo gigante + 3 interruttori a confronto (Google-Extended / nosnippet / noindex) + fonte | GEO, controlli AI di Google, confronto di impostazioni |
| **riskmap.html** ★ | heat map del rischio 5x5 con pin | analisi del rischio NIS2, priorità |

★ = layout "WOW" tecnici. Fino a fine ottobre 2026 hanno la precedenza: almeno 3 post su 5 devono usarne uno.

I file in `template/variants/` sono post già usati: si possono riprendere come base, ma contano
come layout "lista" ai fini della rotazione.

## Layout STORY (1080x1920)
| file | cosa è |
|---|---|
| story-question.html | domanda gigante + freccia + anteprima del post inclinata (usa --img) |
| story-stat.html | un numero enorme preso dal post + contesto |
| story-quiz.html | "Vero o falso?" con due pulsanti disegnati |
| story-peek.html | frase gancio + post "attaccato" con lo scotch + bollino NUOVO (usa --img) |
| **story-alert.html** ★ | schermata d'allarme con triangolo luminoso e testo glitch (cyber/NIS2) |
| **story-promo.html** ★ | coppia di promo-geo: brand, sigla gigante, chat AI con "la tua azienda?", CTA |
| **story-deadline.html** ★ | conto alla rovescia: data gigante, MANCANO X GIORNI, mini catena fornitori |
| **story-scale.html** ★ | bilancia: danno pesante vs prevenzione leggera | investimento vs costo |
| **story-statement.html** ★ | frase manifesto con parola barrata e sostituita + 3 ritorni | messaggi di posizionamento |
| **story-terminal.html** ★ | console a tutto schermo che "digita" la domanda (temi tecnici) |
**REGOLA COLLEGAMENTO AL POST (obbligatoria ogni giorno)**: la story rimanda in modo inequivocabile al post di OGGI (le API non permettono sticker link né condivisione automatica). Deve avere sempre: (a) anteprima reale del post grande (almeno metà larghezza, `--img`); (b) badge "NUOVO POST" e lo stesso titolo/gancio del post; (c) CTA esplicita ("Lo trovi ora nel profilo 👉 @stefano_sanvincenti_seo", "Tocca il nome in alto e apri l'ultimo post") con freccia verso l'alto; (d) nessun contenuto diverso dal tema del post. Layout pronto: `story-newpost.html`; anche story-peek/story-question vanno bene se rispettano a-d.
`story-newpost-countdown.html`: sfondo giallo, bollino conto alla rovescia, titolo, anteprima, CTA.
`story-newpost-focus.html`: fascia colorata con titolo + anteprima dritta con angoli di messa a fuoco + CTA.
`story-natale-regalo.html`: auguri di Natale, anteprima del post incorniciata d'oro con fiocco, badge, CTA.
`story-capodanno-fuochi.html`: auguri di buon anno, fuochi d'artificio, anteprima inclinata con cornice luminosa, badge, CTA.
`story-newpost-bag.html`: sfondo pieno, titolo, anteprima dentro una borsa della spesa + CTA (e-commerce).
`story-newpost-lock.html`: sfondo viola, titolo, anteprima dentro un grande lucchetto giallo, badge, CTA (fiducia/pagamenti/sicurezza).
Zona sicura story: niente testo nei primi 250px e negli ultimi 300px.

## Palette (sostituisci il blocco :root del layout)
| nome | tipo | :root |
|---|---|---|
| notte | scuro | --bg:#0C0818; --ink:#FFFFFF; --dim:#B9B3CC; --a1:#A855F7; --a2:#39E5FF; --line:#241C3A; |
| bosco | scuro | --bg:#08170F; --ink:#FFFFFF; --dim:#AFC7B8; --a1:#FFB020; --a2:#4ADE9C; --line:#1F3B2D; |
| lime | scuro | --bg:#0B1220; --ink:#FFFFFF; --dim:#A9B6CC; --a1:#C6F432; --a2:#FF5A4F; --line:#22314F; |
| oceano | scuro | --bg:#062C30; --ink:#FFFFFF; --dim:#A3C9C7; --a1:#FF8A5B; --a2:#7CF2E2; --line:#0F4549; |
| carta | chiaro | --bg:#F4EFE6; --ink:#16130F; --dim:#5E574C; --a1:#1E6BFF; --a2:#E4572E; --line:#DCD3C3; |
| ghiaccio | chiaro | --bg:#EEF4FA; --ink:#0B1B2E; --dim:#4A5B70; --a1:#0057FF; --a2:#00B3A4; --line:#D3DEEA; |
| lavanda | chiaro | --bg:#F2F0FF; --ink:#141026; --dim:#5D587A; --a1:#5B2EFF; --a2:#FF7A1A; --line:#DEDAF5; |
| giallo | colore | --bg:#FFD23F; --ink:#121212; --dim:#3D3A2E; --a1:#121212; --a2:#6B2BFF; --line:rgba(0,0,0,.15); |
| soc | scuro neon | --bg:#05070A; --ink:#FFFFFF; --dim:#8FA3B8; --a1:#39FF88; --a2:#2FD3FF; --line:#111A24; --bad:#FF3B5C; |
| allarme | scuro rosso | --bg:#0A0A0F; --ink:#FFFFFF; --dim:#9A9AB0; --a1:#FF2E4D; --a2:#3DFFA2; --line:#1C1C28; |
| menta | scuro neon | --bg:#040A09; --ink:#FFFFFF; --dim:#9DB3AC; --a1:#3DFFB8; --a2:#22C99A; --line:#0F2620; |
| corallo | colore | --bg:#FF5A4F; --ink:#1A0B0A; --dim:#4A1D1A; --a1:#FFFFFF; --a2:#1A0B0A; --line:rgba(0,0,0,.18); |
Nei layout chiari alcuni elementi usano #fff per le schede: va bene su carta/ghiaccio/lavanda.

## Reel
Pagine HTML animate in template/reels/ con window.setT(t). Esporta con
`python3 template/reels/make_reel.py PAGINA.html posts/AAAA-MM-GG-reel.mp4 16` (MP4 H.264 1080x1920 30fps).
Zona sicura Reel: niente testo sopra 220px, sotto 1500px, né oltre 920px a destra.

## Margini (obbligatorio)
Nessun testo, timbro, badge o elemento importante a meno di 40px dai bordi laterali e 40px da sopra/sotto: la griglia del profilo Instagram mostra i post in 3:4 e taglia circa 34px per lato. render.py segnala 'troppo vicino al bordo': va sempre corretto. Gli sfondi (glow, griglie, puntini) possono arrivare al bordo.

## Render
    python3 template/render.py template/layouts/flow.html posts/AAAA-MM-GG.jpg
    python3 template/render.py template/layouts/story-question.html posts/AAAA-MM-GG-story.jpg --img posts/AAAA-MM-GG.jpg
Lavora su una copia del layout (es. /tmp/oggi.html), non modificare l'originale salvo migliorie.
render.py stampa AVVISO se un testo esce dalla pagina: correggi e rirenderizza. Poi controlla
SEMPRE l'immagine con Read: niente sovrapposizioni, frecce che puntano giuste, testi leggibili.

## Pausa festività 2026
Dal 20/12/2026 al 02/01/2027 nessuna pubblicazione automatica. Gli auguri del 24/12 e del 31/12 (ore 12, post + story) sono già programmati su Metricool. Si riparte il 03/01/2027.

## Linea editoriale (da dicembre 2026)
Un post + una story ogni giorno. Quattro filoni in rotazione equilibrata, circa un quarto ciascuno, mai lo stesso filone due giorni di fila:
- SEO (fondamentali e tecnica);
- GEO / SEO for AI (farsi trovare e citare da ChatGPT, Gemini, AI Overviews, Perplexity);
- E-COMMERCE (schede prodotto, conversioni, SEO per shop, fiducia e pagamenti);
- CYBERSECURITY e NIS2 (notizie verificate, adempimenti, difese pratiche).
Far capire il valore concreto di questi temi per un'attività. Per SEO, GEO ed e-commerce basta spiegare un fondamentale, ma corretto e verificato con fonte (Google Search Central ecc.). Per cyber/NIS2 serve una notizia o un adempimento recente e verificato (ACN, CSIRT Italia, CERT-AGID, testate affidabili).
- Caption UTILI: almeno 2-3 azioni concrete da fare o controllare, italiano naturale, sotto i 2.000 caratteri hashtag inclusi.
- GRAFICA TOP E CHIARISSIMA: un solo messaggio per grafica, titolo grande e corto, gerarchia evidente, pochi testi, corpo minimo ~32px sul 1080, contrasto alto, molto spazio vuoto, schemi semplici. Se non si capisce in 3 secondi, va rifatta.

## Story con audio
**Da dicembre 2026 si usano SOLO i mood `dic_*`** (le tracce di novembre non vanno piu' usate cosi' come sono). Mai lo stesso mood nelle ultime 3 stories (indicalo nella colonna layout_story del log):
- `dic_lofi`: lo-fi morbido, accordi maj7 con swing, fruscio da vinile, 72 bpm;
- `dic_ambient`: pad lenti e note di cristallo, nessun ritmo;
- `dic_pianoforte`: pianoforte in 3/4, arpeggi lenti, 66 bpm;
- `dic_synthsoft`: synth soft anni 80 in Fa minore, arpeggio morbido, 96 bpm;
- `dic_chill`: chitarra bossa pizzicata, basso, shaker leggero, 90 bpm.
- `dic_natale` / `dic_capodanno`: SOLO per gli auguri (carillon su "Astro del ciel", pianoforte su "Auld Lang Syne", melodie di pubblico dominio).
Indicazione: cyber/NIS2 -> dic_ambient o dic_pianoforte (tono serio ma calmo); SEO/GEO -> dic_lofi, dic_synthsoft; e-commerce -> dic_chill, dic_lofi.
Mood di novembre (storico):
Ogni story esce come VIDEO con musica a tema a volume basso: prima crea il JPG della story, poi
`python3 template/make_story_video.py posts/AAAA-MM-GG-story.jpg posts/AAAA-MM-GG-story.mp4 MOOD`
MOOD: `positivo` per SEO/GEO, `tech` per siti web ed e-commerce, `tensione` per cybersecurity, `racconto` (piano elettrico morbido) per notizie e spiegazioni di fatti, `energia` (ritmo pop, 112 bpm) per risultati, marketing e ADV. Mai sirene o suoni forti.

## Contenuti
- Solo fatti verificati; per numeri e date cita la fonte nella grafica o nella caption.
- NIS2: mai parlare di iscrizione nel 2026 con scadenza nel 2027.
- Nei mockup (chat ecc.) niente nomi o loghi di prodotti reali: "Assistente AI", domini di esempio generici.
