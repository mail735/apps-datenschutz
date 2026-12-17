#!/usr/bin/env python3
"""Erzeugt die statische Datenschutz-Website (DE + EN, FR wo vorhanden) für Jakobs Apps."""
import html, os, sys

OUT = sys.argv[1]
MAIL = "mail@jakobschmitt.com"
NAME = "Jakob Schmitt"
STAND_DE = "17. Dezember 2026"
STAND_EN = "17 December 2026"
STAND_FR = "17 décembre 2026"
# Stand der Übersicht: neuester Eintrag einer App (index.html ändert sich mit jeder neuen App).
INDEX_STAND_DE = "14. Dezember 2026"
INDEX_STAND_EN = "14 December 2026"

APPS = [
  {
    "slug": "haltung", "name": "Haltung",
    "kurz_de": "Erinnert dich an eine aufrechte Handyhaltung.",
    "kurz_en": "Reminds you to hold your phone upright.",
    "daten_de": [
      "<b>Bewegungssensor des iPhones</b> (Neigung): Die App misst kurz, wie du das iPhone hältst. Die Messwerte und deine Statistik werden nur auf deinem Gerät gespeichert.",
      "<b>Kopfbewegung über AirPods</b> (nur wenn du die Funktion nutzt und Apple dies erlaubt): wird auf dem Gerät ausgewertet und nicht gespeichert oder übertragen.",
      "<b>Mitteilungen</b>: Erinnerungen werden auf dem Gerät geplant.",
      "<b>Einstellungen</b> (z. B. Zeiten, Händigkeit): nur auf deinem Gerät.",
      "Die App öffnet auf deinen Wunsch andere Apps (z. B. über Kurzbefehle). Dabei werden keine Daten aus Haltung übergeben.",
    ],
    "daten_en": [
      "<b>iPhone motion sensor</b> (tilt): the app briefly measures how you hold your iPhone. Measurements and your statistics are stored on your device only.",
      "<b>Head movement via AirPods</b> (only if you use this feature and Apple permits it): processed on the device, not stored or transmitted.",
      "<b>Notifications</b>: reminders are scheduled on the device.",
      "<b>Settings</b> (e.g. times, handedness): stored on your device only.",
      "At your request the app opens other apps (e.g. via Shortcuts). No data from Haltung is passed on.",
    ],
    "server_de": "Die App sendet keine Daten an mich oder an Dritte. Sie enthält keine Werbung, kein Tracking und keine Analyse-Werkzeuge.",
    "server_en": "The app does not send any data to me or to third parties. It contains no advertising, no tracking and no analytics.",
    "extra_de": "Haltung ist kein Medizinprodukt und ersetzt keine ärztliche Beratung.",
    "extra_en": "Haltung is not a medical device and does not replace medical advice.",
  },
  {
    "slug": "moonmouth", "name": "Moonmouth",
    "kurz_de": "Hört nachts zu und hebt kurze Ausschnitte auf, wenn es lauter wird.",
    "kurz_en": "Listens at night and keeps short clips when it gets louder.",
    "daten_de": [
      "<b>Mikrofon</b>: Während einer Aufnahme-Nacht hört die App zu. Gespeichert werden nur kurze Ausschnitte, wenn es lauter wird als deine Schwelle.",
      "<b>Spracherkennung</b>: Ausschnitte werden mit Apples Spracherkennung auf dem Gerät mitgeschrieben.",
      "Ausschnitte, Mitschriften und Einstellungen werden nur auf deinem Gerät gespeichert. Du kannst sie in der App oder durch Löschen der App entfernen.",
    ],
    "daten_en": [
      "<b>Microphone</b>: during a recording night the app listens. Only short clips are kept when it gets louder than your threshold.",
      "<b>Speech recognition</b>: clips are transcribed on the device using Apple's speech recognition.",
      "Clips, transcripts and settings are stored on your device only. You can remove them in the app or by deleting the app.",
    ],
    "server_de": "Die App sendet keine Aufnahmen oder Texte an mich oder an Dritte. Sie enthält keine Werbung, kein Tracking und keine Analyse-Werkzeuge.",
    "server_en": "The app does not send recordings or text to me or to third parties. It contains no advertising, no tracking and no analytics.",
    "extra_de": "Moonmouth ist kein Medizinprodukt und dient nicht der Diagnose von Schlafstörungen.",
    "extra_en": "Moonmouth is not a medical device and is not intended to diagnose sleep disorders.",
  },
  {
    "slug": "strayback", "name": "Strayback",
    "kurz_de": "Hilft dir, beim Zuhören dranzubleiben.",
    "kurz_en": "Helps you stay with what you are listening to.",
    "daten_de": [
      "<b>Audiodateien</b>, die du selbst in die App holst (z. B. aus Dateien oder als Podcast-Folge), werden auf deinem Gerät gespeichert.",
      "<b>Spracherkennung</b>: Die App schreibt Audio mit Apples Spracherkennung auf dem Gerät mit. Ton und Text verlassen das Gerät nicht.",
      "<b>Fortschritt und Einstellungen</b>: nur auf deinem Gerät (auch für das Widget).",
    ],
    "daten_en": [
      "<b>Audio files</b> you add yourself (e.g. from Files or as a podcast episode) are stored on your device.",
      "<b>Speech recognition</b>: the app transcribes audio on the device using Apple's speech recognition. Audio and text do not leave the device.",
      "<b>Progress and settings</b>: stored on your device only (also for the widget).",
    ],
    "server_de": "Wenn du einen Podcast hinzufügst, ruft die App die Feed-Adresse ab, die du eingibst, und lädt von dort Folgen herunter. Für Links aus Apple Podcasts fragt sie Apples öffentlichen Suchdienst (itunes.apple.com) nach der Feed-Adresse. Dabei sieht der jeweilige Server technisch notwendige Daten wie deine IP-Adresse; es gelten die Datenschutzbestimmungen dieser Anbieter. An mich werden keine Daten gesendet. Keine Werbung, kein Tracking, keine Analyse-Werkzeuge.",
    "server_en": "When you add a podcast, the app fetches the feed address you enter and downloads episodes from there. For Apple Podcasts links it asks Apple's public search service (itunes.apple.com) for the feed address. These servers technically see data such as your IP address; their privacy policies apply. No data is sent to me. No advertising, no tracking, no analytics.",
    "extra_de": "", "extra_en": "",
  },
  {
    "slug": "takt", "name": "Takt",
    "kurz_de": "Tagesplaner, der deinen Plan vom Mac auf das iPhone bringt.",
    "kurz_en": "Day planner that brings your plan from the Mac to the iPhone.",
    "daten_de": [
      "<b>Dateien in deinem iCloud Drive</b>: Die App liest die Plan-Datei aus dem Ordner, den du selbst auswählst, und speichert eine Kopie auf dem Gerät. Die Übertragung macht Apple iCloud, nicht ich.",
      "<b>Standort und WLAN-Name</b> (nur wenn du es erlaubst): Die App erkennt daraus nur, ob du zuhause oder unterwegs bist, und legt diesen Zustand in deinem eigenen iCloud-Ordner ab. Koordinaten verlassen das iPhone nicht.",
      "<b>Mitteilungen</b>: Erinnerungen und Pausen werden auf dem Gerät geplant.",
      "<b>Widgets</b>: zeigen Daten aus demselben Speicher auf deinem Gerät.",
    ],
    "daten_en": [
      "<b>Files in your iCloud Drive</b>: the app reads the plan file from the folder you choose and keeps a copy on the device. Apple iCloud does the transfer, not me.",
      "<b>Location and Wi-Fi name</b> (only if you allow it): the app only derives whether you are at home or away and stores that state in your own iCloud folder. Coordinates do not leave the iPhone.",
      "<b>Notifications</b>: reminders and breaks are scheduled on the device.",
      "<b>Widgets</b>: show data from the same storage on your device.",
    ],
    "server_de": "Die App betreibt keinen eigenen Server und sendet keine Daten an mich oder an Dritte. Für iCloud gilt die Datenschutzerklärung von Apple. Keine Werbung, kein Tracking, keine Analyse-Werkzeuge.",
    "server_en": "The app runs no server of its own and sends no data to me or to third parties. Apple's privacy policy applies to iCloud. No advertising, no tracking, no analytics.",
    "extra_de": "", "extra_en": "",
  },
  {
    "slug": "kiezschatten", "name": "Kiezschatten",
    "kurz_de": "Fußwege mit mehr Schatten.",
    "kurz_en": "Walking routes with more shade.",
    "daten_de": [
      "<b>Standort</b> (nur wenn du es erlaubst): als Startpunkt und für die Navigation entlang der Route, auch bei gesperrtem Bildschirm, solange du navigierst.",
      "<b>Kalender</b> (nur wenn du es erlaubst): Die App liest Termine mit Ort der nächsten 7 Tage, um sie als Ziel anzubieten. Sie ändert und verschickt keine Termine.",
      "<b>Kartendaten</b> für einige Städte sind in der App enthalten; Routen werden damit auf dem Gerät berechnet.",
      "<b>Favoriten und Einstellungen</b>: nur auf deinem Gerät.",
      "Mit der Apple Watch tauscht die App Routendaten direkt zwischen deinen Geräten aus.",
    ],
    "daten_en": [
      "<b>Location</b> (only if you allow it): as a starting point and for navigating along the route, also with a locked screen while you navigate.",
      "<b>Calendar</b> (only if you allow it): the app reads events with a location in the next 7 days to offer them as destinations. It does not change or send events.",
      "<b>Map data</b> for some cities is included in the app; routes are calculated on the device.",
      "<b>Favourites and settings</b>: stored on your device only.",
      "With Apple Watch, the app exchanges route data directly between your devices.",
    ],
    "server_de": "Fehlen Kartendaten für ein Gebiet, fragt die App öffentliche OpenStreetMap-Overpass-Server (z. B. overpass-api.de, overpass.kumi.systems, overpass.private.coffee) nach Wegen in einem Kartenausschnitt um Start und Ziel. Für Wetter und Sonnenstand-Hinweise fragt sie Open-Meteo (api.open-meteo.com) mit gerundeten Koordinaten des Gebiets. Für die Adresssuche nutzt sie Apple Karten (MapKit); dafür gilt die Datenschutzerklärung von Apple. Diese Server sehen technisch notwendige Daten wie deine IP-Adresse und den abgefragten Kartenausschnitt; es gelten ihre Datenschutzbestimmungen. An mich werden keine Daten gesendet. Keine Werbung, kein Tracking, keine Analyse-Werkzeuge.",
    "server_en": "If map data for an area is missing, the app asks public OpenStreetMap Overpass servers (e.g. overpass-api.de, overpass.kumi.systems, overpass.private.coffee) for paths in a map area around start and destination. For weather and sun hints it asks Open-Meteo (api.open-meteo.com) with rounded coordinates of the area. Address search uses Apple Maps (MapKit); Apple's privacy policy applies. These servers technically see data such as your IP address and the requested map area; their privacy policies apply. No data is sent to me. No advertising, no tracking, no analytics.",
    "extra_de": "Routen sind Vorschläge. Verkehrsregeln, Schilder und deine eigene Sicht gehen immer vor.",
    "extra_en": "Routes are suggestions. Traffic rules, signs and your own judgement always take priority.",
  },
  {
    "slug": "weggabel", "name": "Weggabel",
    "stand_de": "17. Dezember 2026", "stand_en": "17 December 2026", "stand_fr": "17 décembre 2026",
    "kurz_de": "Hilft dir bei einer Entscheidung: Optionen nach deinen eigenen Kriterien bewerten und vergleichen.",
    "kurz_en": "Helps you make a decision: rate and compare options against your own criteria.",
    "kurz_fr": "T’aide à prendre une décision : tu évalues et compares des options selon tes propres critères.",
    "daten_de": [
      "<b>Deine Entscheidungen</b> (Titel, Optionen, Kriterien, Gewichte, Bewertungen): auf deinem Gerät, in einer Datei der App, geschützt durch den Dateischutz von iOS. Hast du Geräte-Backups eingeschaltet (iCloud oder Computer), ist diese Datei wie die Daten anderer Apps darin enthalten; ich habe darauf keinen Zugriff.",
      "<b>Teilen und Import</b>: Eine Entscheidung verlässt dein Gerät nur, wenn du sie selbst über „Exportieren“, „Alle exportieren“ oder – nach beschädigten Daten – „Zur Seite gelegte Datei teilen“ als Datei weitergibst. Wohin sie geht, entscheidest du (z. B. AirDrop, Mail, Dateien). Beim Import liest die App nur die Datei, die du auswählst.",
      "<b>„Schreib mir“</b>: Tippst du darauf, öffnet sich ein E-Mail-Entwurf in deiner Mail-App mit App-Version, iOS-Version und Gerätemodell. Du siehst den Entwurf und entscheidest, ob du ihn sendest.",
      "<b>App-Zustand</b> (nur der Vermerk, ob die Einführung beim ersten Start schon gezeigt wurde): nur auf deinem Gerät.",
      "Die App braucht keine Berechtigungen (kein Standort, keine Kontakte, kein Kalender) und kein Konto.",
    ],
    "daten_en": [
      "<b>Your decisions</b> (title, options, criteria, importance, ratings): stored on your device, in a file of the app protected by iOS data protection. If you have device backups turned on (iCloud or computer), this file is included like other apps’ data; I have no access to it.",
      "<b>Sharing and import</b>: a decision leaves your device only if you share it yourself as a file via “Export”, “Export All” or, after damaged data, “Share Set-Aside File”. You decide where it goes (e.g. AirDrop, Mail, Files). On import, the app reads only the file you pick.",
      "<b>“Write to Me”</b>: tapping it opens an email draft in your mail app with the app version, iOS version and device model. You see the draft and decide whether to send it.",
      "<b>App state</b> (only whether the first-launch intro has already been shown): stored on your device only.",
      "The app needs no permissions (no location, contacts or calendar) and no account.",
    ],
    "daten_fr": [
      "<b>Tes décisions</b> (titre, options, critères, importance, notes) : enregistrées sur ton appareil, dans un fichier de l’app protégé par la protection des données d’iOS. Si tu as activé les sauvegardes de l’appareil (iCloud ou ordinateur), ce fichier y est inclus comme les données des autres apps ; je n’y ai pas accès.",
      "<b>Partage et import</b> : une décision ne quitte ton appareil que si tu la partages toi-même sous forme de fichier via « Exporter », « Tout exporter » ou, après des données endommagées, « Partager le fichier mis de côté ». C’est toi qui choisis où elle va (par ex. AirDrop, Mail, Fichiers). À l’import, l’app lit uniquement le fichier que tu choisis.",
      "<b>« Écris-moi »</b> : si tu touches ce bouton, un brouillon d’e-mail s’ouvre dans ton app de messagerie avec la version de l’app, la version d’iOS et le modèle de l’appareil. Tu vois le brouillon et décides de l’envoyer ou non.",
      "<b>État de l’app</b> (uniquement le repère indiquant si l’introduction a déjà été affichée) : enregistré uniquement sur ton appareil.",
      "L’app ne demande aucune autorisation (ni localisation, ni contacts, ni calendrier) ni aucun compte.",
    ],
    "server_de": "Die App stellt keine Internetverbindung her: Sie sendet keine Daten an mich oder an Dritte. Keine Werbung, kein Tracking, keine Analyse-Werkzeuge.",
    "server_en": "The app makes no internet connection: it sends no data to me or to third parties. No advertising, no tracking, no analytics.",
    "server_fr": "L’app n’établit aucune connexion Internet : elle n’envoie aucune donnée ni à moi ni à des tiers. Pas de publicité, pas de pistage, pas d’outils d’analyse.",
    "extra_de": "Weggabel rechnet nur mit deinen eigenen Gewichten und Bewertungen. Die Rangfolge hilft beim Nachdenken; sie ist keine Empfehlung.",
    "extra_en": "Weggabel only calculates with your own importance settings and ratings. The ranking helps you think; it is not a recommendation.",
    "extra_fr": "Weggabel calcule uniquement avec tes propres réglages d’importance et notes. Le classement t’aide à réfléchir ; ce n’est pas une recommandation.",
  },
]

