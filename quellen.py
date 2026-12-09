"""
Weltblick – Liste der Nachrichtenquellen
========================================
Hier stehen alle Feeds, die feeds.py abholt. Du kannst Zeilen hinzufügen,
löschen oder mit # davor abschalten.

Jede Zeile: (Name, Feed-Adresse, Standard-Thema, Land, Lizenz-Stufe)
  Thema:  krg (Krieg), pol, spo, fin, nat, tec  oder None (= Programm erkennt das Thema selbst)
  Land:   Ländercode wie "de", "us", "fr", "uk" (Großbritannien) oder "all" (weltweit)
  Stufe:  "frei"   = gemeinfrei oder freie Lizenz (Creative Commons BY)
          "presse" = normaler Verlag; im vorsichtigen Modus nur Schlagzeile + Link

Auswahl: unabhängige Redaktionen. Staatlich gelenkte Medien (z. B. RT, TASS,
Xinhua, CGTN, Global Times, Anadolu) sind bewusst NICHT dabei. Ausnahme: TRT
(türkischer Staatssender) ist auf Wunsch dabei und wird als Staatsmedium markiert. Öffentlich-
rechtliche Sender mit gesetzlich garantierter Unabhängigkeit (z. B. ARD, ZDF,
BBC, ORF, SRF, CBC, ABC Australia, NHK) sind dabei.

Die Adressen wurden nach bestem Wissen zusammengestellt, aber nicht alle konnten
vorab getestet werden. Liefert eine Adresse nichts, meldet feeds.py das für diese
Quelle und macht mit den anderen weiter. Im Bericht siehst du, welche klappen.
"""

