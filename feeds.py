"""
Weltblick – Nachrichten-Sammler
================================
Holt die RSS-Feeds der Quellen unten ab, sortiert jede Meldung in
Thema, Unterthema und Land und schreibt alles in die Datei news.json.
Die Webseite (index.html) liest diese Datei und zeigt die Meldungen an.

Starten:   python feeds.py
Benötigt:  pip install feedparser

Es wird nie ein ganzer Artikel übernommen. Bei normalen Verlagen speichert
das Programm im vorsichtigen Modus nur Schlagzeile und Link (siehe VORSICHTIG).
"""

import json
import re
import html
import calendar
import socket
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime

import feedparser

# ---------------------------------------------------------------------------
# EINSTELLUNGEN
# ---------------------------------------------------------------------------

AUSGABE = "news.json"
MAX_ALTER_STUNDEN = 48        # ältere Meldungen fliegen raus
MAX_MELDUNGEN = 500           # so viele Meldungen höchstens in news.json
MAX_PRO_QUELLE = 15           # damit keine Quelle alles überflutet
GLEICHZEITIG = 12             # so viele Feeds werden parallel abgeholt
ZEITLIMIT_SEKUNDEN = 15       # länger wird auf keinen Feed gewartet

# RECHTLICH VORSICHTIGER MODUS (empfohlen, siehe ANLEITUNG.md):
# Bei Quellen der Stufe "presse" werden NUR Schlagzeile und Link gespeichert,
# kein Anrisstext und kein Bild. Quellen der Stufe "frei" (gemeinfrei oder
# freie Lizenz wie CC BY) dürfen einen kurzen Anriss und ein Bild zeigen.
VORSICHTIG = True
NUR_FREIE_QUELLEN = False     # True = Verlagsquellen ganz weglassen

# Die Liste aller Quellen steht in quellen.py (dort bearbeiten).
from quellen import QUELLEN, QUELLEN_ART, VIDEO_KANAELE

# Meldungen mit diesen Wörtern am Anfang der Schlagzeile werden übersprungen
# (z. B. bezahlte Anzeigen).
SPERRWOERTER = ("anzeige:", "werbung:", "sponsored")

# ---------------------------------------------------------------------------
# STICHWÖRTER: daran erkennt das Programm Thema, Unterthema und Land.
# Einfach Wörter ergänzen, wenn etwas falsch einsortiert wird.
# Alles klein schreiben.
# ---------------------------------------------------------------------------