CSS = """
:root{--bg:#fbfaf7;--fg:#1d1d1f;--muted:#5f5f66;--line:#e3e1da;--link:#0b5cad}
@media (prefers-color-scheme:dark){:root{--bg:#141416;--fg:#f2f2f4;--muted:#a6a6ad;--line:#2c2c30;--link:#6fb1ff}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:720px;margin:0 auto;padding:32px 16px 64px}h1{font-size:1.7rem;line-height:1.2;margin:.2em 0 .4em}
h2{font-size:1.15rem;margin:1.8em 0 .4em}a{color:var(--link)}.muted{color:var(--muted);font-size:.92rem}
ul{padding-left:1.2em}li{margin:.35em 0}nav{font-size:.92rem;margin-bottom:1.2em}nav a{margin-right:.8em}
.apps li{margin:.7em 0}.lang{float:right;margin-left:.8em}footer{margin-top:3em;border-top:1px solid var(--line);padding-top:1em}
"""

def page(title, lang, body):
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>{html.escape(title)}</title><style>{CSS}</style></head>
<body><main>{body}</main></body></html>
"""

def app_page_fr(a):
    tf = "https://www.apple.com/legal/privacy/data/fr/test-flight/"
    li = "".join(f"<li>{x}</li>" for x in a["daten_fr"])
    extra = a.get("extra_fr", "")
    body = f"""<nav><a href="index.html">← Toutes les apps</a><span class="lang"><a href="{a['slug']}.html">Deutsch</a><a href="{a['slug']}-en.html">English</a></span></nav>