QUELLEN = [
    # ===================== FREIE QUELLEN (CC BY / gemeinfrei) =====================
    ("NASA",                "https://www.nasa.gov/news-release/feed/",                                    "tec", "us",  "frei"),
    ("USGS Erdbeben",       "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_day.atom",     "nat", "all", "frei"),
    ("Wikinews",            "https://en.wikinews.org/w/index.php?title=Special:NewsFeed&feed=atom&categories=Published&count=30", None, "all", "frei"),
    ("Global Voices",       "https://globalvoices.org/feed/",                                             None,  "all", "frei"),
    ("Global Voices DE",    "https://de.globalvoices.org/feed/",                                          None,  "all", "frei"),
    ("The Conversation",    "https://theconversation.com/global/articles.atom",                           None,  "all", "frei"),
    ("The Conversation UK", "https://theconversation.com/uk/articles.atom",                               None,  "uk",  "frei"),
    ("The Conversation US", "https://theconversation.com/us/articles.atom",                               None,  "us",  "frei"),
    ("The Conversation FR", "https://theconversation.com/fr/articles.atom",                               None,  "fr",  "frei"),
    ("The Conversation AU", "https://theconversation.com/au/articles.atom",                               None,  "au",  "frei"),
    ("UN News",             "https://news.un.org/feed/subscribe/en/news/all/rss.xml",                     "pol", "all", "frei"),

    # ===================== DEUTSCHLAND =====================
    ("tagesschau",          "https://www.tagesschau.de/index~rss2.xml",                                   None,  "de", "presse"),
    ("ZDFheute",            "https://www.zdfheute.de/rss/zdf/nachrichten",                                None,  "de", "presse"),
    ("Deutschlandfunk",     "https://www.deutschlandfunk.de/nachrichten-100.rss",                         None,  "de", "presse"),
    ("SPIEGEL",             "https://www.spiegel.de/schlagzeilen/index.rss",                              None,  "de", "presse"),
    ("ZEIT",                "https://newsfeed.zeit.de/index",                                             None,  "de", "presse"),
    ("FAZ",                 "https://www.faz.net/rss/aktuell/",                                           None,  "de", "presse"),
    ("Süddeutsche",         "https://rss.sueddeutsche.de/rss/Topthemen",                                  None,  "de", "presse"),
    ("WELT",                "https://www.welt.de/feeds/latest.rss",                                       None,  "de", "presse"),
    ("taz",                 "https://taz.de/!p4608;rss/",                                                 None,  "de", "presse"),
    ("n-tv",                "https://www.n-tv.de/rss",                                                    None,  "de", "presse"),
    ("stern",               "https://www.stern.de/feed/standard/alle-nachrichten/",                       None,  "de", "presse"),
    ("FOCUS",               "https://rss.focus.de/fol/XML/rss_folnews.xml",                               None,  "de", "presse"),
    ("t-online",            "https://www.t-online.de/feed.rss",                                           None,  "de", "presse"),
    ("CORRECTIV",           "https://correctiv.org/feed/",                                                None,  "de", "presse"),
    ("Handelsblatt",        "https://www.handelsblatt.com/contentexport/feed/schlagzeilen",               "fin", "de", "presse"),
    ("manager magazin",     "https://www.manager-magazin.de/news/index.rss",                              "fin", "de", "presse"),
    ("WirtschaftsWoche",    "https://www.wiwo.de/contentexport/feed/rss/schlagzeilen",                    "fin", "de", "presse"),
    ("kicker",              "https://newsfeed.kicker.de/news/aktuell",                                    "spo", "de", "presse"),
    ("sportschau",          "https://www.sportschau.de/index~rss2.xml",                                   "spo", "de", "presse"),
    ("heise",               "https://www.heise.de/rss/heise-atom.xml",                                    "tec", "de", "presse"),
    ("Golem",               "https://rss.golem.de/rss.php?feed=RSS2.0",                                   "tec", "de", "presse"),
    ("t3n",                 "https://t3n.de/rss.xml",                                                     "tec", "de", "presse"),
    ("ComputerBase",        "https://www.computerbase.de/rss/news.xml",                                   "tec", "de", "presse"),
    ("netzpolitik.org",     "https://netzpolitik.org/feed/",                                              "tec", "de", "presse"),
    ("GameStar",            "https://www.gamestar.de/news/rss/news.rss",                                  "tec", "de", "presse"),
    ("heise Security",      "https://www.heise.de/security/rss/news-atom.xml",                            "tec", "de", "presse"),
    ("electrive",           "https://www.electrive.net/feed/",                                            "tec", "de", "presse"),
    ("deutsche-startups.de","https://www.deutsche-startups.de/feed/",                                     "tec", "de", "presse"),
    ("Caschys Blog",        "https://stadt-bremerhaven.de/feed/",                                         "tec", "de", "presse"),
    ("Spektrum",            "https://www.spektrum.de/alias/rss/spektrum-de-rss-feed/996406",              "nat", "de", "presse"),
    ("scinexx",             "https://www.scinexx.de/feed/",                                               "nat", "de", "presse"),
    ("Utopia",              "https://utopia.de/feed/",                                                    "nat", "de", "presse"),
    ("BTC-ECHO",            "https://www.btc-echo.de/feed/",                                              "fin", "de", "presse"),

    # ===================== ÖSTERREICH =====================
    ("ORF",                 "https://rss.orf.at/news.xml",                                                None,  "at", "presse"),
    ("Der Standard",        "https://www.derstandard.at/rss",                                             None,  "at", "presse"),
    ("Die Presse",          "https://www.diepresse.com/rss/home",                                         None,  "at", "presse"),
    ("KURIER",              "https://kurier.at/xml/rss",                                                  None,  "at", "presse"),
    ("Kleine Zeitung",      "https://www.kleinezeitung.at/rss",                                           None,  "at", "presse"),
    ("Salzburger Nachr.",   "https://www.sn.at/xml/rss",                                                  None,  "at", "presse"),

    # ===================== SCHWEIZ =====================
    ("SRF",                 "https://www.srf.ch/news/bnf/rss/1646",                                       None,  "ch", "presse"),
    ("NZZ",                 "https://www.nzz.ch/recent.rss",                                              None,  "ch", "presse"),
    ("watson",              "https://www.watson.ch/api/1.0/rss/index.xml",                                None,  "ch", "presse"),
    ("20 Minuten",          "https://partner-feeds.20min.ch/rss/20minuten",                               None,  "ch", "presse"),
    ("Blick",               "https://www.blick.ch/rss.xml",                                               None,  "ch", "presse"),
    ("Tages-Anzeiger",      "https://www.tagesanzeiger.ch/rss.html",                                      None,  "ch", "presse"),

    # ===================== USA =====================
    ("NPR",                 "https://feeds.npr.org/1001/rss.xml",                                         None,  "us", "presse"),
    ("New York Times",      "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml",                  None,  "us", "presse"),
    ("Washington Post",     "https://feeds.washingtonpost.com/rss/world",                                 None,  "us", "presse"),
    ("CNN",                 "http://rss.cnn.com/rss/edition.rss",                                         None,  "us", "presse"),
    ("ABC News",            "https://abcnews.go.com/abcnews/topstories",                                  None,  "us", "presse"),
    ("CBS News",            "https://www.cbsnews.com/latest/rss/main",                                    None,  "us", "presse"),
    ("Politico",            "https://rss.politico.com/politics-news.xml",                                 "pol", "us", "presse"),
    ("ProPublica",          "https://www.propublica.org/feeds/propublica/main",                           None,  "us", "presse"),
    ("ESPN",                "https://www.espn.com/espn/rss/news",                                         "spo", "us", "presse"),
    ("The Verge",           "https://www.theverge.com/rss/index.xml",                                     "tec", "us", "presse"),
    ("Ars Technica",        "https://feeds.arstechnica.com/arstechnica/index",                            "tec", "us", "presse"),
    ("TechCrunch",          "https://techcrunch.com/feed/",                                               "tec", "us", "presse"),
    ("BleepingComputer",    "https://www.bleepingcomputer.com/feed/",                                     "tec", "us", "presse"),
    ("Engadget",            "https://www.engadget.com/rss.xml",                                           "tec", "us", "presse"),
    ("CoinDesk",            "https://www.coindesk.com/arc/outboundfeeds/rss/",                            "fin", "us", "presse"),
    ("Cointelegraph",       "https://cointelegraph.com/rss",                                              "fin", "all", "presse"),
    ("Decrypt",             "https://decrypt.co/feed",                                                    "fin", "all", "presse"),

    # ===================== GROSSBRITANNIEN =====================
    ("BBC",                 "https://feeds.bbci.co.uk/news/world/rss.xml",                                None,  "all", "presse"),
    ("BBC UK",              "https://feeds.bbci.co.uk/news/uk/rss.xml",                                   None,  "uk", "presse"),
    ("BBC Wissenschaft",    "https://feeds.bbci.co.uk/news/science_and_environment/rss.xml",              "nat", "uk", "presse"),
    ("The Guardian",        "https://www.theguardian.com/world/rss",                                      None,  "all", "presse"),
    ("Guardian UK",         "https://www.theguardian.com/uk/rss",                                         None,  "uk", "presse"),
    ("Sky News",            "https://feeds.skynews.com/feeds/rss/home.xml",                               None,  "uk", "presse"),
    ("The Independent",     "https://www.independent.co.uk/news/uk/rss",                                  None,  "uk", "presse"),
    ("The Telegraph",       "https://www.telegraph.co.uk/rss.xml",                                        None,  "uk", "presse"),
    ("Financial Times",     "https://www.ft.com/rss/home",                                                "fin", "uk", "presse"),

    # ===================== FRANKREICH =====================
    ("France 24",           "https://www.france24.com/en/rss",                                            None,  "fr", "presse"),
    ("Le Monde",            "https://www.lemonde.fr/en/rss/une.xml",                                      None,  "fr", "presse"),
    ("Le Figaro",           "https://www.lefigaro.fr/rss/figaro_actualites.xml",                          None,  "fr", "presse"),
    ("Libération",          "https://www.liberation.fr/arc/outboundfeeds/rss-all/?outputType=xml",        None,  "fr", "presse"),
    ("RFI",                 "https://www.rfi.fr/fr/rss",                                                  None,  "fr", "presse"),
    ("20 Minutes",          "https://www.20minutes.fr/feeds/rss-une.xml",                                 None,  "fr", "presse"),

    # ===================== TÜRKEI (unabhängige Medien) =====================
    ("bianet",              "https://bianet.org/english/rss",                                             None,  "tr", "presse"),
    ("Turkish Minute",      "https://www.turkishminute.com/feed/",                                        None,  "tr", "presse"),
    ("Medyascope",          "https://medyascope.tv/feed/",                                                None,  "tr", "presse"),
    ("T24",                 "https://t24.com.tr/rss",                                                     None,  "tr", "presse"),
    ("BirGün",              "https://www.birgun.net/rss/home",                                            None,  "tr", "presse"),
    ("Cumhuriyet",          "https://www.cumhuriyet.com.tr/rss/son_dakika.xml",                           None,  "tr", "presse"),
    # Staatlicher Sender – auf Wunsch aufgenommen, wird auf der Seite deutlich als Staatsmedium gekennzeichnet
    ("TRT Deutsch",         "https://www.trtdeutsch.com/rss",                                             None,  "tr", "presse"),
    ("TRT World",           "https://www.trtworld.com/rss",                                               None,  "tr", "presse"),

    # ===================== RUSSLAND (unabhängige und Exil-Medien) =====================
    ("Meduza",              "https://meduza.io/rss/en/all",                                               None,  "ru", "presse"),
    ("The Moscow Times",    "https://www.themoscowtimes.com/rss/news",                                    None,  "ru", "presse"),
    ("Novaya Gazeta Europe","https://novayagazeta.eu/feed/rss",                                           None,  "ru", "presse"),
    ("The Insider",         "https://theins.press/en/feed",                                               None,  "ru", "presse"),
    ("Mediazona",           "https://en.zona.media/rss",                                                  None,  "ru", "presse"),

    # ===================== UKRAINE =====================
    ("Kyiv Independent",    "https://kyivindependent.com/rss/",                                           None,  "ua", "presse"),
    ("Ukrainska Pravda",    "https://www.pravda.com.ua/eng/rss/",                                         None,  "ua", "presse"),
    ("Kyiv Post",           "https://www.kyivpost.com/feed",                                              None,  "ua", "presse"),
    ("NV",                  "https://english.nv.ua/rss/all.xml",                                          None,  "ua", "presse"),
    ("Hromadske",           "https://hromadske.ua/en/rss",                                                None,  "ua", "presse"),

    # ===================== CHINA / HONGKONG / TAIWAN =====================
    ("South China Morning Post", "https://www.scmp.com/rss/91/feed",                                     None,  "cn", "presse"),
    ("Hong Kong Free Press","https://hongkongfp.com/feed/",                                               None,  "cn", "presse"),
    ("China Digital Times", "https://chinadigitaltimes.net/feed/",                                        None,  "cn", "presse"),
    ("The Diplomat",        "https://thediplomat.com/feed/",                                              None,  "cn", "presse"),
    ("Caixin Global",       "https://www.caixinglobal.com/rss/latest.xml",                                None,  "cn", "presse"),
    ("Taipei Times",        "https://www.taipeitimes.com/xml/index.rss",                                  None,  "tw", "presse"),
    ("Focus Taiwan",        "https://focustaiwan.tw/rss/aall.xml",                                        None,  "tw", "presse"),

    # ===================== JAPAN =====================
    ("NHK World",           "https://www3.nhk.or.jp/nhkworld/en/news/rss.xml",                            None,  "jp", "presse"),
    ("The Japan Times",     "https://www.japantimes.co.jp/feed/",                                         None,  "jp", "presse"),
    ("Japan Today",         "https://japantoday.com/feed",                                                None,  "jp", "presse"),
    ("Mainichi",            "https://mainichi.jp/rss/etc/english_latest.rss",                             None,  "jp", "presse"),
    ("Kyodo News",          "https://english.kyodonews.net/rss/all.xml",                                  None,  "jp", "presse"),

    # ===================== SÜDKOREA =====================
    ("The Korea Herald",    "https://www.koreaherald.com/rss/newsAll",                                    None,  "kr", "presse"),
    ("The Korea Times",     "https://www.koreatimes.co.kr/www/rss/nation.xml",                            None,  "kr", "presse"),
    ("Hankyoreh",           "https://english.hani.co.kr/rss/",                                            None,  "kr", "presse"),
    ("JoongAng Daily",      "https://koreajoongangdaily.joins.com/xmls/joongang_daily_rss.xml",           None,  "kr", "presse"),
    ("Yonhap",              "https://en.yna.co.kr/RSS/news.xml",                                          None,  "kr", "presse"),

    # ===================== INDIEN =====================
    ("The Hindu",           "https://www.thehindu.com/news/national/feeder/default.rss",                  None,  "in", "presse"),
    ("Indian Express",      "https://indianexpress.com/feed/",                                            None,  "in", "presse"),
    ("NDTV",                "https://feeds.feedburner.com/ndtvnews-top-stories",                          None,  "in", "presse"),
    ("Scroll.in",           "https://scroll.in/feed",                                                     None,  "in", "presse"),
    ("The Wire",            "https://thewire.in/rss",                                                     None,  "in", "presse"),
    ("Times of India",      "https://timesofindia.indiatimes.com/rssfeedstopstories.cms",                 None,  "in", "presse"),

    # ===================== ITALIEN =====================
    ("ANSA",                "https://www.ansa.it/english/news/english_nr_rss.xml",                        None,  "it", "presse"),
    ("Corriere della Sera", "https://xml2.corriereobjects.it/rss/homepage.xml",                           None,  "it", "presse"),
    ("la Repubblica",       "https://www.repubblica.it/rss/homepage/rss2.0.xml",                          None,  "it", "presse"),
    ("Il Post",             "https://www.ilpost.it/feed/",                                                None,  "it", "presse"),
    ("Il Sole 24 Ore",      "https://www.ilsole24ore.com/rss/italia.xml",                                 None,  "it", "presse"),

    # ===================== SPANIEN =====================
    ("El País",             "https://feeds.elpais.com/mrss-s/pages/ep/site/elpais.com/portada",           None,  "es", "presse"),
    ("El Mundo",            "https://e00-elmundo.uecdn.es/elmundo/rss/portada.xml",                       None,  "es", "presse"),
    ("elDiario.es",         "https://www.eldiario.es/rss/",                                               None,  "es", "presse"),
    ("20minutos",           "https://www.20minutos.es/rss/",                                              None,  "es", "presse"),
    ("La Vanguardia",       "https://www.lavanguardia.com/rss/home.xml",                                  None,  "es", "presse"),

    # ===================== NIEDERLANDE =====================
    ("NOS",                 "https://feeds.nos.nl/nosnieuwsalgemeen",                                     None,  "nl", "presse"),
    ("NU.nl",               "https://www.nu.nl/rss/Algemeen",                                             None,  "nl", "presse"),
    ("DutchNews",           "https://www.dutchnews.nl/feed/",                                             None,  "nl", "presse"),
    ("NRC",                 "https://www.nrc.nl/rss/",                                                    None,  "nl", "presse"),
    ("de Volkskrant",       "https://www.volkskrant.nl/voorpagina/rss.xml",                               None,  "nl", "presse"),

    # ===================== POLEN =====================
    ("Notes from Poland",   "https://notesfrompoland.com/feed/",                                          None,  "pl", "presse"),
    ("TVN24",               "https://tvn24.pl/najnowsze.xml",                                             None,  "pl", "presse"),
    ("Rzeczpospolita",      "https://www.rp.pl/rss_main",                                                 None,  "pl", "presse"),
    ("Onet",                "https://wiadomosci.onet.pl/.feed",                                           None,  "pl", "presse"),
    ("Gazeta Wyborcza",     "https://wyborcza.pl/pub/rss/wyborcza.xml",                                   None,  "pl", "presse"),

    # ===================== KANADA =====================
    ("CBC",                 "https://www.cbc.ca/webfeed/rss/rss-topstories",                              None,  "ca", "presse"),
    ("The Globe and Mail",  "https://www.theglobeandmail.com/arc/outboundfeeds/rss/category/canada/",     None,  "ca", "presse"),
    ("CTV News",            "https://www.ctvnews.ca/rss/ctvnews-ca-top-stories-public-rss-1.822009",      None,  "ca", "presse"),
    ("National Post",       "https://nationalpost.com/feed/",                                             None,  "ca", "presse"),
    ("Toronto Star",        "https://www.thestar.com/search/?f=rss&t=article&c=news*&l=50&s=start_time&sd=desc", None, "ca", "presse"),

    # ===================== AUSTRALIEN =====================
    ("ABC Australia",       "https://www.abc.net.au/news/feed/2942460/rss.xml",                           None,  "au", "presse"),
    ("Sydney Morning Herald","https://www.smh.com.au/rss/feed.xml",                                       None,  "au", "presse"),
    ("Guardian Australia",  "https://www.theguardian.com/australia-news/rss",                             None,  "au", "presse"),
    ("news.com.au",         "https://www.news.com.au/content-feeds/latest-news-national/",                None,  "au", "presse"),
    ("The Age",             "https://www.theage.com.au/rss/feed.xml",                                     None,  "au", "presse"),

    # ===================== BRASILIEN =====================
    ("Folha de S.Paulo",    "https://feeds.folha.uol.com.br/emcimadahora/rss091.xml",                     None,  "br", "presse"),
    ("G1",                  "https://g1.globo.com/rss/g1/",                                               None,  "br", "presse"),
    ("UOL",                 "https://rss.uol.com.br/feed/noticias.xml",                                   None,  "br", "presse"),
    ("Poder360",            "https://www.poder360.com.br/feed/",                                          None,  "br", "presse"),
    ("Agência Pública",     "https://apublica.org/feed/",                                                 None,  "br", "presse"),

    # ===================== MEXIKO =====================
    ("El Universal",        "https://www.eluniversal.com.mx/rss.xml",                                     None,  "mx", "presse"),
    ("Animal Político",     "https://www.animalpolitico.com/feed/",                                       None,  "mx", "presse"),
    ("Proceso",             "https://www.proceso.com.mx/rss/",                                            None,  "mx", "presse"),
    ("La Jornada",          "https://www.jornada.com.mx/rss/edicion.xml",                                 None,  "mx", "presse"),
    ("Mexico News Daily",   "https://mexiconewsdaily.com/feed/",                                          None,  "mx", "presse"),

    # ===================== ISRAEL =====================
    ("The Times of Israel", "https://www.timesofisrael.com/feed/",                                        None,  "il", "presse"),
    ("Haaretz",             "https://www.haaretz.com/srv/haaretz-latest-headlines",                       None,  "il", "presse"),
    ("Jerusalem Post",      "https://www.jpost.com/rss/rssfeedsfrontpage.aspx",                           None,  "il", "presse"),
    ("Ynetnews",            "https://www.ynetnews.com/Integration/StoryRss3089.xml",                      None,  "il", "presse"),
    ("+972 Magazine",       "https://www.972mag.com/feed/",                                               None,  "il", "presse"),

    # ===================== SÜDAFRIKA =====================
    ("News24",              "https://feeds.24.com/articles/news24/TopStories/rss",                        None,  "za", "presse"),
    ("Daily Maverick",      "https://www.dailymaverick.co.za/dmrss/",                                     None,  "za", "presse"),
    ("Mail & Guardian",     "https://mg.co.za/feed/",                                                     None,  "za", "presse"),
    ("TimesLIVE",           "https://www.timeslive.co.za/rss/",                                           None,  "za", "presse"),
    ("IOL",                 "https://www.iol.co.za/cmlink/1.640",                                         None,  "za", "presse"),

    # ===================== NAHOST / ARABISCHE WELT (unabhängig) =====================
    ("Mada Masr",           "https://www.madamasr.com/en/feed/",                                          None,  "eg", "presse"),
    ("Middle East Eye",     "https://www.middleeasteye.net/rss",                                          None,  "all", "presse"),
    ("Al-Monitor",          "https://www.al-monitor.com/rss",                                             None,  "all", "presse"),
    ("L'Orient Today",      "https://today.lorientlejour.com/rss",                                        None,  "lb", "presse"),
    ("IranWire",            "https://iranwire.com/en/feed/",                                              None,  "ir", "presse"),

    # ===================== WELTWEIT =====================
    ("DW",                  "https://rss.dw.com/xml/rss-de-all",                                          None,  "all", "presse"),
    ("euronews",            "https://de.euronews.com/rss",                                                None,  "all", "presse"),
    ("ScienceDaily Klima",  "https://www.sciencedaily.com/rss/earth_climate.xml",                         "nat", "all", "presse"),
]