UNTERTHEMEN = {
    # Unterthema: (Thema, [Stichwörter])
    # Krieg (aktuelle Kriege) – steht oben, damit es bei Gleichstand gewinnt
    "ukr":   ("krg", ["ukraine", "ukraine-krieg", "ukrainekrieg", "selenskyj", "zelensky", "kiew", "kyiv", "charkiw", "donbass", "frontlinie", "russische angriffe", "russian strikes"]),
    "nah":   ("krg", ["gaza", "hamas", "hisbollah", "hezbollah", "westjordanland", "west bank", "israelische armee", "idf", "iran-krieg", "nahost-krieg"]),
    "sud":   ("krg", ["sudan", "el fasher", "kordofan", "darfur", "khartum", "khartoum", "rsf-miliz"]),
    "mya":   ("krg", ["myanmar", "junta"]),
    "konf":  ("krg", ["krieg", "kämpfe", "fighting", "rebellen", "rebels", "miliz", " war ", "waffenruhe", "ceasefire", "luftangriff", "airstrike", "offensive", "truppen", "troops", "gefechte", "militärschlag"]),
    "wahl":  ("pol", ["wahl", "election", "voters", "poll", "wahlkampf", "umfrage", "ministerpräsident", "kanzlerkandidat"]),
    "eu":    ("pol", ["eu-", "europäische union", "brüssel", "eu-kommission", "europaparlament"]),
    "aus":   ("pol", ["ukraine", "russia", "middle east", "war", "russland", "nahost", "israel", "gaza", "iran", "china", "syrien", "nato"]),
    "deu":   ("pol", ["bundestag", "bundesregierung", "koalition", "kanzler", "cdu", "spd", "grüne", "afd", "fdp", "linke", "minister"]),
    "kry":   ("fin", ["bitcoin", "crypto", "krypto", "ethereum", "blockchain", "solana", "xrp", "token", "etf auf", "stablecoin"]),
    "boe":   ("fin", ["dax", "stocks", "shares", "wall street", "markets", "börse", "aktie", "aktien", "dow jones", "nasdaq", "anleger", "kurs"]),
    "imm":   ("fin", ["immobilie", "miete", "mieten", "wohnungsmarkt", "bauzinsen"]),
    "unt":   ("fin", ["stellenabbau", "konzern", "umsatz", "gewinn", "insolvenz", "übernahme", "audi", "volkswagen", "siemens"]),
    "wirt":  ("fin", ["wirtschaft", "leitzins", "zentralbank", "notenbank", "fed ", "central bank", "interest rate", "arbeitsmarkt", "export", "economy", "inflation", "tariff", "inflation", "zinsen", "ezb", "konjunktur", "rezession", "haushalt", "steuer"]),
    "fb":    ("spo", ["bundesliga", "kimmich", "kompany", "bayern", "dortmund", "inter mailand", "leipzig", "old trafford", "ligue 1", "rote karte", "cl-", "erstligist", "zwangsabstieg", "topspiel", "ex-klub", "premier league", "soccer", "champions league", "fußball", "fc bayern", "bvb", "dfb", "elfmeter", "tor ", "trainer"]),
    "bb":    ("spo", ["nba", "spurs", "celtics", "lakers", "knicks", "bucks", "nuggets", "thunder", "wemby", "wembanyama", "tatum", "lebron", "curry", "basketball", "bbl", "baskets"]),
    "nfl":   ("spo", ["nfl", "quarterback", "super bowl", "touchdown"]),
    "hb":    ("spo", ["handball"]),
    "eh":    ("spo", ["nhl", "draisaitl", "oilers", "grizzlys", "straubing", "eisbären", "krefeld pinguine", "shootout", "doppelpack", "eishockey", "del "]),
    "darts": ("spo", ["darts"]),
    "f1":    ("spo", ["formel 1", "formel-1", "grand prix", "verstappen", "hamilton"]),
    "ten":   ("spo", ["tennis", "wimbledon", "atp", "wta", "zverev"]),
    "wet":   ("nat", ["wetter", "earthquake", "erdbeben", "storm", "flood", "hurricane", "glatteis", "unwetter", "sturm", "schnee", "hitze", "regen", "dwd"]),
    "kli":   ("nat", ["klima", "dürre", "drought", "buschfeuer", "waldbrand", "wildfire", "gletscher", "hitzewelle", "heatwave", "climate", "co2", "erderwärmung", "emission"]),
    "tie":   ("nat", ["tier", "wildlife", "species", "tiere", "wolf", "bär", "vogel", "zoo", "artenschutz"]),
    "umw":   ("nat", ["umwelt", "environment", "pollution", "ozean", "ocean", "plastik", "naturschutz", "nationalpark", "wald"]),
    "cyber": ("tec", ["cyber", "hacker", "sicherheitslücke", "lücke", "malware", "ransomware", "phishing", "datenleck", "security", "vulnerability", "breach", "lauschangriff", "betrugswerbung"]),
    "gadg":  ("tec", ["smartphone", "iphone", "pixel", "galaxy", "gadget", "smartwatch", "tablet", "kopfhörer", "headphones", "wearable", "laptop"]),
    "mob":   ("tec", ["e-auto", "elektroauto", "e-scooter", "elektromobilität", "ladesäule", "tesla", "byd", "autonom", "electric vehicle", " ev ", "akku"]),
    "start": ("tec", ["start-up", "startup", "gründer", "finanzierungsrunde", "series a", "series b", "unicorn", "risikokapital", "venture"]),
    "ki":    ("tec", ["künstliche intelligenz", " ai ", "artificial intelligence", " ki ", "ki-", "chatgpt", "openai", "llm"]),
    "inet":  ("tec", ["social media", "tiktok", "instagram", "facebook", "internet"]),
    "reg":   ("tec", ["dma", "dsa", "regulierung", "datenschutz", "gatekeeper"]),
    "gam":   ("tec", ["gaming", "playstation", "xbox", "nintendo", "fortnite", "videospiel"]),
    "raum":  ("tec", ["raumfahrt", "space", "artemis", "nasa", "esa", "rakete", "spacex", "mond", "mars"]),
    "soft":  ("tec", ["software", "chip", "halbleiter", "semiconductor", "smartphone", "iphone", "apple", "google", "microsoft", "windows", "linux", "update", "app ", "android", "ios"]),
}

