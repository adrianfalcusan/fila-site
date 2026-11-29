# Textele site-ului. Engleza e limba de bază, româna e a doua.
# Tot ce e între [paranteze drepte] e de completat sau de confirmat și apare subliniat pe pagină.
# Textele juridice sunt CIORNE: de verificat cu un jurist înainte de lansare.

EMAIL = "falcusan.apps@gmail.com"           # confirmat de Adrian pe 29.11.2026
UPDATED = {"en": "29 November 2026", "ro": "29 noiembrie 2026"}

URLS = {
    "en": {"home": "", "privacy": "privacy/", "terms": "terms/", "support": "support/"},
    "ro": {"home": "ro/", "privacy": "ro/confidentialitate/", "terms": "ro/termeni/", "support": "ro/suport/"},
}

HOME = {
    "en": {
        # hero: filmul celor șase pași
        "h1": ["Edit and sign PDFs,", " right on the page."], "h_note": "Free to scan, sign and send. No account.",
        "steps": ["Scan", "Make it text", "Change the words", "Fill it in", "Sign", "Send"],
        "say": ["Hold your phone over a page.", "The scan becomes a PDF with real text.", "Tap a word and change it.",
                "Tap the page to write, date and tick.", "Sign with your finger, right on the paper.", "Swipe the page up to send it."],
        "hold": "Hold still", "scanned": "Scanned", "invite": "Your turn: sign on the line.", "sent": "Sent. A copy stays on your phone.",
        "pause": "Pause", "play": "Play", "replay": "Play again", "a_film": "Fila in six steps",
        "d_h": "Rental agreement", "d_no": "No. 27 of 3 November 2026",
        "d_l1": "The tenant rents the apartment at 14 Lake Street for 12 months.",
        "d_l2": ["The rent is ", "650 euro", ", paid monthly by bank transfer."], "d_new": "600 euro",
        "d_l3": "Either party may end this agreement with 30 days of written notice.",
        "d_box": "Pets are allowed.", "d_name": "Tenant", "d_person": "Alex Morgan", "d_date": "Date",
        "words6": ["Scan.", "Convert.", "Edit.", "Fill.", "Sign.", "Send."],
        "g6": ["This is Fila on an iPhone.", "Hold your phone over a page. It scans by itself.",
               "One tap turns the scan into a PDF with real text. Fila marks the words it is not sure about.",
               "Tap a word in a PDF and type the new one, in the document's own font.",
               "Tap the page to write, add the date or tick a box.",
               "Sign with your finger, right on the paper.", "Swipe the page up to send it."],
        "n_real": "Real screens from the app.", "n_pro": "Part of Fila Pro.",
        "n_share": "Got a PDF in WhatsApp or Mail? “Sign with Fila” opens it right here.",
        "n_sig": "The signature is an image on the page. Fila does not provide a qualified electronic signature.",
        "name": "Fila",
        "title": "Fila — Edit and sign PDFs, right on the page",
        "desc": "Fila is an iPhone app. Scan a page or open a PDF, change the text, fill it in, sign it with your finger and send it. No account. Your documents stay on your phone.",
        "skip": "Skip to the content", "get": "Get the app", "other": "Română",
        # foaia de bun venit: textele aplicației (Shared/Localizable.xcstrings)
        "lead": "A sheet of paper and a pen. Nothing else.",
        "s1": "Hold your phone over a page. It scans by itself.",
        "s2": "Sign with your finger, right on the paper.",
        "s3": "Swipe the page up to send it.",
        "stay": "Your documents stay on your phone.",
        "start": "Start with your signature:", "sig": "Signature",
        "fine": "Your signature is drawn in this page only. It is not saved or sent anywhere.",
        "a_cancel": "Cancel", "a_undo": "Undo", "a_scan": "Scan now", "a_sheet": "Fila: the welcome sheet",
        # trei gesturi
        "w1": "Scan.", "w2": "Sign.", "w3": "Send.",
        "gestures": ["This is Fila on an iPhone.", "Hold your phone over a page. It scans by itself.",
                     "Sign with your finger, right on the paper.", "Swipe the page up to send it."],
        "g_note": "Real screens from the app.",
        "g_alt": "Fila on an iPhone: a page is scanned, signed with a finger and sent.",
        # schimbi un cuvânt
        "e_h": "Service agreement", "e_no": "No. 27 of 3 November 2026",
        "e_p1": ["The provider will deliver the work within ", "30 days", " of the day both parties sign this agreement."],
        "e_p2": ["The fee is ", "450 euro", ", paid ", "monthly", " by bank transfer."],
        "e_p3": ["Either party may end this agreement with ", "15 days", " of written notice."],
        "e_idle": "Got a PDF with a mistake? Tap a word and change it.",
        "e_typing": "Type the new words, then press Return.",
        "e_done": "Changed. The rest of the line moved to make room.",
        "e_fine": "In Fila this happens inside the PDF itself, in the document's own font. It is part of Fila Pro, which can also turn a scan into a PDF with real text.",
        "e_cap": "The same thing in the app.", "e_label": "New text", "e_ok": "Change",
        "e_alt": "Fila on an iPhone: a word in a received PDF is selected, retyped and replaced.",
        # declarația
        "p_h": "Declaration", "p_lead": "Fila works on your phone and nowhere else.",
        "p_items": ["There is no account to create.",
                    "There is no server. Scanning, reading and editing happen on your iPhone.",
                    "There are no ads and no trackers. Fila collects nothing about you.",
                    "A document leaves your phone only when you send it yourself."],
        "p_link": "Read the privacy policy", "p_status": "Everything stays on your phone.",
        # prețul
        "b_h": "Price list", "free": "Free",
        "b_free": ["Scanning, every page", "Signing, writing, dates, ticks", "Sending as PDF or JPG, no watermark", "“Sign with Fila” from the share sheet"],
        "b_pro": "Fila Pro",
        "b_pro_items": ["Change the text inside a PDF", "Turn a scan into a PDF with real text"],
        "b_year": "per year", "b_year_p": "$19.99", "b_once": "once, for good", "b_once_p": "$49.99",
        "b_note": "Your first three Pro documents are free. You see the price before you do the work, never after.",
        "b_draft": "Provisional prices, set before launch.",
        "b_status": "Scanning, signing and sending stay free.",
        # sfârșitul
        "l_h": ["A sheet of paper and a pen. ", "Nothing else."],
        "l_btn": "Coming soon to the App Store", "l_fine": "For iPhone, with iOS 26 or later.",
        "f_privacy": "Privacy", "f_terms": "Terms", "f_support": "Support", "f_copy": "© 2026 Fila",
    },
    "ro": {
        "h1": ["Schimbi și semnezi PDF‑uri,", " direct pe pagină."], "h_note": "Scanatul, semnatul și trimisul sunt gratuite. Fără cont.",
        "steps": ["Scanezi", "Devine text", "Schimbi textul", "Completezi", "Semnezi", "Trimiți"],
        "say": ["Ții telefonul deasupra unei foi.", "Scanarea devine PDF cu text adevărat.", "Atingi un cuvânt și îl schimbi.",
                "Atingi foaia și scrii, pui data, bifezi.", "Semnezi cu degetul, direct pe hârtie.", "Arunci foaia în sus ca s-o trimiți."],
        "hold": "Ține nemișcat", "scanned": "Scanat", "invite": "E rândul tău: semnează pe linie.", "sent": "Trimis. O copie rămâne pe telefonul tău.",
        "pause": "Pauză", "play": "Pornește", "replay": "Încă o dată", "a_film": "Filă în șase pași",
        "d_h": "Contract de închiriere", "d_no": "nr. 27 din 3 noiembrie 2026",
        "d_l1": "Chiriașul închiriază apartamentul din strada Lacului nr. 14 pe 12 luni.",
        "d_l2": ["Chiria este de ", "650 de euro", ", plătită lunar prin transfer bancar."], "d_new": "600 de euro",
        "d_l3": "Oricare parte poate încheia contractul cu un preaviz scris de 30 de zile.",
        "d_box": "Animalele sunt permise.", "d_name": "Chiriaș", "d_person": "Ana Exemplu", "d_date": "Data",
        "words6": ["Scanezi.", "Transformi.", "Schimbi.", "Completezi.", "Semnezi.", "Trimiți."],
        "g6": ["Asta e Filă, pe un iPhone.", "Ții telefonul deasupra unei foi. Se scanează singură.",
               "O atingere face din scanare un PDF cu text adevărat. Filă marchează cuvintele de care nu e sigură.",
               "Atingi un cuvânt dintr-un PDF și scrii altul, cu fontul documentului.",
               "Atingi foaia ca să scrii, să pui data sau o bifă.",
               "Semnezi cu degetul, direct pe hârtie.", "Arunci foaia în sus ca s-o trimiți."],
        "n_real": "Ecrane reale din aplicație.", "n_pro": "Face parte din Filă Pro.",
        "n_share": "Ai primit un PDF pe WhatsApp sau Mail? „Semnează cu Filă” îl deschide chiar aici.",
        "n_sig": "Semnătura e o imagine pusă pe pagină. Filă nu oferă semnătură electronică calificată.",
        "name": "Filă",
        "title": "Filă — Schimbi și semnezi PDF-uri, direct pe pagină",
        "desc": "Filă e o aplicație de iPhone. Scanezi o foaie sau deschizi un PDF, schimbi textul, completezi, semnezi cu degetul și trimiți. Fără cont. Documentele rămân pe telefonul tău.",
        "skip": "Sari la conținut", "get": "Ia aplicația", "other": "English",
        "lead": "O foaie și un pix. Atât.",
        "s1": "Ții telefonul deasupra unei foi. Se scanează singură.",
        "s2": "Semnezi cu degetul, direct pe hârtie.",
        "s3": "Arunci foaia în sus ca s-o trimiți.",
        "stay": "Documentele tale rămân pe telefonul tău.",
        "start": "Începe cu semnătura ta:", "sig": "Semnătura",
        "fine": "Semnătura e desenată doar în pagina asta. Nu se salvează și nu pleacă nicăieri.",
        "a_cancel": "Renunță", "a_undo": "Anulează", "a_scan": "Scanează acum", "a_sheet": "Filă: foaia de bun venit",
        "w1": "Scanezi.", "w2": "Semnezi.", "w3": "Trimiți.",
        "gestures": ["Asta e Filă, pe un iPhone.", "Ții telefonul deasupra unei foi. Se scanează singură.",
                     "Semnezi cu degetul, direct pe hârtie.", "Arunci foaia în sus ca s-o trimiți."],
        "g_note": "Ecrane reale din aplicație.",
        "g_alt": "Filă pe un iPhone: o foaie e scanată, semnată cu degetul și trimisă.",
        "e_h": "Contract de prestări servicii", "e_no": "nr. 27 din 3 noiembrie 2026",
        "e_p1": ["Prestatorul predă lucrarea în ", "30 de zile", " de la data la care ambele părți semnează contractul."],
        "e_p2": ["Prețul este de ", "450 de euro", ", plătit ", "lunar", " prin transfer bancar."],
        "e_p3": ["Oricare parte poate încheia contractul cu un preaviz scris de ", "15 zile", "."],
        "e_idle": "Ai primit un PDF cu o greșeală? Atinge un cuvânt și schimbă-l.",
        "e_typing": "Scrie textul nou, apoi apasă Enter.",
        "e_done": "Schimbat. Restul rândului s-a mutat ca să-i facă loc.",
        "e_fine": "În Filă asta se întâmplă chiar în PDF, cu fontul documentului. Face parte din Filă Pro, care mai poate face dintr-o scanare un PDF cu text adevărat.",
        "e_cap": "Același lucru, în aplicație.", "e_label": "Textul nou", "e_ok": "Schimbă",
        "e_alt": "Filă pe un iPhone: un cuvânt dintr-un PDF primit e ales, rescris și înlocuit.",
        "p_h": "Declarație", "p_lead": "Filă lucrează pe telefonul tău și nicăieri altundeva.",
        "p_items": ["Nu ai de făcut niciun cont.",
                    "Nu există server. Scanarea, citirea și editarea se fac pe iPhone-ul tău.",
                    "Nu există reclame și nici urmărire. Filă nu adună nimic despre tine.",
                    "Un document pleacă de pe telefon doar când îl trimiți tu."],
        "p_link": "Citește politica de confidențialitate", "p_status": "Totul rămâne pe telefonul tău.",
        "b_h": "Listă de prețuri", "free": "Gratuit",
        "b_free": ["Scanatul, cu toate paginile", "Semnătură, text, dată, bifă", "Trimiterea ca PDF sau JPG, fără filigran", "„Semnează cu Filă” din meniul de partajare"],
        "b_pro": "Filă Pro",
        "b_pro_items": ["Schimbi textul dintr-un PDF", "Faci dintr-o scanare un PDF cu text adevărat"],
        "b_year": "pe an", "b_year_p": "99,99 lei", "b_once": "o dată, pentru totdeauna", "b_once_p": "249,99 lei",
        "b_note": "Primele trei documente Pro sunt gratuite. Vezi prețul înainte de muncă, niciodată după.",
        "b_draft": "Prețuri provizorii, stabilite înainte de lansare.",
        "b_status": "Scanatul, semnatul și trimisul rămân gratuite.",
        "l_h": ["O foaie și un pix. ", "Atât."],
        "l_btn": "În curând în App Store", "l_fine": "Pentru iPhone, cu iOS 26 sau mai nou.",
        "f_privacy": "Confidențialitate", "f_terms": "Termeni", "f_support": "Suport", "f_copy": "© 2026 Filă",
    },
}