# Art der Quelle – wird auf der Seite neben dem Quellennamen angezeigt,
# damit Leser einordnen können, woher eine Meldung kommt.
OEFFENTLICH = ["tagesschau", "ZDFheute", "Deutschlandfunk", "sportschau", "DW", "ORF", "SRF", "BBC", "BBC UK",
               "BBC Wissenschaft", "NPR", "France 24", "RFI", "NOS", "CBC", "ABC Australia", "NHK World", "TVN24"]
EXIL = ["Meduza", "The Moscow Times", "Novaya Gazeta Europe", "The Insider", "Mediazona", "Turkish Minute",
        "China Digital Times", "IranWire"]
GEMEINNUETZIG = ["CORRECTIV", "ProPublica", "netzpolitik.org", "Agência Pública", "+972 Magazine", "Mada Masr",
                 "bianet", "Medyascope", "Hong Kong Free Press", "Daily Maverick", "Animal Político"]

STAATLICH = ["TRT Deutsch", "TRT World"]

QUELLEN_ART = {}
for n in STAATLICH:
    QUELLEN_ART[n] = "Staatsmedium, regierungskontrolliert"
for n in OEFFENTLICH:
    QUELLEN_ART[n] = "Öffentlich-rechtlich, beitragsfinanziert"
for n in EXIL:
    QUELLEN_ART[n] = "Exil-Medium, unabhängig"
for n in GEMEINNUETZIG:
    QUELLEN_ART[n] = "Gemeinnützig, spendenfinanziert"
for n, *_ in QUELLEN:
    QUELLEN_ART.setdefault(n, "Privater Verlag")


# YouTube-Kanäle von Redaktionen für die Videoreihe: (Name, Kanal-ID, Land)
# Die Kanal-ID steht in der Adresse eines YouTube-Kanals (beginnt mit "UC").
# Videos werden NICHT kopiert, sondern über den offiziellen YouTube-Player
# eingebettet – erst nachdem der Besucher auf das Video klickt.
VIDEO_KANAELE = [
    ("tagesschau",  "UC5NOEUbkLheQcaaRldYW5GA", "de"),
    ("DW News",     "UCknLrEdhRCp1aegoMqRaCZg", "all"),
    ("BBC News",    "UC16niRr50-MSBwiO3YDb3RA", "uk"),
]