# Zusätzliche Stichwörter für einzelne Länder (klein geschrieben).
# Alle anderen Länder erkennt das Programm an ihrem deutschen und englischen
# Namen aus laender.json.
LAENDER_EXTRA = {
    "ps": ["gaza", "westjordanland", "west bank", "palästinens"],
    "ua": ["kiew", "kyiv", "charkiw", "kharkiv", "odessa", "selenskyj", "zelensky"],
    "ru": ["moskau", "moscow", "kreml", "kremlin", "putin"],
    "il": ["netanjahu", "netanyahu", "tel aviv", "jerusalem"],
    "cn": ["peking", "beijing", "xi jinping"],
    "tr": ["ankara", "türkei", "turkey", "türkiye", "istanbul", "ankara", "erdogan", "erdoğan", "türkisch"],
    "us": ["weißes haus", "white house", "nba", "spurs", "celtics", "usa", "us-", "trump", "washington", "new york", "amerikan", "nba", "nfl", "nhl"],
    "uk": ["großbritannien", "britain", "british", "britisch", "london", "england", "starmer", "uk "],
    "fr": ["frankreich", "france", "french", "französisch", "paris", "macron"],
    "at": ["österreich", "austria", "wien", "österreichisch"],
    "ch": ["schweiz", "switzerland", "swiss", "zürich", "bern ", "schweizer"],
    "de": ["deutschland", "germany", "german", "bundestag", "bundesregierung", "berlin", "bayern", "nrw", "sachsen"],
}

# Englische Namen, die zu oft etwas anderes bedeuten, werden ignoriert.
MEHRDEUTIG = {"georgia", "jordan", "chad", "turkey", "guinea", "niger", "mali", "oman", "peru", "cuba"}


def laender_muster():
    """Baut aus laender.json eine Suchliste: (Ländercode, regulärer Ausdruck)."""
    import os
    pfad = os.path.join(os.path.dirname(os.path.abspath(__file__)), "laender.json")
    try:
        with open(pfad, encoding="utf-8") as f:
            liste = json.load(f)
    except OSError:
        liste = []
    muster = []
    for l in liste:
        namen = {l["de"].lower()}
        if l["en"].lower() not in MEHRDEUTIG:
            namen.add(l["en"].lower())
        namen.update(LAENDER_EXTRA.get(l["code"], []))
        namen = sorted((n.strip() for n in namen if len(n.strip()) > 2), key=len, reverse=True)
        rx = re.compile(r"(?<![\w-])(" + "|".join(re.escape(n) for n in namen) + r")", re.I)
        muster.append((l["code"], rx))
    return muster


LAENDER_MUSTER = laender_muster()


# ---------------------------------------------------------------------------
# HILFSFUNKTIONEN
# ---------------------------------------------------------------------------

def text_saeubern(s):
    """HTML-Tags und Sonderzeichen entfernen."""
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def kurzer_anriss(s, max_len=200):
    """Erster Satz, höchstens max_len Zeichen."""
    s = text_saeubern(s)
    m = re.match(r"(.+?[.!?])(\s|$)", s)
    satz = m.group(1) if m else s
    if len(satz) > max_len:
        satz = satz[: max_len - 1].rsplit(" ", 1)[0] + "…"
    return satz


def zeitpunkt(eintrag):
    for feld in ("published_parsed", "updated_parsed"):
        t = eintrag.get(feld)
        if t:
            return datetime.fromtimestamp(calendar.timegm(t), tz=timezone.utc)
    for feld in ("published", "updated"):
        if eintrag.get(feld):
            try:
                return parsedate_to_datetime(eintrag[feld]).astimezone(timezone.utc)
            except Exception:
                pass
    return datetime.now(timezone.utc)


def bild(eintrag):
    for feld in ("media_content", "media_thumbnail"):
        for m in eintrag.get(feld) or []:
            if m.get("url"):
                return m["url"]
    for e in eintrag.get("enclosures") or []:
        if (e.get("type") or "").startswith("image") and e.get("href"):
            return e["href"]
    m = re.search(r'<img[^>]+src="([^"]+)"', eintrag.get("summary", "") or "")
    return m.group(1) if m else ""