<h1>Politique de confidentialité de {a['name']}</h1>
<p class="muted">Dernière mise à jour : {a.get("stand_fr", STAND_FR)}</p>
<p>{a['kurz_fr']}</p>
<h2>Responsable du traitement</h2>
<p>{NAME}<br>E-mail : <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>Données traitées par l’app</h2>
<ul>{li}</ul>
<h2>Serveurs et services tiers</h2>
<p>{a['server_fr']}</p>
<h2>Phase de test via TestFlight</h2>
<p>L’app est actuellement distribuée via TestFlight d’Apple à des testeuses et testeurs invités. Si tu acceptes une invitation, Apple me transmet ton nom et ton adresse e-mail (que j’ai indiqués pour l’invitation) ainsi que les informations qu’Apple communique aux développeurs, par exemple le modèle de l’appareil, la version du système, des données d’installation et de session, des rapports de plantage et les commentaires que tu envoies toi-même. Apple traite ces données selon sa propre politique : <a href="{tf}">TestFlight et confidentialité (Apple)</a>. J’utilise ces informations uniquement pour tester et améliorer l’app. Je les conserve tant que tu fais partie du groupe de test et je les supprime dès que je n’ai plus besoin de testeurs pour cette app ou que tu arrêtes d’y participer. Tu peux arrêter à tout moment : un court e-mail suffit, ou supprime l’app dans TestFlight.</p>
<h2>Base juridique</h2>
<p>Le traitement sur ton appareil a lieu parce que tu utilises l’app. Pour les données TestFlight, la base juridique est ta participation au test (art. 6, par. 1, point b du RGPD) et mon intérêt légitime au bon déroulement des tests (art. 6, par. 1, point f du RGPD).</p>
<h2>Tes droits</h2>
<p>Tu as le droit d’accès, de rectification, d’effacement, de limitation du traitement, de portabilité des données et d’opposition (art. 15 à 21 du RGPD). Il suffit de m’écrire un e-mail. Tu peux aussi introduire une réclamation auprès d’une autorité de protection des données. Les données enregistrées uniquement sur ton appareil sont supprimées quand tu supprimes l’app.</p>
{f'<h2>Remarque</h2><p>{extra}</p>' if extra else ''}
<footer class="muted">Questions sur la confidentialité : <a href="mailto:{MAIL}">{MAIL}</a></footer>"""
    return page(f"Confidentialité – {a['name']}", "fr", body)

def app_page(a, lang):
    de = lang == "de"
    # Mehrere Sprachlinks in EINEM rechts schwebenden Block: Lese- und Tab-Reihenfolge = Anzeige-Reihenfolge.
    def langs(other, label):
        if "daten_fr" not in a:
            return f'<a class="lang" href="{other}">{label}</a>'
        return f'<span class="lang"><a href="{a["slug"]}-fr.html">Français</a><a href="{other}">{label}</a></span>'

    other = f"{a['slug']}-en.html" if de else f"{a['slug']}.html"
    t = f"Datenschutz – {a['name']}" if de else f"Privacy policy – {a['name']}"
    li = "".join(f"<li>{x}</li>" for x in (a["daten_de"] if de else a["daten_en"]))
    extra = a["extra_de"] if de else a["extra_en"]
    tf = ("https://www.apple.com/legal/privacy/data/de/test-flight/" if de
          else "https://www.apple.com/legal/privacy/data/en/test-flight/")
    if de:
        body = f"""<nav><a href="index.html">← Alle Apps</a>{langs(other, "English")}</nav>