# ——— Paginile-document. Fiecare: titlu, descriere, apoi secțiuni (titlu, [paragrafe]); un paragraf care începe cu "- " e element de listă.

DRAFT = {"en": "Draft. To be reviewed by a lawyer before launch.", "ro": "Ciornă. De verificat cu un jurist înainte de lansare."}
LAST = {"en": "Last updated: ", "ro": "Ultima actualizare: "}
WHO = {"en": "Adrian Fălcușan", "ro": "Adrian Fălcușan"}   # de confirmat că e numele de vânzător din App Store

DOCS = {
    "privacy": {
        "en": ("Privacy policy", "What Fila does with your data: nothing leaves your phone unless you send it.", [
            ("In short", ["Fila has no account and no server. Your scans, documents and signatures are kept on your iPhone. We do not collect, store or share personal data through the app."]),
            ("Who we are", [f"Fila is made by {WHO['en']}. You can write to us at {EMAIL}."]),
            ("What stays on your phone", [
                "- the pages you scan and the files you open in Fila;",
                "- the signatures you draw or capture with the camera;",
                "- the text Fila reads from your documents, which is recognised on the device;",
                "- your settings.",
                "All of this is stored in the app's own storage on your device. If you back up your iPhone to iCloud or to a computer, the backup may include it; that copy is handled by Apple or by you, not by us."]),
            ("Permissions", [
                "- Camera: to scan pages and to capture a signature from paper. The image is processed on your iPhone.",
                "- Photos and Files: only the pictures or files you pick, and only when you choose to import or save something."]),
            ("When something leaves your phone", ["Only when you send, share or save a document yourself, through the iOS share sheet or the Files app. From that moment the app or service that receives it applies its own privacy policy."]),
            ("What we receive", [
                "Nothing from the app itself. Fila contains no analytics, no advertising and no third-party tracking code.",
                "Apple may show us anonymous, aggregated figures such as downloads and crash counts, if you have agreed in iOS to share them with developers. Purchases are processed by Apple; we never see your payment details."]),
            ("This website", [
                "These pages set no cookies and load no analytics. The signature you can draw on the home page stays in your browser and is gone when you leave the page.",
                "The site is hosted on GitHub Pages. GitHub may keep standard server logs, such as the IP address and the time of a request, as described in its own privacy statement."]),
            ("Children", ["Fila is not aimed at children, and it collects no personal data from anyone."]),
            ("Your rights", ["Because we hold no personal data about you, there is nothing for us to look up, correct or delete. You can remove a document inside the app at any time, and deleting the app removes everything it stored. If you believe your data protection rights have been affected, you can write to us or to the data protection authority in your country."]),
            ("Changes", ["If this policy changes, the new version will be published on this page with a new date."]),
        ]),
        "ro": ("Politica de confidențialitate", "Ce face Filă cu datele tale: nimic nu pleacă de pe telefon dacă nu trimiți tu.", [
            ("Pe scurt", ["Filă nu are cont și nu are server. Scanările, documentele și semnăturile tale sunt ținute pe iPhone-ul tău. Prin aplicație nu colectăm, nu păstrăm și nu transmitem date personale."]),
            ("Cine suntem", [f"Filă e făcută de {WHO['ro']}. Ne poți scrie la {EMAIL}."]),
            ("Ce rămâne pe telefonul tău", [
                "- paginile pe care le scanezi și fișierele pe care le deschizi în Filă;",
                "- semnăturile desenate sau luate cu camera;",
                "- textul pe care Filă îl citește din documente, recunoscut pe telefon;",
                "- setările tale.",
                "Toate stau în spațiul aplicației, pe dispozitivul tău. Dacă faci copii de siguranță ale iPhone-ului în iCloud sau pe un computer, copia le poate include; de acea copie răspunde Apple sau răspunzi tu, nu noi."]),
            ("Permisiuni", [
                "- Camera: ca să scanezi pagini și ca să iei o semnătură de pe hârtie. Imaginea e prelucrată pe iPhone-ul tău.",
                "- Poze și Fișiere: doar pozele sau fișierele pe care le alegi, și doar când hotărăști să imporți sau să salvezi ceva."]),
            ("Când pleacă ceva de pe telefon", ["Doar când trimiți, partajezi sau salvezi tu un document, prin meniul de partajare din iOS sau prin aplicația Fișiere. Din acel moment, aplicația sau serviciul care îl primește își aplică propria politică de confidențialitate."]),
            ("Ce primim noi", [
                "Din aplicație, nimic. Filă nu conține analytics, reclame sau cod de urmărire de la terți.",
                "Apple ne poate arăta cifre anonime, agregate, cum ar fi numărul de descărcări și de căderi, dacă ai acceptat în iOS să le împarți cu dezvoltatorii. Cumpărăturile sunt procesate de Apple; noi nu vedem niciodată datele tale de plată."]),
            ("Site-ul acesta", [
                "Paginile acestea nu pun cookie-uri și nu încarcă analytics. Semnătura pe care o poți desena pe prima pagină rămâne în browserul tău și dispare când pleci de pe pagină.",
                "Site-ul e găzduit pe GitHub Pages. GitHub poate păstra jurnale de server obișnuite, cum ar fi adresa IP și ora cererii, așa cum descrie în propria declarație de confidențialitate."]),
            ("Copii", ["Filă nu se adresează copiilor și nu colectează date personale de la nimeni."]),
            ("Drepturile tale", ["Fiindcă nu avem date personale despre tine, nu avem ce să căutăm, să corectăm sau să ștergem. Poți șterge oricând un document din aplicație, iar ștergerea aplicației șterge tot ce a păstrat ea. Dacă socotești că drepturile tale privind protecția datelor au fost încălcate, ne poți scrie nouă sau autorității de protecție a datelor din țara ta."]),
            ("Schimbări", ["Dacă politica se schimbă, versiunea nouă va fi publicată pe această pagină, cu o dată nouă."]),
        ]),
    },
    "terms": {
        "en": ("Terms of use", "The terms under which you use Fila.", [
            ("The agreement", [
                "By using Fila you accept these terms. If you do not agree with them, please do not use the app.",
                "Apple's standard licence agreement for apps applies alongside these terms."]),
            ("What Fila does", ["Fila scans paper documents with the camera of your iPhone, lets you put a signature, text, dates and ticks on a page, and sends the result as a file. Fila Pro adds tools for editing documents, such as changing the text inside a PDF."]),
            ("Signatures", [
                "Fila places the signature you draw, or capture from paper, on the document as an image.",
                "Fila does not provide a qualified or certificate-based electronic signature. We make no statement about the legal effect of a document signed this way. That depends on the law that applies to you and on the person or institution that receives the document. If a particular kind of signature is required, ask the recipient."]),
            ("Your documents", [
                "Your documents are yours. They stay on your device, and we cannot see them.",
                "You are responsible for what you scan, change, sign and send, and for having the right to do so. Do not use Fila to alter a document in a way that deceives someone."]),
            ("Fila Pro", [
                "Scanning, signing and sending are free. Fila Pro is sold through the App Store, either as a yearly subscription or as a one-time purchase. The price is shown in the app before you buy.",
                "A subscription renews each year until you cancel it in your App Store settings. Payments and refunds are handled by Apple under its own terms."]),
            ("Accuracy", ["Scanning and text recognition can make mistakes. Check a document before you send it, especially names, numbers and dates."]),
            ("Liability", [
                "Fila is provided as it is. To the extent the law allows, we are not liable for losses that follow from using the app or from documents made with it.",
                "Nothing in these terms limits the rights you have as a consumer under the law of your country."]),
            ("Changes", ["We may update these terms. The new version will be published on this page with a new date."]),
            ("Governing law", ["These terms are governed by the law of Romania. This does not take away the protection you have under the mandatory consumer law of the country where you live."]),
            ("Contact", [f"{WHO['en']} · {EMAIL}"]),
        ]),
        "ro": ("Termeni de utilizare", "Condițiile în care folosești Filă.", [
            ("Acordul", [
                "Folosind Filă accepți acești termeni. Dacă nu ești de acord cu ei, te rugăm să nu folosești aplicația.",
                "Alături de acești termeni se aplică acordul de licență standard al Apple pentru aplicații."]),
            ("Ce face Filă", ["Filă scanează documente pe hârtie cu camera iPhone-ului, te lasă să pui pe pagină semnătură, text, date și bife și trimite rezultatul ca fișier. Filă Pro adaugă unelte de editare, cum ar fi schimbarea textului dintr-un PDF."]),
            ("Semnături", [
                "Filă pune pe document, ca imagine, semnătura pe care o desenezi sau o iei de pe hârtie.",
                "Filă nu oferă semnătură electronică calificată sau bazată pe certificat. Nu facem nicio afirmație despre efectul juridic al unui document semnat astfel. Acesta depinde de legea care ți se aplică și de persoana sau instituția care primește documentul. Dacă se cere un anumit fel de semnătură, întreabă destinatarul."]),
            ("Documentele tale", [
                "Documentele sunt ale tale. Rămân pe dispozitivul tău și noi nu le putem vedea.",
                "Răspunzi de ce scanezi, schimbi, semnezi și trimiți și de dreptul tău de a face asta. Nu folosi Filă ca să modifici un document într-un fel care înșală pe cineva."]),
            ("Filă Pro", [
                "Scanatul, semnatul și trimisul sunt gratuite. Filă Pro se vinde prin App Store, ca abonament anual sau ca plată unică. Prețul e afișat în aplicație înainte să cumperi.",
                "Abonamentul se reînnoiește în fiecare an până îl anulezi din setările App Store. Plățile și rambursările sunt gestionate de Apple, după termenii săi."]),
            ("Acuratețe", ["Scanarea și recunoașterea textului pot greși. Verifică documentul înainte să-l trimiți, mai ales numele, cifrele și datele."]),
            ("Răspundere", [
                "Filă e oferită așa cum este. În măsura permisă de lege, nu răspundem de pierderile care decurg din folosirea aplicației sau din documentele făcute cu ea.",
                "Nimic din acești termeni nu limitează drepturile pe care le ai în calitate de consumator, după legea țării tale."]),
            ("Schimbări", ["Putem actualiza acești termeni. Versiunea nouă va fi publicată pe această pagină, cu o dată nouă."]),
            ("Legea aplicabilă", ["Acești termeni sunt guvernați de legea română. Asta nu îți ia protecția pe care o ai prin legile obligatorii privind consumatorii din țara în care locuiești."]),
            ("Contact", [f"{WHO['ro']} · {EMAIL}"]),
        ]),
    },
    "support": {
        "en": ("Support", "Help with Fila, and how to reach us.", [
            ("Write to us", [f"{EMAIL}", "Tell us what you were doing and what happened. Please do not attach documents that contain personal data."]),
            ("Where are my documents?", ["On your iPhone, in Fila. Open the pile from the corner of the camera screen. Nothing is uploaded anywhere."]),
            ("How do I sign a PDF someone sent me?", ["In the app where you received it, such as Mail or WhatsApp, open the share menu and choose “Sign with Fila”. Sign the page, then send it back."]),
            ("I deleted a document by mistake", ["Right after deleting, tap Undo. Later, open the pile and look in Recently Deleted, where documents are kept for 30 days."]),
            ("The camera does not start", ["Open Settings on your iPhone, find Fila, and allow access to the camera."]),
            ("Does Fila work without an internet connection?", ["Yes. Scanning, signing and editing happen on your phone. You need a connection only for the app you send the document with."]),
            ("How do I remove everything?", ["Delete the documents you no longer need inside the app, or delete the app. Deleting the app removes everything Fila stored on the phone."]),
            ("Purchases", ["Fila Pro is bought through the App Store. To get it back on a new phone, use Restore Purchases in the app. For refunds, contact Apple."]),
        ]),
        "ro": ("Suport", "Ajutor pentru Filă și cum ne găsești.", [
            ("Scrie-ne", [f"{EMAIL}", "Spune-ne ce făceai și ce s-a întâmplat. Te rugăm să nu atașezi documente cu date personale."]),
            ("Unde sunt documentele mele?", ["Pe iPhone-ul tău, în Filă. Deschide teancul din colțul ecranului cu camera. Nimic nu e încărcat nicăieri."]),
            ("Cum semnez un PDF primit de la cineva?", ["În aplicația în care l-ai primit, de exemplu Mail sau WhatsApp, deschide meniul de partajare și alege „Semnează cu Filă”. Semnezi pagina, apoi o trimiți înapoi."]),
            ("Am șters un document din greșeală", ["Imediat după ștergere, atinge „Anulează”. Mai târziu, deschide teancul și caută în „Șterse recent”, unde documentele sunt ținute 30 de zile."]),
            ("Camera nu pornește", ["Deschide Setările iPhone-ului, caută Filă și permite accesul la cameră."]),
            ("Merge Filă fără internet?", ["Da. Scanatul, semnatul și editarea se fac pe telefon. Ai nevoie de conexiune doar pentru aplicația cu care trimiți documentul."]),
            ("Cum șterg tot?", ["Șterge din aplicație documentele de care nu mai ai nevoie sau șterge aplicația. Ștergerea aplicației șterge tot ce a păstrat Filă pe telefon."]),
            ("Cumpărături", ["Filă Pro se cumpără prin App Store. Ca să o ai din nou pe un telefon nou, folosește „Restaurează cumpărăturile” din aplicație. Pentru rambursări, contactează Apple."]),
        ]),
    },
}