def einsortieren(text, standard_thema, standard_land):
    t = " " + text.lower() + " "
    thema, unter, beste = standard_thema, "", 0
    # Das Unterthema mit den meisten Treffern gewinnt.
    # Bei Gleichstand gewinnt das, das in der Liste oben weiter vorne steht.
    for uid, (tid, woerter) in UNTERTHEMEN.items():
        if standard_thema and tid != standard_thema:
            continue
        treffer = sum(1 for w in woerter if w in t)
        if tid == "krg" and treffer:
            treffer += 10          # Kriegsmeldungen haben Vorrang
        if treffer > beste:
            thema, unter, beste = tid, uid, treffer
    if not thema:
        thema = "pol"          # Allgemeine Nachrichten landen in Politik
    # Land: das Land, das im Text zuerst genannt wird. Sonst das Land der Quelle.
    land, frueheste = standard_land, len(t) + 1
    for lid, rx in LAENDER_MUSTER:
        m = rx.search(t)
        if m and m.start() < frueheste:
            land, frueheste = lid, m.start()
    return thema, unter, land


DEUTSCHE_WOERTER = {"der", "die", "das", "und", "nicht", "mit", "für", "ist", "auf", "den", "dem", "nach", "bei", "wird", "sich", "ein", "eine", "vom", "zum", "zur", "über"}


# Quellen, die auf Deutsch schreiben (für alle anderen zeigt die Seite "Übersetzen")
DEUTSCHE_QUELLEN = {q[0] for q in QUELLEN if q[3] in ("de", "at", "ch")} | {"DW", "euronews", "Global Voices DE"}


def sprache(text):
    """Grobe Erkennung, ob eine Schlagzeile deutsch ist (für den Übersetzen-Link)."""
    woerter = set(re.findall(r"[a-zäöüß]+", text.lower()))
    if re.search(r"[äöüß]", text.lower()) or len(woerter & DEUTSCHE_WOERTER) >= 1:
        return "de"
    return "xx"


# ---------------------------------------------------------------------------
# VIDEOS (YouTube-Kanäle der Redaktionen) und FREIE FOTOS (Wikimedia Commons)
# ---------------------------------------------------------------------------

def videos_holen(jetzt):
    """Neueste Videos der Kanäle aus VIDEO_KANAELE. Auf der Seite werden sie erst
    nach einem Klick über YouTube eingebettet (Datenschutz: Zwei-Klick-Lösung)."""
    videos, bericht = [], []
    for name, kanal_id, land in VIDEO_KANAELE:
        url = "https://www.youtube.com/feeds/videos.xml?channel_id=" + kanal_id
        try:
            feed = feedparser.parse(url, agent="Weltblick-Newsbot/1.0")
            neu = 0
            for e in feed.entries[:3]:
                vid = e.get("yt_videoid")
                d = zeitpunkt(e)
                if not vid or jetzt - d > timedelta(hours=MAX_ALTER_STUNDEN):
                    continue
                videos.append({"id": vid, "t": text_saeubern(e.get("title")), "src": name,
                               "land": land, "d": d.isoformat(timespec="seconds"),
                               "url": "https://www.youtube.com/watch?v=" + vid})
                neu += 1
            bericht.append(f"  OK      Video: {name:<13} {neu:>3}")
        except Exception as fehler:
            bericht.append(f"  FEHLER  Video: {name:<13} {str(fehler)[:80]}")
    videos.sort(key=lambda v: v["d"], reverse=True)
    return videos[:24], bericht