<h1>Datenschutzerklärung für {a['name']}</h1>
<p class="muted">Stand: {a.get("stand_de", STAND_DE)}</p>
<p>{a['kurz_de']}</p>
<h2>Verantwortlicher</h2>
<p>{NAME}<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>Welche Daten die App verarbeitet</h2>
<ul>{li}</ul>
<h2>Server und Drittdienste</h2>
<p>{a['server_de']}</p>
<h2>Testphase über TestFlight</h2>
<p>Die App wird derzeit über Apples TestFlight an eingeladene Testerinnen und Tester verteilt. Wenn du eine Einladung annimmst, erhalte ich von Apple deinen Namen und deine E-Mail-Adresse (die ich für die Einladung angegeben habe) sowie Angaben, die Apple an Entwickler weitergibt, zum Beispiel Gerätemodell, Systemversion, Installations- und Sitzungsdaten, Absturzberichte und Feedback, das du selbst sendest. Apple verarbeitet diese Daten nach eigener Erklärung: <a href="{tf}">TestFlight und Datenschutz (Apple)</a>. Ich nutze diese Angaben nur, um die App zu testen und zu verbessern. Ich bewahre sie auf, solange du zum Testkreis gehörst, und lösche sie, sobald ich für diese App keine Tests mehr brauche oder du die Teilnahme beendest. Du kannst jederzeit aussteigen: Eine kurze E-Mail genügt, oder du löschst die App in TestFlight.</p>
<h2>Rechtsgrundlage</h2>
<p>Die Verarbeitung auf deinem Gerät geschieht, weil du die App nutzt. Für Daten aus TestFlight ist die Rechtsgrundlage dein Interesse und mein berechtigtes Interesse an einem funktionierenden Test (Art. 6 Abs. 1 lit. b und f DSGVO).</p>
<h2>Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch (Art. 15–21 DSGVO). Schreib mir dazu einfach eine E-Mail. Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren. Daten, die nur auf deinem Gerät liegen, löschst du selbst, indem du die App löschst.</p>
{f'<h2>Hinweis</h2><p>{extra}</p>' if extra else ''}
<footer class="muted">Fragen zum Datenschutz: <a href="mailto:{MAIL}">{MAIL}</a></footer>"""
    else:
        body = f"""<nav><a href="index.html">← All apps</a>{langs(other, "Deutsch")}</nav>