def wikimedia_bilder(anzahl=10):
    """Holt die letzten 'Bilder des Tages' von Wikimedia Commons – frei lizenziert.
    Zu jedem Bild werden Urheber und Lizenz gespeichert und auf der Seite angezeigt."""
    import urllib.request
    import urllib.parse
    feed = feedparser.parse("https://commons.wikimedia.org/w/api.php?action=featuredfeed&feed=potd&feedformat=atom&language=de",
                            agent="Weltblick-Newsbot/1.0")
    dateien = []
    for e in feed.entries[-anzahl:]:
        m = re.search(r'(?:File|Datei):([^"?#]+\.(?:jpe?g|png|webp|tiff?))', e.get("summary", "") + e.get("description", ""), re.I)
        if m:
            dateien.append("File:" + urllib.parse.unquote(m.group(1)).replace("_", " "))
    if not dateien:
        return []
    api = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo"
           "&iiprop=url|extmetadata&iiurlwidth=1920&titles=" + urllib.parse.quote("|".join(dateien)))
    req = urllib.request.Request(api, headers={"User-Agent": "Weltblick-Newsbot/1.0"})
    with urllib.request.urlopen(req, timeout=ZEITLIMIT_SEKUNDEN) as r:
        daten = json.load(r)
    bilder = []
    for seite in daten.get("query", {}).get("pages", {}).values():
        info = (seite.get("imageinfo") or [{}])[0]
        meta = info.get("extmetadata", {})
        wert = lambda k: text_saeubern((meta.get(k) or {}).get("value", ""))
        if not info.get("thumburl"):
            continue
        bilder.append({"url": info["thumburl"], "titel": wert("ObjectName") or seite.get("title", "")[5:],
                       "autor": wert("Artist")[:80] or "unbekannt", "lizenz": wert("LicenseShortName") or "siehe Seite",
                       "seite": info.get("descriptionurl", "")})
    return bilder



# Orte für die Lagekarte (Kategorie Krieg): (Schlüssel, Region, Suchwörter mit | getrennt)
ORTE = [
    ("kyiv", "ukr", "kiew|kyiv|kiev"),
    ("kharkiv", "ukr", "charkiw|kharkiv|charkow"),
    ("odesa", "ukr", "odessa|odesa"),
    ("dnipro", "ukr", "dnipro"),
    ("zapo", "ukr", "saporischschja|zaporizhzhia|saporoschje"),
    ("kherson", "ukr", "cherson|kherson"),
    ("donetsk", "ukr", "donezk|donetsk|donbass|donbas"),
    ("luhansk", "ukr", "luhansk|lugansk"),
    ("pokrovsk", "ukr", "pokrowsk|pokrovsk"),
    ("kupiansk", "ukr", "kupjansk|kupiansk"),
    ("sumy", "ukr", "sumy"),
    ("lviv", "ukr", "lwiw|lviv|lemberg"),
    ("mykolaiv", "ukr", "mykolajiw|mykolaiv"),
    ("crimea", "ukr", "krim|crimea|sewastopol|sevastopol"),
    ("kursk", "ukr", "kursk"),
    ("belgorod", "ukr", "belgorod"),
    ("moscow", "ukr", "moskau|moscow|kreml|kremlin"),
    ("gaza", "nah", "gaza"),
    ("khanyunis", "nah", "chan yunis|khan younis"),
    ("rafah", "nah", "rafah"),
    ("jerusalem", "nah", "jerusalem"),
    ("telaviv", "nah", "tel aviv"),
    ("westbank", "nah", "westjordanland|west bank|ramallah|dschenin|jenin"),
    ("beirut", "nah", "beirut"),
    ("southleb", "nah", "südlibanon|south lebanon|hisbollah|hezbollah"),
    ("damascus", "nah", "damaskus|damascus"),
    ("tehran", "nah", "teheran|tehran"),
    ("sanaa", "nah", "sanaa|huthi|houthi"),
    ("redsea", "nah", "rotes meer|red sea"),
    ("khartoum", "sud", "khartum|khartoum|omdurman"),
    ("elfasher", "sud", "el fasher|al-fashir|el-fasher"),
    ("darfur", "sud", "darfur|nyala"),
    ("portsudan", "sud", "port sudan"),
    ("kordofan", "sud", "kordofan|el obeid"),
    ("yangon", "mya", "yangon|rangun"),
    ("naypyidaw", "mya", "naypyidaw"),
    ("mandalay", "mya", "mandalay"),
    ("rakhine", "mya", "rakhine|arakan|sittwe"),
    ("shan", "mya", "shan|lashio"),
    ("goma", "konf", "goma|nord-kivu|north kivu|m23"),
    ("sahel", "konf", "sahel|burkina faso"),
    ("haiti", "konf", "port-au-prince|haiti"),
    ("somalia", "konf", "mogadischu|mogadishu|al-shabaab"),
]
ORTE_MUSTER = [(k, re.compile(r"(?<![\wäöü])(" + w + ")", re.I)) for k, _, w in ORTE]


def ort_finden(text):
    for k, rx in ORTE_MUSTER:
        if rx.search(text):
            return k
    return ""