<h1>Privacy policy for {a['name']}</h1>
<p class="muted">Last updated: {a.get("stand_en", STAND_EN)}</p>
<p>{a['kurz_en']}</p>
<h2>Controller</h2>
<p>{NAME}<br>Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>What data the app processes</h2>
<ul>{li}</ul>
<h2>Servers and third-party services</h2>
<p>{a['server_en']}</p>
<h2>Testing via TestFlight</h2>
<p>The app is currently distributed to invited testers via Apple's TestFlight. When you accept an invitation, Apple provides me with your name and email address (which I entered for the invitation) and information Apple shares with developers, such as device model, OS version, installation and session data, crash reports and feedback you send yourself. Apple processes this data according to its own policy: <a href="{tf}">TestFlight &amp; Privacy (Apple)</a>. I use this information only to test and improve the app. I keep it while you are part of the test group and delete it once I no longer need testers for this app or you stop participating. You can leave at any time: a short email is enough, or remove the app in TestFlight.</p>
<h2>Legal basis</h2>
<p>Processing on your device happens because you use the app. For TestFlight data, the legal basis is your interest and my legitimate interest in a working test (Art. 6(1)(b) and (f) GDPR).</p>
<h2>Your rights</h2>
<p>You have the right of access, rectification, erasure, restriction of processing, data portability and objection (Art. 15–21 GDPR). Just send me an email. You may also lodge a complaint with a data protection supervisory authority. Data stored only on your device is removed by deleting the app.</p>
{f'<h2>Note</h2><p>{extra}</p>' if extra else ''}
<footer class="muted">Privacy questions: <a href="mailto:{MAIL}">{MAIL}</a></footer>"""
    return page(t, lang, body)

os.makedirs(OUT, exist_ok=True)
items = "".join(
    f'<li><b>{a["name"]}</b> – {a["kurz_de"]}<br><a href="{a["slug"]}.html">Datenschutz (Deutsch)</a> · <a href="{a["slug"]}-en.html">Privacy policy (English)</a>' + (f' · <a href="{a["slug"]}-fr.html">Confidentialité (français)</a>' if "daten_fr" in a else "") + '</li>'
    for a in APPS)
index = page("Apps von Jakob Schmitt – Datenschutz", "de", f"""<h1>Apps von Jakob Schmitt</h1>
<p>Datenschutzerklärungen für meine Apps in der Testphase. <span class="muted">Privacy policies for my apps in testing.</span></p>
<ul class="apps">{items}</ul>
<footer class="muted">Kontakt / Contact: {NAME} · <a href="mailto:{MAIL}">{MAIL}</a> · Stand: {INDEX_STAND_DE} · Last updated: {INDEX_STAND_EN}</footer>""")
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(index)
for a in APPS:
    open(os.path.join(OUT, f"{a['slug']}.html"), "w", encoding="utf-8").write(app_page(a, "de"))
    open(os.path.join(OUT, f"{a['slug']}-en.html"), "w", encoding="utf-8").write(app_page(a, "en"))
    if "daten_fr" in a:
        open(os.path.join(OUT, f"{a['slug']}-fr.html"), "w", encoding="utf-8").write(app_page_fr(a))
open(os.path.join(OUT, ".nojekyll"), "w", encoding="utf-8").write("")
open(os.path.join(OUT, "README.md"), "w", encoding="utf-8").write("# apps-datenschutz\n\nDatenschutzerklärungen (DE/EN, FR wo vorhanden) für Apps von Jakob Schmitt. Erzeugt mit `gen_site.py`.\n")
print("ok", len(APPS))