# ---------------------------------------------------------------------------
# HAUPTPROGRAMM
# ---------------------------------------------------------------------------

def feed_holen(name, url, thema, land, stufe, jetzt):
    feed = feedparser.parse(url, agent="Weltblick-Newsbot/1.0 (+https://weltblick.example)")
    if feed.bozo and not feed.entries:
        raise RuntimeError(str(feed.bozo_exception)[:120])
    meldungen = []
    for e in feed.entries[:MAX_PRO_QUELLE]:
        titel = text_saeubern(e.get("title"))
        link = e.get("link") or ""
        if not titel or not link or titel.lower().startswith(SPERRWOERTER):
            continue
        d = zeitpunkt(e)
        if jetzt - d > timedelta(hours=MAX_ALTER_STUNDEN):
            continue
        anriss = kurzer_anriss(e.get("summary") or e.get("description") or "")
        anriss_voll = anriss
        th, unter, ld = einsortieren(titel + " " + anriss, thema, land)
        nur_titel = VORSICHTIG and stufe != "frei"
        if nur_titel:
            anriss = ""
        m = {"land": ld, "cat": th, "s": unter, "t": titel, "p": anriss,
             "src": name, "url": link, "d": d.isoformat(timespec="seconds")}
        if unter == "kry":
            m["sub"] = "kry"
        if th == "krg":
            o = ort_finden(titel + " " + anriss_voll)
            if o:
                m["ort"] = o
        if name not in DEUTSCHE_QUELLEN and sprache(titel) != "de":
            m["lang"] = "xx"
        b = "" if nur_titel else bild(e)
        if b:
            m["img"] = b
        if stufe == "frei":
            m["frei"] = 1
        art = "Freie Lizenz" if stufe == "frei" else QUELLEN_ART.get(name, "")
        if art:
            m["art"] = art
        meldungen.append(m)
    return meldungen


def main(quellen=QUELLEN, ausgabe=AUSGABE):
    socket.setdefaulttimeout(ZEITLIMIT_SEKUNDEN)
    jetzt = datetime.now(timezone.utc)
    if NUR_FREIE_QUELLEN:
        quellen = [q for q in quellen if q[4] == "frei"]
    ergebnisse = {}

    def holen(q):
        name, url, thema, land, stufe = q
        try:
            return name, feed_holen(name, url, thema, land, stufe, jetzt), None
        except Exception as fehler:
            return name, [], str(fehler)[:100]

    with ThreadPoolExecutor(max_workers=GLEICHZEITIG) as pool:
        for name, neu, fehler in pool.map(holen, quellen):
            ergebnisse[name] = (neu, fehler)

    alle, gesehen, bericht = [], set(), []
    for q in quellen:                      # Reihenfolge der Liste beibehalten
        name = q[0]
        neu, fehler = ergebnisse[name]
        if fehler:
            bericht.append(f"  FEHLER  {name:<20} {fehler}")
            continue
        bericht.append(f"  OK      {name:<20} {len(neu):>3} Meldungen")
        for m in neu:
            schluessel = re.sub(r"\W+", "", m["t"].lower())[:80]
            if schluessel in gesehen:
                continue
            gesehen.add(schluessel)
            alle.append(m)

    alle.sort(key=lambda m: m["d"], reverse=True)
    alle = alle[:MAX_MELDUNGEN]

    videos, video_bericht = videos_holen(jetzt)
    bericht += video_bericht
    try:
        bilder = wikimedia_bilder()
        bericht.append(f"  OK      Wikimedia-Fotos      {len(bilder):>3}")
    except Exception as fehler:
        bilder = []
        bericht.append(f"  FEHLER  Wikimedia-Fotos      {str(fehler)[:80]}")
    daten = {"updated": jetzt.isoformat(timespec="seconds"),
             "hinweis": "Alle Meldungen stammen von den genannten Quellen. Weltblick prüft sie nicht und übernimmt keine Gewähr.",
             "quellen": sorted({m["src"] for m in alle}),
             "items": alle,
             "videos": videos,
             "bilder": bilder}
    with open(ausgabe, "w", encoding="utf-8") as f:
        json.dump(daten, f, ensure_ascii=False, indent=0)
    print(f"Weltblick: {len(alle)} Meldungen gespeichert in {ausgabe}")
    print("\n".join(bericht))


if __name__ == "__main__":
    main()
