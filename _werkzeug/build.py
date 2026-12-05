# -*- coding: utf-8 -*-
"""
Baut die Inhaltsseiten von mxroyale.com in fünf Sprachen aus einer Quelle:
  EN  /  /tracks/  /how-to-play/  /about/          DE  /de/  /de/strecken/  /de/anleitung/  /de/ueber/
  ES  /es/  /es/pistas/  /es/como-jugar/  /es/acerca-de/   FR  /fr/  /fr/circuits/  /fr/comment-jouer/  /fr/a-propos/
  PT-BR  /pt/  /pt/pistas/  /pt/como-jogar/  /pt/sobre/
plus sitemap.xml (mit hreflang + Bildern), robots.txt, llms.txt, llms-full.txt.
Texte: _werkzeug/texte.py (alle Sprachen), Strecken-Grunddaten + EN/DE-Streckentexte hier bei TRACKS.

Aufruf (im Repo-Root):  python _werkzeug/build.py
Prüft am Ende selbst: Titel ≤ 60, Description ≤ 155 Zeichen, JSON-LD parsebar, hreflang-Gruppen vollständig und gegenseitig.
Ordner mit „_“ veröffentlicht GitHub Pages (Jekyll) nicht – das Skript bleibt privat.
Presse (/press/, /presse/) wird mit gebaut (nur EN/DE, samt ZIP-Pressepaket); rechtliche Seiten NICHT (von Hand gepflegt).
Spiel-Fakten stammen aus dem Spiel-Repo (src/world/track.ts, tracks/*.ts, src/i18n/*.ts, input/tastenBelegung.ts).
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texte import PFAD, FAQ, TX, TRACK_TX, DIFF_INTL, TYP_INTL, BILD_ALT, IN_MX, PRESSE, PRESSE_SHOTS, NEWS, NEWS_TX  # noqa: E402
from texte_seo import STRECKE_BASIS, THEMEN_PFAD, THEMEN_LANG, STRECKE_KW, TIPPS, STRECKE_TX, THEMEN, THEMEN_NAV  # noqa: E402
from texte_seo_intl import STRECKE_KW_INTL, TIPPS_INTL, STRECKE_TX_INTL  # noqa: E402
from texte_landing import LANDING, LANDING_PFAD, LANDING_LANG  # noqa: E402

# SEO 03.12.2026: Streckenseiten auch ES/FR/PT, Landing „Motocross-Spiel online“ EN/ES/FR/PT (hreflang mit /de/motocross-spiel/)
for _id, _v in TIPPS_INTL.items():
    TIPPS[_id] = dict(TIPPS[_id], **_v)
STRECKE_TX = dict(STRECKE_TX, **STRECKE_TX_INTL)
THEMEN = dict(THEMEN, **LANDING)
THEMEN_PFAD = dict(THEMEN_PFAD, **LANDING_PFAD)
THEMEN_LANG = dict(THEMEN_LANG, **LANDING_LANG)
MX_GRUPPE = ('mxen', 'mxde', 'mxes', 'mxfr', 'mxpt')  # dieselbe Seite in fünf Sprachen


def strecke_kw(t, lang):
    if lang in ('en', 'de'):
        return STRECKE_KW[t['id']][0 if lang == 'en' else 1]
    return STRECKE_KW_INTL[t['id']][lang]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://mxroyale.com'
PLAY = 'https://play.mxroyale.com/'
# CRAZYGAMES (29.11.2026): Haupt-Spielweg = CrazyGames (Spieler dort zählen ins Portal-Ranking); eigene Version als zweiter Weg.
# UTM-Parameter schaden nicht und machen den Weg in fremden Statistiken erkennbar.
CG = 'https://www.crazygames.com/game/mx-royale'
CG_UTM = '?utm_source=mxroyale.com&amp;utm_medium=website&amp;utm_campaign=play_button'  # schon HTML-maskiert (nur in href)
STAND = '2026-12-03'
BETA = '2026-11-26'  # Start der offenen Beta (datePublished)
STAND_TXT = {'en': '3 December 2026', 'de': '3. Dezember 2026', 'es': '3 de diciembre de 2026',
             'fr': '3 décembre 2026', 'pt': '3 de dezembro de 2026'}
SOCIAL = [
    'https://www.tiktok.com/@mxroyalegame',
    'https://www.instagram.com/mxroyalegame/',
    'https://www.youtube.com/@mxroyalegame',
]
SPRACHEN = ['en', 'de', 'es', 'fr', 'pt']          # Website-Sprachen (interner Schlüssel)
HL = {'en': 'en', 'de': 'de', 'es': 'es', 'fr': 'fr', 'pt': 'pt-BR'}  # hreflang / <html lang>
KURZ = {'en': 'EN', 'de': 'DE', 'es': 'ES', 'fr': 'FR', 'pt': 'PT'}
LANGS = ['en', 'de', 'es', 'fr', 'pt-BR']           # Sprachen des Spiels (JSON-LD)
PLAY_Q = {'en': '', 'de': '?lang=de', 'es': '?lang=es', 'fr': '?lang=fr', 'pt': '?lang=pt'}

# hreflang-Gruppen: Inhaltsseiten in allen fünf Sprachen, Presse/Recht nur EN/DE (von Hand gepflegt)
GRUPPEN = [{l: PFAD[l][k] for l in SPRACHEN} for k in ('home', 'tracks', 'how', 'about')] + \
          [{'en': PFAD['en'][k], 'de': PFAD['de'][k]} for k in ('press', 'legal', 'privacy')] + \
          [{'en': '/news/', 'de': '/de/neuigkeiten/'}]
NEWS_PFAD = {'en': '/news/', 'de': '/de/neuigkeiten/'}
PRIO = {'/motocross-game-online/': '0.8', '/es/juego-de-motocross/': '0.8', '/fr/jeu-de-motocross/': '0.8', '/pt/jogo-de-motocross/': '0.8',
        '/dirt-bike-game/': '0.7', '/supercross-game/': '0.7', '/de/motorrad-spiel/': '0.7', '/de/motocross-spiel/': '0.8',
        '/': '1.0', '/de/': '0.9', '/es/': '0.9', '/fr/': '0.9', '/pt/': '0.9',
        '/tracks/': '0.8', '/how-to-play/': '0.8', '/about/': '0.7', '/press/': '0.4', '/presse/': '0.3',
        '/legal/': '0.1', '/impressum/': '0.1', '/privacy/': '0.1', '/datenschutz/': '0.1'}


def prio(p):
    return PRIO.get(p, '0.7' if p.endswith(('strecken/', 'pistas/', 'circuits/', 'anleitung/', 'como-jugar/', 'comment-jouer/', 'como-jogar/')) else '0.6')


def gruppe(pfad):
    for g in GRUPPEN:
        if pfad in g.values():
            return g
    raise KeyError(pfad)


def bild_slug(t):
    """Dateiname des Streckenbilds = Streckenname, z. B. 'sunvale-mx-park'."""
    return re.sub(r'[^a-z0-9]+', '-', t['name'].lower()).strip('-')


# ── Strecken (Reihenfolge: leicht → schwer, dann Freeride) ─────────────────────────────────────────
DIFF = {
    'Beginner': ('Beginner', 'Einsteiger'), 'Mittel': ('Medium', 'Mittel'),
    'Mittel bis schwer': ('Medium–hard', 'Mittel bis schwer'), 'Schwer': ('Hard', 'Schwer'), 'Freeride': ('Freeride', 'Freeride'),
}
TRACKS = [
    dict(id='sunvale', name='Sunvale MX Park', diff='Beginner', field=10, typ=('Motocross', 'Motocross'),
         en_k='The beginner track: a farm-country MX park with rollers, small tables and a creek ford.',
         en='Most riders start here. Wide grassy turns, rollers and small tables lead over cow pastures and past hay bales, and one section runs straight through a creek. A good place to learn the pop and your first whips.',
         de_k='Die Einsteiger-Strecke: ein MX-Park zwischen Wiesen und Hof, mit Rollern, kleinen Tables und einer Bach-Furt.',
         de='Hier fangen die meisten an. Breite Wiesenkurven, Roller und kleine Tables führen über Kuhweiden und an Heuballen vorbei, ein Abschnitt geht mitten durch den Bach. Ideal, um den Pop und die ersten Whips zu lernen.'),
    dict(id='larkmeadow', name='Larkmeadow SX', diff='Mittel', field=12, typ=('Supercross', 'Supercross'),
         en_k='Supercross in a night stadium: rhythm lanes, whoops, a sand section and a finish-line triple.',
         en='A short, tight supercross track under stadium lights. Rhythm lanes, a whoops section and a sand section come one after another, and the lap ends with an SX double and a triple over the finish line.',
         de_k='Supercross im Nachtstadion: Rhythmus-Reihen, Whoops, Sand-Sektion und ein Triple über die Ziellinie.',
         de='Eine kurze, enge Supercross-Strecke unter Flutlicht. Rhythmus-Reihen, Whoops und eine Sand-Sektion folgen dicht aufeinander, am Ende der Runde warten ein SX-Double und ein Triple über die Ziellinie.'),
    dict(id='frostline', name='Frostline MX', diff='Mittel', field=12, typ=('Snow', 'Schnee'),
         en_k='Snow track down a ski slope, along the chairlift and over the Frozen Creek Gap.',
         en='Frostline runs down a ski slope in winter: along the chairlift line, past snow cannons and over the Frozen Creek Gap. Snow rollers and a big jump into the finish straight close the lap.',
         de_k='Schneestrecke auf einer Skipiste, entlang des Sessellifts und über den Frozen Creek Gap.',
         de='Frostline führt im Winter eine Skipiste hinunter: entlang der Lifttrasse, an Schneekanonen vorbei und über den Frozen Creek Gap. Schneewellen und ein großer Sprung auf die Zielgerade schließen die Runde.'),
    dict(id='monsoon', name='Monsoon Terraces', diff='Mittel', field=12, typ=('Motocross', 'Motocross'),
         en_k='A flowing track over rice terraces on a hillside, with a terrace chain and a wooden aqueduct.',
         en='A flowing layout on a terraced hillside. A chain of jumps drops from terrace to terrace, the track passes bamboo and runs along a wooden aqueduct. Rewards a smooth line more than raw speed.',
         de_k='Flow-Strecke über Reisterrassen am Hang, mit Terrassen-Kette und Holz-Aquädukt.',
         de='Ein flüssiger Kurs am Terrassenhang. Eine Sprung-Kette geht von Terrasse zu Terrasse, die Strecke führt an Bambus vorbei und entlang eines Holz-Aquädukts. Hier zählt eine saubere Linie mehr als rohes Tempo.'),
    dict(id='mirage-flats', name='Mirage Flats', diff='Mittel bis schwer', field=12, typ=('Desert', 'Wüste'),
         en_k='Desert jump park on a dry lake bed, with a rail gap over the train tracks and a long washboard.',
         en='A jump park in the desert. You clear the railway with the Rail Gap, hammer through a washboard section on the dry lake bed and finish with the Mirage table. Lots of air time, little room for mistakes on the landings.',
         de_k='Wüsten-Sprungpark auf einem ausgetrockneten See, mit Rail Gap über die Gleise und langem Waschbrett.',
         de='Ein Sprungpark in der Wüste. Mit dem Rail Gap geht es über die Bahngleise, auf dem Salzsee-Boden durch ein Waschbrett, zum Schluss über den Fata-Morgana-Table. Viel Airtime, wenig Platz für Fehler bei der Landung.'),
    dict(id='herbst', name='Glutwald MX', diff='Mittel bis schwer', field=10, typ=('Forest', 'Wald'),
         en_k='Autumn forest in evening light, with fire at three jumps, a big step-up and a big step-down.',
         en='An autumn forest track in low evening light. Three jumps have fire next to them, the climb has a big step-up and the descent a big step-down into the valley. Leaves, roots and rhythm sections in between.',
         de_k='Herbstwald im Abendlicht, Feuer an drei Sprüngen, großer Step-up und großer Step-down.',
         de='Eine Herbstwald-Strecke im Abendlicht. Neben drei Sprüngen brennt Feuer, bergauf wartet ein großer Step-up, bergab ein großer Step-down ins Tal. Dazwischen Laub, Wurzeln und Rhythmus-Passagen.'),
    dict(id='rustleaf', name='Rustleaf Hollow', diff='Mittel bis schwer', field=10, typ=('Forest', 'Wald'),
         en_k='A twisty autumn woods track with roots, a muddy hollow and a log-skidding lane.',
         en='Narrow and twisty: Rustleaf winds through autumn woods over root carpets, through a muddy hollow, along a log-skidding lane and past an excavator. A track for precise steering rather than flat-out speed.',
         de_k='Schlängel-Waldstrecke im Herbst mit Wurzeln, Matsch-Senke und Holzrücke-Gasse.',
         de='Eng und kurvig: Rustleaf schlängelt sich durch den Herbstwald, über Wurzelteppiche, durch eine Matsch-Senke, die Holzrücke-Gasse entlang und an einem Bagger vorbei. Eine Strecke für genaues Lenken statt Vollgas.'),
    dict(id='neonharbor', name='Neon Harbor SX', diff='Mittel bis schwer', field=12, typ=('Supercross', 'Supercross'),
         en_k='Supercross at night in a harbour hall: container table, crane turn, dock whoops and a triple.',
         en='The second supercross track sits in a harbour hall at night. You jump a table built from shipping containers, turn under a crane, fight through the dock whoops and go for the Harbor Triple.',
         de_k='Supercross bei Nacht in der Hafenhalle: Container-Table, Kran-Kehre, Dock-Whoops und ein Triple.',
         de='Die zweite Supercross-Strecke liegt nachts in einer Hafenhalle. Gesprungen wird über einen Table aus Containern, gewendet unter dem Kran, dazu Dock-Whoops und das Harbor Triple.'),
    dict(id='pine-ridge', name='Pine Ridge GP', diff='Schwer', field=12, typ=('Grand Prix', 'Grand Prix'),
         en_k='A long forest Grand Prix up a ridge, with Horsepower Hill, the Stump Double and the Ridge Double.',
         en='A classic outdoor Grand Prix through pine forest. The track climbs Horsepower Hill, runs along the ridge over roots and doubles and comes back down through the woods. Long laps, a full gate of 12 riders.',
         de_k='Langer Wald-Grand-Prix über einen Bergkamm, mit Horsepower Hill, Stump Double und Ridge Double.',
         de='Ein klassischer Outdoor-Grand-Prix durch den Kiefernwald. Die Strecke klettert den Horsepower Hill hinauf, führt über Wurzeln und Doubles den Kamm entlang und durch den Wald zurück. Lange Runden, volles Starterfeld mit 12 Fahrern.'),
    dict(id='sandglass', name='Sandglass Canyon GP', diff='Schwer', field=12, typ=('Canyon', 'Canyon'),
         en_k='Desert canyon Grand Prix: rock steps, a mesa table, a slot canyon, a cliff drop and a road gap.',
         en='Sandglass takes you through red desert canyons. Rock steps and slabs, a table on top of a mesa, a narrow slot canyon, a drop off a cliff and a Road Gap over the highway, then back down the wash through the whoops.',
         de_k='Canyon-Grand-Prix in der Wüste: Felsstufen, Mesa-Table, Slot-Canyon, Klippen-Drop und Road Gap.',
         de='Sandglass führt durch rote Wüsten-Canyons: Felsstufen und Felsplatten, ein Table oben auf der Mesa, ein enger Slot-Canyon, ein Drop von der Klippe und ein Road Gap über den Highway, dann durch die Whoops im Trockental zurück.'),
    dict(id='highcrest', name='Highcrest Valley GP', diff='Schwer', field=12, typ=('Mountain', 'Berg'),
         en_k='A long, fast mountain GP with 38 m of elevation, limestone slabs, switchbacks and a waterfall.',
         en='The fastest outdoor track: Highcrest climbs 38 metres through forest and rock, over limestone slabs and up switchbacks to the summit, then drops through a rock gate and past a waterfall.',
         de_k='Langer, schneller Berg-GP mit 38 m Höhenunterschied, Kalkplatten, Serpentinen und Wasserfall.',
         de='Die schnellste Outdoor-Strecke: Highcrest steigt 38 Meter durch Wald und Fels an, über Kalkplatten und Serpentinen zum Gipfel, und fällt dann durch ein Felstor und an einem Wasserfall vorbei ab.'),
    dict(id='canopy', name='Canopy Hollow', diff='Schwer', field=10, typ=('Rainforest', 'Regenwald'),
         en_k='Rainforest in a hollow: canyon gap, suspension bridge, tree tunnel, waterfall and a dragon’s back.',
         en='A twisting rainforest track down in a hollow. Jump a canyon gap, cross a suspension bridge, ride through a tunnel of trees and past a waterfall, and keep your balance on the dragon’s back.',
         de_k='Regenwald in einer Senke: Schlucht-Gap, Hängebrücke, Baumtunnel, Wasserfall und Dragon’s Back.',
         de='Eine kurvige Regenwald-Strecke in einer Senke. Es geht über einen Schlucht-Gap und eine Hängebrücke, durch einen Baumtunnel, am Wasserfall vorbei und über den Dragon’s Back.'),
    dict(id='tidewater', name='Tidewater Flats', diff='Schwer', field=10, typ=('Beach', 'Strand'),
         en_k='A technical sand GP on the coast at low tide, with a creek gap and a ride through a shipwreck.',
         en='Sand riding on the coast at low tide. Ripples and soft sand everywhere, a gap over a tidal creek, a turn by the lighthouse, a lane between the groynes and a line straight through an old shipwreck.',
         de_k='Technischer Sand-GP an der Küste bei Ebbe, mit Priel-Gap und Durchfahrt durchs Schiffswrack.',
         de='Sandfahren an der Küste bei Ebbe. Überall Rippeln und weicher Sand, ein Gap über den Priel, eine Kehre am Leuchtfeuer, eine Gasse zwischen den Buhnen und eine Linie mitten durch ein altes Schiffswrack.'),
    dict(id='ironcut', name='Ironcut Quarry', diff='Schwer', field=10, typ=('Quarry', 'Steinbruch'),
         en_k='A disused quarry: switchbacks up the mining terraces, a pit drop and a dragon’s back on the rim.',
         en='Ironcut climbs a disused quarry in switchbacks from terrace to terrace. On top you ride a dragon’s back along the rim before a steep drop back down into the pit.',
         de_k='Stillgelegter Steinbruch: Serpentinen über die Abbau-Terrassen, Grubendrop und Drachenrücken an der Kante.',
         de='Ironcut klettert in Serpentinen von Terrasse zu Terrasse durch einen stillgelegten Steinbruch. Oben an der Kante wartet ein Drachenrücken, dann geht es steil zurück in die Grube.'),
    dict(id='saltpan', name='Saltpan Speedway', diff='Schwer', field=12, typ=('Salt lake', 'Salzsee'),
         en_k='A fast Grand Prix on a salt lake, with the Salt Crust Triple and a conveyor table.',
         en='Wide open and fast: Saltpan crosses a salt lake with long straights and rollers. The highlights are the Salt Crust Triple and a table next to the salt works’ conveyor belt.',
         de_k='Schneller Grand Prix auf einem Salzsee, mit Salt Crust Triple und Förderband-Table.',
         de='Weit und schnell: Saltpan führt über einen Salzsee mit langen Geraden und Rollern. Höhepunkte sind das Salt Crust Triple und ein Table am Förderband der Saline.'),
    dict(id='freeride', name='Dust Devil Freeride', diff='Freeride', field=None, typ=('Freeride', 'Freeride'),
         en_k='Freeride map: jump lines, a step-up, a hip and a foam pit, with no laps and no timer.',
         en='No laps, no timer, no opponents. Dust Devil is an open map with jump lines, a step-up, a hip and a foam pit to practise tricks without consequences.',
         de_k='Freeride-Map: Sprung-Linien, Step-up, Hip und Foam-Pit, ohne Runden und ohne Uhr.',
         de='Keine Runden, keine Uhr, keine Gegner. Dust Devil ist eine offene Map mit Sprung-Linien, Step-up, Hip und Foam-Pit, auf der du Tricks ohne Folgen üben kannst.'),
    dict(id='arena', name='Midnight Arena', diff='Freeride', field=None, typ=('Freestyle', 'Freestyle'),
         en_k='Freestyle motocross night show in a stadium, with kickers for whips, flips and big air.',
         en='A freestyle motocross show at night in a stadium. Separate ramps for whips, backflips, Nac-Nacs, Can-Cans and big air, plus a quarterpipe and fireworks.',
         de_k='Freestyle-Motocross-Show bei Nacht im Stadion, mit Kickern für Whips, Flips und Big Air.',
         de='Eine Freestyle-Motocross-Show bei Nacht im Stadion. Eigene Rampen für Whips, Backflips, Nac-Nacs, Can-Cans und Big Air, dazu eine Quarterpipe und Feuerwerk.'),
]
N_RACE = sum(1 for t in TRACKS if t['diff'] != 'Freeride')
N_FREE = len(TRACKS) - N_RACE
# Rundenlänge in Metern (Spiel-Repo src/world/streckenLaengen.ts = planTrack(def).length; im Menü als km angezeigt)
LAENGE_M = {'pine-ridge': 1838, 'sunvale': 1332, 'sandglass': 1693, 'herbst': 2372, 'larkmeadow': 937, 'highcrest': 1882,
            'mirage-flats': 1669, 'rustleaf': 1905, 'frostline': 1720, 'canopy': 2243, 'neonharbor': 1090, 'monsoon': 1618,
            'tidewater': 2161, 'ironcut': 1197, 'saltpan': 2476}


def strecke_pfad(t, lang):
    """SEO 02.12.: eigene Seite je Strecke (nur EN/DE), Slug = Streckenname wie beim Bild."""
    return STRECKE_BASIS[lang] + bild_slug(t) + '/'


def strecke_link(t, lang):
    """Link auf eine Strecke: eigene Seite (EN/DE), sonst Anker auf der Strecken-Seite."""
    return strecke_pfad(t, lang) if lang in STRECKE_BASIS else PFAD[lang]['tracks'] + '#' + t['id']


GRUPPEN += [{l: strecke_pfad(t, l) for l in STRECKE_BASIS} for t in TRACKS]
GRUPPEN += [{THEMEN_LANG[k]: p} for k, p in THEMEN_PFAD.items() if k not in MX_GRUPPE]  # Themenseiten ohne Übersetzung
GRUPPEN += [{THEMEN_LANG[k]: THEMEN_PFAD[k] for k in MX_GRUPPE}]  # Motocross-Spiel online: EN/DE/ES/FR/PT

e = html.escape
LAZY = ' loading="lazy"'
FONTS_CSS = re.sub(r'\s+', ' ', re.sub(r'url\(([^)/]+\.woff2)\)', r'url(/fonts/\1)',
                   open(os.path.join(ROOT, 'fonts', 'fonts.css'), encoding='utf-8').read())).strip()
FONTS = ''.join(f'<link rel="preload" as="font" type="font/woff2" href="/fonts/{f}.woff2" crossorigin>\n' for f in (
    'HTxyL3I-JCGChYJ8VI-L6OO_au7B6xTrW3bmu4kG', 'wlpigxjLBV1hqnzfr-F8sEYMB0Yybp0mudRfi6m_B2sl', 'wlpigxjLBV1hqnzfr-F8sEYMB0Yybp0mudRfw6-_B2sl'))



CSS = """
:root{--bg:#15130f;--bg2:#1f1b15;--bg3:#2a251d;--text:#f4efe6;--muted:#bdb4a5;--gelb:#f5b82e;color-scheme:dark}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.55 "Barlow Semi Condensed",system-ui,sans-serif}
a{color:inherit}
p a,li a,td a,dd a{color:var(--gelb)}
.wrap{max-width:1080px;margin:0 auto;width:100%}
.skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:8px;z-index:9;background:var(--gelb);color:var(--bg);padding:8px 12px}
.nav{position:relative;z-index:2;padding:14px 16px;text-shadow:0 1px 3px rgba(0,0,0,.6)}
.nav .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px 18px}
.marke{font:italic 900 26px/1 "Barlow Condensed",sans-serif;text-decoration:none;letter-spacing:-.01em}
.marke span{background:var(--gelb);color:var(--bg);padding:1px 6px 0;display:inline-block;transform:skewX(-10deg)}
.nav ul{display:flex;flex-wrap:wrap;gap:4px 16px;list-style:none;margin:0;padding:0;font-weight:700;font-size:16px}
.nav ul a{text-decoration:none;display:inline-block;padding:6px 0}
.nav ul a:hover,.nav ul a[aria-current]{color:var(--gelb)}
.hero{position:relative;min-height:92vh;display:grid;grid-template-rows:auto 1fr;overflow:hidden}
.hero-bild{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 0;z-index:0}
.hero::after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(21,19,15,.55),rgba(21,19,15,0) 16%),linear-gradient(0deg,var(--bg) 2%,rgba(21,19,15,.55) 40%,rgba(21,19,15,.1) 75%)}
.hero-inhalt{position:relative;z-index:2;align-self:end;padding:0 16px 9vh}
.logo{display:inline-flex;flex-direction:column;line-height:.82;font-family:"Barlow Condensed",sans-serif}
.logo .mx{font-weight:900;font-style:italic;font-size:clamp(84px,19vw,170px);letter-spacing:-.02em}
.logo .pl{align-self:flex-start;margin-top:.05em;background:var(--gelb);color:var(--bg);font-weight:900;font-style:italic;font-size:clamp(36px,8vw,72px);padding:.06em .3em 0;transform:skewX(-10deg);border:3px solid var(--bg);box-shadow:4px 4px 0 var(--bg)}
h1.claim{font:700 clamp(22px,3.6vw,30px)/1.25 "Barlow Semi Condensed",sans-serif;text-transform:none;margin:26px 0 6px;max-width:680px}
.claim-sub{font:600 clamp(17px,2.4vw,21px)/1.3 "Barlow Semi Condensed",sans-serif;margin:0 0 26px;color:var(--muted)}
.los{display:inline-block;background:var(--gelb);color:var(--bg);text-decoration:none;font:italic 900 clamp(26px,5vw,36px) "Barlow Condensed",sans-serif;text-transform:uppercase;padding:14px 40px 12px;transform:skewX(-8deg);box-shadow:5px 5px 0 #000;transition:transform .12s}
.los:hover{transform:skewX(-8deg) translateY(-2px)}
.los.klein-los{font-size:24px;padding:10px 26px 8px}
.wege{display:inline-flex;flex-direction:column;align-items:flex-start;gap:12px;max-width:100%}
.los.cg{max-width:100%;text-align:center;font-size:clamp(22px,5vw,36px);padding:14px clamp(18px,4vw,40px) 12px}
.los.cg.klein-los{font-size:clamp(20px,4vw,24px);padding:10px 22px 8px}
.los.cg small{display:block;font:700 13px/1.2 "Barlow Semi Condensed",sans-serif;text-transform:none;letter-spacing:.02em;opacity:.8;margin-top:2px}
.hier{color:var(--text);font:700 17px/1.3 "Barlow Semi Condensed",sans-serif;text-decoration:underline;text-decoration-color:var(--gelb);text-decoration-thickness:2px;text-underline-offset:4px;padding:4px 0}
.hier:hover{color:var(--gelb)}
.hier-info{display:block;color:var(--muted);font-size:14px;margin-top:-10px}
.klein{color:var(--muted);margin-top:14px;font-size:15px}
section{padding:64px 16px}
h1,h2{font:italic 900 clamp(34px,6vw,52px)/1 "Barlow Condensed",sans-serif;text-transform:uppercase;margin:0 0 28px}
h1 span,h2 span{color:var(--gelb)}
h3{font:italic 800 26px/1.1 "Barlow Condensed",sans-serif;text-transform:uppercase;margin:0 0 6px}
.lead{font-size:20px;max-width:760px;margin:0 0 28px}
.karten{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}
.karte{background:var(--bg2);border-left:4px solid var(--gelb);padding:18px 20px}
.karte b{display:block;font:italic 800 26px "Barlow Condensed",sans-serif;text-transform:uppercase;margin-bottom:4px}
.karte p{margin:0;color:var(--muted)}
.strecken{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;list-style:none;margin:0;padding:0}
.strecken li{background:var(--bg2)}
.strecken a{text-decoration:none;display:block;height:100%}
.strecken img,.strecke img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block;background:var(--bg3)}
.strecken div{padding:12px 14px 16px}
.strecken p{margin:4px 0 0;color:var(--muted);font-size:16px}
.tag{display:inline-block;font-size:14px;font-weight:700;color:var(--bg);background:var(--gelb);padding:0 6px;margin-right:6px}
.tag.grau{background:var(--bg3);color:var(--text)}
@media (max-width:560px){.strecken{grid-template-columns:1fr 1fr;gap:10px}.strecken div{padding:8px 10px 12px}.strecken h3{font-size:19px}.strecken p{font-size:14px;line-height:1.4}.tag{font-size:12px;margin-bottom:2px}}
.mehr{display:inline-block;margin-top:22px;font-weight:700;color:var(--gelb)}
.faq{max-width:820px}
.faq h3{font:700 21px/1.3 "Barlow Semi Condensed",sans-serif;text-transform:none;margin:26px 0 6px}
.faq p{margin:0;color:var(--muted)}
.team,.dunkel{background:var(--bg2)}
.seitenkopf{padding:40px 16px 8px}
.strecke{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:24px;align-items:center;padding:28px 0;border-top:1px solid var(--bg3);scroll-margin-top:16px}
.strecke p{margin:8px 0 0}
.fakten{color:var(--muted);font-size:15px;margin-top:6px}
@media (max-width:720px){.strecke{grid-template-columns:1fr;gap:12px}}
.text{max-width:820px}
.text h2{font-size:clamp(28px,5vw,40px);margin:44px 0 14px}
.text ul{padding-left:20px}.text li{margin:6px 0}
kbd{display:inline-block;min-width:1.6em;text-align:center;background:var(--bg3);border:1px solid #4a4234;border-bottom-width:3px;border-radius:4px;padding:0 6px;font:700 15px/1.5 "Barlow Semi Condensed",sans-serif}
table{border-collapse:collapse;width:100%;margin:8px 0 0}
th,td{padding:9px 10px;border-bottom:1px solid var(--bg3);vertical-align:top;text-align:left}
th{color:var(--muted);font-weight:500;width:34%}
.tabelle{overflow-x:auto}
footer{padding:40px 16px 60px;color:var(--muted);font-size:15px;border-top:1px solid var(--bg3)}
footer .wrap{display:flex;flex-wrap:wrap;gap:14px 36px;justify-content:space-between}
.nav .sprachen{display:flex;gap:0 10px;font-size:14px;letter-spacing:.04em}
.nav .sprachen a{opacity:.75}.nav .sprachen a[aria-current]{opacity:1;color:var(--gelb)}
.box{background:var(--bg2);padding:16px 18px;border-left:4px solid var(--gelb);margin:8px 0 18px;white-space:pre-line}
.box b{display:block;color:var(--gelb);margin-bottom:4px}
.dl{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}
.dl a{display:block;background:var(--bg2);padding:10px;text-decoration:none;color:var(--text);font-size:15px}
.dl img{width:100%;height:auto;display:block;margin-bottom:6px}
footer ul{list-style:none;margin:0;padding:0}footer li{margin:4px 0}
footer a{text-decoration:none}footer a:hover{color:var(--gelb);text-decoration:underline}
"""

SCRIPT = """<script>
  // Adresse des Spiels (Release-Server). spiel.json pflegt der Link-Wächter auf dem Server, falls sich der Tunnel ändert.
  var SPIEL = 'https://play.mxroyale.com/', Q = '%s';
  var sofort = /[?&](los|play)(=|&|$)/.test(location.search);
  function setze(u) { SPIEL = u; document.querySelectorAll('a.spiel').forEach(function (a) { a.href = SPIEL + (location.search || Q); }); }
  setze(SPIEL);
  fetch('/spiel.json', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (j) { if (j && /^https:\\/\\//.test(j.spiel)) setze(j.spiel); })
    .catch(function () {}).then(function () { if (sofort) location.replace(SPIEL + (location.search || Q)); });
</script>"""

# SOCIAL-LINKS (01.12.2026): Kurz-Links /tt /yt /ig /x /dc → Startseite mit ?von=<code>. Das Skript merkt sich die Quelle
# für die Sitzung, hängt sie an den CrazyGames-Knopf (utm_source) und den Link zur eigenen Version (?von=) und meldet Klicks
# anonym an den Zähler von play.mxroyale.com (sendBeacon, text/plain → keine Vorabfrage). Team-Geräte (/team/) zählen als Test.
# Gesendet werden nur: Ereignis, Gerät (handy|desktop), Quelle (Kurz-Code oder Host der Herkunftsseite). Keine Kennung.
KURZLINKS = {'tt': 'tiktok', 'yt': 'youtube', 'ig': 'instagram', 'x': 'x', 'dc': 'discord'}
ZAEHLER_URL = 'https://play.mxroyale.com/api/zaehler'
ZAEHL_JS = """<script>
(function () {
  var Z = '""" + ZAEHLER_URL + """', s = function (f) { try { return f(); } catch (e) { return null; } };
  var p = new URLSearchParams(location.search), sauber = function (v) { v = (v || '').trim().toLowerCase(); return /^[a-z0-9._-]{1,30}$/.test(v) ? v : ''; };
  var t = p.get('team');
  if (t === 'an' || t === 'aus') {
    s(function () { t === 'an' ? localStorage.setItem('mx.team', '1') : localStorage.removeItem('mx.team'); });
    document.cookie = 'mx_team=' + (t === 'an' ? '1; Max-Age=63072000' : '; Max-Age=0') + '; Path=/; Domain=mxroyale.com; SameSite=Lax; Secure';
  }
  var team = s(function () { return localStorage.getItem('mx.team') === '1'; }) || /(^|;\\s*)mx_team=1(;|$)/.test(document.cookie);
  if (team && !/(^|;\\s*)mx_team=1(;|$)/.test(document.cookie)) document.cookie = 'mx_team=1; Max-Age=63072000; Path=/; Domain=mxroyale.com; SameSite=Lax; Secure';
  var von = sauber(p.get('von') || p.get('utm_source'));
  if (von) s(function () { sessionStorage.setItem('mx.von', von); }); else von = sauber(s(function () { return sessionStorage.getItem('mx.von'); }));
  var ref = s(function () { return document.referrer ? new URL(document.referrer).hostname.toLowerCase() : ''; }) || '';
  if (!/(^|\\.)mxroyale\\.com$/.test(ref)) s(function () { if (sessionStorage.getItem('mx.ref') === null) sessionStorage.setItem('mx.ref', ref); });
  var herkunft = s(function () { return sessionStorage.getItem('mx.ref'); }); if (herkunft === null) herkunft = ref;
  var test = team || /[?&]zaehler=test(&|$)/.test(location.search);
  var handy = /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Mac/.test(navigator.platform));
  window.mxZaehle = function (ereignis) {
    if (!test && (navigator.webdriver || /bot|crawl|spider|slurp|preview/i.test(navigator.userAgent))) return;
    var b =JSON.stringify({ ereignis: ereignis, geraet: handy ? 'handy' : 'desktop', quelle: herkunft.slice(0, 100), von: von || undefined, test: test || undefined });
    s(function () { if (!(navigator.sendBeacon && navigator.sendBeacon(Z, new Blob([b], { type: 'text/plain' })))) fetch(Z, { method: 'POST', body: b, mode: 'no-cors', keepalive: true, credentials: 'include' }); });
  };
  function mitVon(a, cg) {
    if (!von) return;
    var name = { tt: 'tiktok', yt: 'youtube', ig: 'instagram', dc: 'discord' }[von] || von;
    if (cg) a.href = a.href.replace(/[?].*$/, '') + '?utm_source=' + encodeURIComponent(name) +'&utm_medium=social&utm_campaign=mxroyale_link';
    else if (!/[?&]von=/.test(a.href)) a.href += (a.href.indexOf('?') < 0 ? '?' : '&') + 'von=' + encodeURIComponent(von);
  }
  function wege() {
    document.querySelectorAll('a.cg').forEach(function (a) {
      mitVon(a, true);
      a.addEventListener('click', function () { mitVon(a, true); window.mxZaehle('cg_klick'); });
    });
    document.querySelectorAll('a.spiel').forEach(function (a) {
      a.addEventListener('click', function () { mitVon(a, false); window.mxZaehle('hier_klick'); });
    });
  }
  window.mxWege = wege;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', wege); else wege();
})();
</script>"""


def kurzlink_seite(code, name):
    """Kurz-Link mxroyale.com/<code>/: zählt „kurzlink“ (Quelle = code) und leitet auf die Startseite mit ?von=<code>."""
    ziel = f'/?von={code}'
    js = ZAEHL_JS.replace("var p = new URLSearchParams(location.search)", "var p = new URLSearchParams('?von=" + code + "' + location.search.replace(/^[?]/, '&'))")
    assert js != ZAEHL_JS
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MX Royale</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}/">
<meta http-equiv="refresh" content="1; url={ziel}">
{js}
<script>window.mxZaehle('kurzlink'); location.replace('{ziel}' + location.search.replace(/^[?]/, '&') + location.hash);</script>
</head>
<body style="background:#15130f;color:#f4efe4;font:600 18px system-ui,sans-serif;display:grid;place-items:center;height:100vh;margin:0">
<a href="{ziel}" style="color:#f2b632">MX Royale – free motocross game ({name})</a>
</body>
</html>
"""


def team_seite():
    """/team/: setzt den Team-Merker (localStorage + Cookie mx_team=1 für *.mxroyale.com) → Zähler/Herkunft zählen das Gerät als Test."""
    return """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MX Royale – Team-Gerät</title>
<meta name="robots" content="noindex, nofollow">
<script>if (!/[?&]team=/.test(location.search)) history.replaceState(null, '', '?team=' + (/[?&]aus(&|=|$)/.test(location.search) ? 'aus' : 'an'));</script>
""" + ZAEHL_JS + """
</head>
<body style="background:#15130f;color:#f4efe4;font:500 18px/1.5 system-ui,sans-serif;max-width:520px;margin:0 auto;padding:32px 16px">
<h1 style="color:#f2b632;font-size:26px">MX Royale – Team-Gerät</h1>
<p id="st">…</p>
<p>Gilt für mxroyale.com, play.mxroyale.com und tester.mxroyale.com in <b>diesem Browser</b>. Spielstarts, Klicks, Runden und Konten
von diesem Gerät landen im Zähler als „test“ und verfälschen die echten Zahlen nicht.</p>
<p><a id="los" style="color:#f2b632" href="https://play.mxroyale.com/?team=an">Weiter ins Spiel</a> ·
<a style="color:#9a927f" href="/team/?team=aus">Markierung entfernen</a></p>
<script>
  var an = /(^|;\\s*)mx_team=1(;|$)/.test(document.cookie);
  document.getElementById('st').textContent = an ? '✅ Dieses Gerät ist als Team markiert.' : 'Markierung ist AUS – dieses Gerät zählt wieder normal.';
  if (!an) document.getElementById('los').href = 'https://play.mxroyale.com/?team=aus';
</script>
</body>
</html>
"""


def ctx(lang, **mehr):
    p = PFAD[lang]
    d = dict(nr=N_RACE, nf=N_FREE, sx=', '.join(t['name'] for t in TRACKS if t['typ'][0] == 'Supercross'),
             tracks=p['tracks'], how=p['how'], about=p['about'], press=p['press'], stand=STAND_TXT[lang],
             ride=ride(lang, ' klein-los'))
    d.update(mehr)
    return d


def tx(lang, key, **mehr):
    return TX[lang][key].format(**ctx(lang, **mehr))


def ride(lang, extra=''):
    """Spielwege: groß CrazyGames (Haupt-Weg), darunter kleiner die eigene Version (a.spiel → SCRIPT setzt die Adresse)."""
    return (f'<span class="wege"><a class="los cg{extra}" href="{CG}{CG_UTM}" rel="noopener">{TX[lang]["ride_cg"]}</a>'
            f'<a class="hier spiel" href="{PLAY}{PLAY_Q[lang]}">{TX[lang]["ride_hier"]}</a>'
            f'<small class="hier-info">{TX[lang]["ride_hier_info"]}</small></span>')


def sprachlinks(lang, pfad, lang_codes=True):
    """Links auf dieselbe Seite in den anderen Sprachen (nur vorhandene Gegenstücke)."""
    teile = []
    for l, p in gruppe(pfad).items():
        name = KURZ[l] if lang_codes else TX[l]['lang_name']
        if l == lang:
            teile.append(f'<a href="{p}" aria-current="true" title="{TX[l]["lang_name"]}">{name}</a>')
        else:
            teile.append(f'<a href="{p}" hreflang="{HL[l]}" lang="{HL[l]}" title="{TX[l]["lang_name"]}">{name}</a>')
    return teile


def nav(lang, pfad):
    p, t = PFAD[lang], TX[lang]
    teile = []
    for h, n in ((p['tracks'], t['nav_tracks']), (p['how'], t['nav_how']), (p['about'], t['nav_about'])):
        attr = ' aria-current="page"' if h == pfad else ''
        teile.append(f'<li><a href="{h}"{attr}>{e(n)}</a></li>')
    spr = ''.join(sprachlinks(lang, pfad))
    return (f'<nav class="nav" aria-label="{e(t["nav_aria"])}"><div class="wrap">'
            f'<a class="marke" href="{p["home"]}">MX <span>ROYALE</span></a>'
            f'<ul>{"".join(teile)}<li class="sprachen">{spr}</li></ul></div></nav>')


def footer(lang, pfad):
    p, t = PFAD[lang], TX[lang]
    soc = ''.join(f'<li><a href="{u}" rel="me noopener">{n} @mxroyalegame</a></li>'
                  for u, n in zip(SOCIAL, ['TikTok', 'Instagram', 'YouTube']))
    spr = ''.join(f'<li>{a}</li>' for a in sprachlinks(lang, pfad, lang_codes=False))
    themen = ''.join(f'<li><a href="{THEMEN_PFAD[k]}">{e(n)}</a></li>' for k, n in THEMEN_NAV.get(lang, []))
    return f"""<footer>
  <div class="wrap">
    <div><b>MX Royale</b><br>{e(t['foot_claim'])}<br>© 2026 MX Royale</div>
    <ul><li><a href="{p['home']}">{e(t['home'])}</a></li><li><a href="{p['tracks']}">{e(t['nav_tracks'])}</a></li><li><a href="{p['how']}">{e(t['nav_how'])}</a></li><li><a href="{p['about']}">{e(t['nav_about'])}</a></li><li><a href="{p['press']}">{e(t['nav_press'])}</a></li><li><a href="{NEWS_PFAD.get(lang, '/news/')}">{e(NEWS_TX.get(lang, NEWS_TX['en'])['nav'])}</a></li>{themen}</ul>
    <ul>{soc}</ul>
    <ul><li><a href="mailto:info@mxroyale.com">info@mxroyale.com</a></li><li><a href="{p['legal']}">{e(t['legal'])}</a></li><li><a href="{p['privacy']}">{e(t['privacy'])}</a></li></ul>
    <ul aria-label="{e(t['lang_aria'])}">{spr}</ul>
  </div>
</footer>"""


def seite(lang, pfad, titel, desc, body, ld, og_titel=None, preload='', og_bild=('/img/og.jpg', 1200, 630, None), head_extra=''):
    assert len(titel) <= 60, (pfad, len(titel), titel)
    assert len(desc) <= 155, (pfad, len(desc), desc)
    t = TX[lang]
    g = gruppe(pfad)
    alts = ''.join(f'<link rel="alternate" hreflang="{HL[l]}" href="{SITE}{p}">\n' for l, p in g.items())
    if 'en' in g:
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{g["en"]}">\n'
    og_alt_loc = ''.join(f'<meta property="og:locale:alternate" content="{TX[l]["locale"]}">\n' for l in g if l != lang)
    ldjson = json.dumps(ld, ensure_ascii=False, indent=1).replace('</', '<\\/')
    og_t = og_titel or titel
    return f"""<!doctype html>
<!-- Erzeugt von _werkzeug/build.py – Änderungen dort machen, dann neu bauen. -->
<html lang="{HL[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titel)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{pfad}">
{alts}{head_extra}<meta name="theme-color" content="#15130f">
<link rel="icon" href="/img/icon.png">
<link rel="apple-touch-icon" href="/img/icon.png">
{preload}{FONTS}<style>{FONTS_CSS}</style>
<meta property="og:type" content="website">
<meta property="og:site_name" content="MX Royale">
<meta property="og:locale" content="{t['locale']}">
{og_alt_loc}<meta property="og:title" content="{e(og_t)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{pfad}">
<meta property="og:image" content="{SITE}{og_bild[0]}">
<meta property="og:image:width" content="{og_bild[1]}">
<meta property="og:image:height" content="{og_bild[2]}">
<meta property="og:image:alt" content="{e(og_bild[3] or t['og_alt'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(og_t)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}{og_bild[0]}">
<meta name="twitter:image:alt" content="{e(og_bild[3] or t['og_alt'])}">
<style>{CSS.strip()}</style>
<script type="application/ld+json">
{ldjson}
</script>
</head>
<body>
<a class="skip" href="#inhalt">{e(t['skip'])}</a>
{body}
{footer(lang, pfad)}
{SCRIPT % PLAY_Q[lang]}
{ZAEHL_JS}
</body>
</html>
"""


# ── JSON-LD ────────────────────────────────────────────────────────────────────────────────────────
ORG = {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'MX Royale', 'url': SITE + '/',
       'logo': {'@type': 'ImageObject', 'url': SITE + '/img/logo-512.png', 'width': 512, 'height': 512},
       'description': 'Indie game team of three students from Austria',
       'email': 'info@mxroyale.com',
       'contactPoint': {'@type': 'ContactPoint', 'contactType': 'press', 'email': 'press@mxroyale.com'},
       'sameAs': SOCIAL + [CG]}


def website(lang):
    return {'@type': 'WebSite', '@id': SITE + '/#website', 'name': 'MX Royale', 'url': SITE + '/',
            'inLanguage': [HL[l] for l in SPRACHEN], 'publisher': {'@id': SITE + '/#org'}}


def videogame(lang):
    return {
        '@type': ['VideoGame', 'WebApplication'], '@id': SITE + '/#game', 'name': 'MX Royale', 'url': SITE + '/',
        'alternateName': ['MXRoyale', 'MX Royale Motocross'],
        'description': tx(lang, 'vg_desc'), 'inLanguage': LANGS,
        'image': SITE + '/img/og.jpg',
        'screenshot': [{'@type': 'ImageObject', 'url': SITE + bild_url(t), 'caption': bild_alt(t, 'en')} for t in TRACKS[:6]],
        'keywords': 'motocross game, motocross game online, dirt bike game, supercross game, browser game, free racing game',
        'genre': ['Racing', 'Sports', 'Motocross'],
        'gamePlatform': ['Web browser', 'PC', 'Mobile'],
        'applicationCategory': 'GameApplication', 'applicationSubCategory': 'Racing game',
        'operatingSystem': 'Any (web browser)', 'browserRequirements': 'Requires a browser with WebGL 2',
        'playMode': ['SinglePlayer', 'MultiPlayer'],
        'numberOfPlayers': {'@type': 'QuantitativeValue', 'minValue': 1, 'maxValue': 12},
        'gameLocation': [t['name'] for t in TRACKS],
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR', 'availability': 'https://schema.org/InStock',
                   'url': PLAY},
        'isAccessibleForFree': True,
        'datePublished': BETA,
        'publisher': {'@id': SITE + '/#org'}, 'author': {'@id': SITE + '/#org'},
        'sameAs': SOCIAL + [CG],
    }


def faq_liste(lang):
    return [(q, a.format(nr=N_RACE, nf=N_FREE)) for q, a in FAQ[lang]]


def faqpage(lang, pfad):
    return {'@type': 'FAQPage', '@id': SITE + pfad + '#faq', 'inLanguage': HL[lang],
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                           for q, a in faq_liste(lang)]}


def breadcrumb(lang, pfad, name):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'MX Royale', 'item': SITE + PFAD[lang]['home']},
        {'@type': 'ListItem', 'position': 2, 'name': name, 'item': SITE + pfad}]}


def graph(*items):
    return {'@context': 'https://schema.org', '@graph': list(items)}


# ── Strecken-Texte je Sprache ──────────────────────────────────────────────────────────────────────
def t_kurz(t, lang):
    return {'en': t['en_k'], 'de': t['de_k']}.get(lang) or TRACK_TX[lang][t['id']][0]


def t_lang(t, lang):
    return {'en': t['en'], 'de': t['de']}.get(lang) or TRACK_TX[lang][t['id']][1]


def t_diff(t, lang):
    return {'en': DIFF[t['diff']][0], 'de': DIFF[t['diff']][1]}.get(lang) or DIFF_INTL[t['diff']][lang]


def t_typ(t, lang):
    return {'en': t['typ'][0], 'de': t['typ'][1]}.get(lang) or TYP_INTL[t['typ'][0]][lang]


def bild_url(t, klein=False):
    return f'/img/tracks/{bild_slug(t)}{"-480" if klein else ""}.webp'


def bild_alt(t, lang):
    return f'{BILD_ALT[t["id"]][lang]} – {t["name"]} {IN_MX[lang]}'


def img(t, breit=False, lazy=True, lang='en'):
    alt = bild_alt(t, lang)
    if breit:
        return (f'<img src="{bild_url(t)}" srcset="{bild_url(t, True)} 480w, {bild_url(t)} 960w" '
                f'sizes="(max-width:720px) 100vw, 560px" width="960" height="540" alt="{e(alt)}"{LAZY if lazy else ""} decoding="async">')
    k = bild_url(t, True)
    return (f'<img src="{k}" srcset="{k.replace("-480.webp", "-320.webp")} 320w, {k} 480w" sizes="(max-width:560px) 46vw, 340px" '
            f'width="480" height="270" alt="{e(alt)}" loading="lazy" decoding="async">')


def diff_tag(t, lang):
    return f'<span class="tag">{e(t_diff(t, lang))}</span><span class="tag grau">{e(t_typ(t, lang))}</span>'


# ── Startseite ─────────────────────────────────────────────────────────────────────────────────────
def startseite(lang):
    pfad = PFAD[lang]['home']
    c = ctx(lang)
    karten_html = ''.join(f'<div class="karte"><b>{e(k.format(**c))}</b><p>{e(v.format(**c))}</p></div>' for k, v in TX[lang]['karten'])
    strecken = ''.join(
        f'<li><a href="{strecke_link(t, lang)}">{img(t, lang=lang)}<div><h3>{e(t["name"])}</h3>{diff_tag(t, lang)}'
        f'<p>{e(t_kurz(t, lang))}</p></div></a></li>' for t in TRACKS)
    faq = ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in faq_liste(lang))
    body = f"""<header class="hero">
  <picture><source media="(max-aspect-ratio: 4/5)" srcset="/img/hero-beach-jump-hoch-720.webp" width="720" height="867"><img class="hero-bild" src="/img/hero-beach-jump-1600.webp" srcset="/img/hero-beach-jump-800.webp 800w, /img/hero-beach-jump-1600.webp 1600w" sizes="100vw" width="1600" height="900" alt="{e(tx(lang, 'hero_alt'))}" fetchpriority="high"></picture>
  {nav(lang, pfad)}
  <div class="hero-inhalt" id="inhalt">
    <div class="wrap">
      <div class="logo" role="img" aria-label="MX Royale"><span class="mx" aria-hidden="true">MX</span><span class="pl" aria-hidden="true">ROYALE</span></div>
      <h1 class="claim">{e(tx(lang, 'claim'))}</h1>
      <p class="claim-sub">{e(tx(lang, 'claim_sub'))}</p>
      {ride(lang)}
      <p class="klein">{e(tx(lang, 'klein'))}</p>
    </div>
  </div>
</header>

<main>
<section>
  <div class="wrap">
    <h2>{tx(lang, 'h_get')}</h2>
    <p class="lead">{e(tx(lang, 'get_lead'))}</p>
    <div class="karten">{karten_html}</div>
  </div>
</section>

<section class="dunkel" id="tracks">
  <div class="wrap">
    <h2>{tx(lang, 'h_tracks')}</h2>
    <p class="lead">{e(tx(lang, 'lead_tracks'))}</p>
    <ul class="strecken">{strecken}</ul>
    <a class="mehr" href="{PFAD[lang]['tracks']}">{e(tx(lang, 'more_tracks'))}</a>
  </div>
</section>

<section id="faq">
  <div class="wrap faq">
    <h2>{tx(lang, 'h_faq')}</h2>
    {faq}
    <p style="margin-top:28px">{tx(lang, 'faq_more')}</p>
  </div>
</section>

<section class="team">
  <div class="wrap">
    <h2>{tx(lang, 'h_team')}</h2>
    <p style="max-width:720px;margin:0 0 26px">{tx(lang, 'team')}</p>
    {ride(lang)}
  </div>
</section>
</main>"""
    pre = ('<link rel="preload" as="image" href="/img/hero-beach-jump-hoch-720.webp" media="(max-aspect-ratio: 4/5)" fetchpriority="high">\n'
           '<link rel="preload" as="image" href="/img/hero-beach-jump-1600.webp" imagesrcset="/img/hero-beach-jump-800.webp 800w, /img/hero-beach-jump-1600.webp 1600w" '
           'imagesizes="100vw" media="(min-aspect-ratio: 801/1000)" fetchpriority="high">\n')
    ld = graph(ORG, website(lang), videogame(lang), faqpage(lang, pfad))
    return seite(lang, pfad, tx(lang, 'home_titel'), tx(lang, 'home_desc'), body, ld, og_titel=tx(lang, 'home_og'), preload=pre)


def detail(t, lang):
    if lang not in STRECKE_BASIS:
        return ''
    txt = {'en': f'{t["name"]}: details &amp; tips →', 'de': f'{t["name"]}: Details &amp; Tipps →',
           'es': f'{t["name"]}: detalles y consejos →', 'fr': f'{t["name"]} : détails et conseils →',
           'pt': f'{t["name"]}: detalhes e dicas →'}[lang]
    return f'<a class="mehr" style="margin-top:10px" href="{strecke_pfad(t, lang)}">{txt}</a>'


# ── Strecken-Seite ─────────────────────────────────────────────────────────────────────────────────
def streckenseite(lang):
    pfad = PFAD[lang]['tracks']
    arts = []
    for i, t in enumerate(TRACKS):
        fakten = [tx(lang, 'fakt_feld', n=t['field']), tx(lang, 'fakt_tt')] if t['field'] else [tx(lang, 'fakt_free')]
        arts.append(f"""<article class="strecke" id="{t['id']}">
  {img(t, breit=True, lazy=i > 1, lang=lang)}
  <div><h2 style="font-size:clamp(28px,5vw,40px);margin:0 0 8px">{e(t['name'])}</h2>{diff_tag(t, lang)}
  <p>{e(t_lang(t, lang))}</p><p class="fakten">{e(' · '.join(fakten))}</p>{detail(t, lang)}</div>
</article>""")
    sprung = ' · '.join(f'<a href="#{t["id"]}">{e(t["name"])}</a>' for t in TRACKS)
    body = f"""{nav(lang, pfad)}
<main id="inhalt">
<section class="seitenkopf"><div class="wrap">
  <h1>{tx(lang, 'tracks_h1')}</h1>
  <p class="lead">{e(tx(lang, 'tracks_lead'))}</p>
  {ride(lang, ' klein-los')}
  <p class="klein" style="margin-top:24px">{sprung}</p>
</div></section>
<section style="padding-top:8px"><div class="wrap">
{chr(10).join(arts)}
<p style="margin-top:36px">{tx(lang, 'tracks_more')}</p>
{ride(lang)}
</div></section>
</main>"""
    item_list = {'@type': 'ItemList', 'name': tx(lang, 'tracks_list'),
                 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t['name'], 'url': SITE + strecke_link(t, lang),
                                      'image': SITE + bild_url(t)}
                                     for i, t in enumerate(TRACKS)]}
    ld = graph(breadcrumb(lang, pfad, tx(lang, 'tracks_crumb')), item_list)
    sx = TRACKS[1]  # Larkmeadow SX als Vorschaubild der Strecken-Seite
    return seite(lang, pfad, tx(lang, 'tracks_titel'), tx(lang, 'tracks_desc'), body, ld, og_bild=(bild_url(sx), 960, 540, bild_alt(sx, lang)))


# ── Anleitung ──────────────────────────────────────────────────────────────────────────────────────
def anleitung(lang):
    pfad = PFAD[lang]['how']
    body = f"""{nav(lang, pfad)}
<main id="inhalt">
<section class="seitenkopf"><div class="wrap text">
  <h1>{tx(lang, 'how_h1')}</h1>
  {tx(lang, 'how_html')}
  <p style="margin-top:32px">{tx(lang, 'how_next')}</p>
  {ride(lang)}
</div></section>
</main>"""
    ld = graph(breadcrumb(lang, pfad, tx(lang, 'how_crumb')))
    return seite(lang, pfad, tx(lang, 'how_titel'), tx(lang, 'how_desc'), body, ld)


# ── Über / Faktenblatt ─────────────────────────────────────────────────────────────────────────────
def ueber(lang):
    pfad = PFAD[lang]['about']
    c = ctx(lang)
    absatz = ''.join(f'<h2>{e(h)}</h2><p>{e(p.format(**c))}</p>' for h, p in TX[lang]['about_abs'])
    tab = ''.join(f'<tr><th scope="row">{e(k)}</th><td>{e(v.format(**c))}</td></tr>' for k, v in TX[lang]['about_rows'])
    body = f"""{nav(lang, pfad)}
<main id="inhalt">
<section class="seitenkopf"><div class="wrap text">
  <h1>{tx(lang, 'about_h1')}</h1>
  <p class="klein"><time datetime="{STAND}">{e(tx(lang, 'about_stand'))}</time></p>
  {absatz}
  <h2>{e(tx(lang, 'about_tab'))}</h2>
  <div class="tabelle"><table>{tab}</table></div>
  <p style="margin-top:32px">{tx(lang, 'about_more')}</p>
  {ride(lang)}
</div></section>
</main>"""
    titel = tx(lang, 'about_titel')
    about = {'@type': 'AboutPage', '@id': SITE + pfad, 'url': SITE + pfad, 'name': titel, 'inLanguage': HL[lang],
             'dateModified': STAND, 'about': {'@id': SITE + '/#game'}, 'publisher': {'@id': SITE + '/#org'}}
    ld = graph(about, breadcrumb(lang, pfad, tx(lang, 'about_crumb')))
    return seite(lang, pfad, titel, tx(lang, 'about_desc'), body, ld)


# ── Streckenseiten (SEO 02.12.2026, nur EN/DE) ─────────────────────────────────────────────────────
def breadcrumb3(lang, mitte_name, mitte_pfad, name, pfad):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'MX Royale', 'item': SITE + PFAD[lang]['home']},
        {'@type': 'ListItem', 'position': 2, 'name': mitte_name, 'item': SITE + mitte_pfad},
        {'@type': 'ListItem', 'position': 3, 'name': name, 'item': SITE + pfad}]}


def play_link(t, lang):
    """Deep-Link ins Spiel mit vorgewählter Strecke (?strecke=<id>, Spiel: ui/ersterStart.ts startStrecke)."""
    q = f'?strecke={t["id"]}' + ('&amp;lang=' + lang if lang != 'en' else '')
    return PLAY + q


def titel_kurz(*varianten):
    for v in varianten:
        if len(v) <= 60:
            return v
    raise AssertionError(varianten)


def streckenseite_einzeln(t, lang):
    pfad = strecke_pfad(t, lang)
    s, i = STRECKE_TX[lang], TRACKS.index(t)
    kw = strecke_kw(t, lang)
    titel = titel_kurz(f'{t["name"]} – {kw} | MX Royale', f'{t["name"]} – {kw}')
    kurz = t_kurz(t, lang)
    desc = kurz + s['suffix'] if len(kurz + s['suffix']) <= 155 else kurz
    zeilen = [(s['typ'], t_typ(t, lang)), (s['diff'], t_diff(t, lang))]
    if t['field']:
        km = f'{LAENGE_M[t["id"]] / 1000:.1f}'.replace('.', '.' if lang == 'en' else ',')
        zeilen += [(s['laenge'], s['km'].format(km=km)), (s['feld'], s['feld_n'].format(n=t['field'])), (s['modi'], s['modi_rennen'])]
    else:
        zeilen += [(s['modi'], s['modi_free'])]
    tab = ''.join(f'<tr><th scope="row">{e(k)}</th><td>{e(v)}</td></tr>' for k, v in zeilen)
    tipps = ''.join(f'<li>{e(x)}</li>' for x in TIPPS[t['id']][lang])
    if t['typ'][0] in ('Supercross', 'Freestyle'):
        extra = s['intro_sx']
    elif t['diff'] == 'Freeride':
        extra = s['intro_free']
    else:
        extra = ''
    # Weitere Strecken: vorige/nächste + gleiche Kategorie
    nachbarn = [TRACKS[(i - 1) % len(TRACKS)], TRACKS[(i + 1) % len(TRACKS)]]
    gleich = [x for x in TRACKS if x is not t and x not in nachbarn and (x['typ'][0] == t['typ'][0] or x['diff'] == t['diff'])][:2]
    weitere = ''.join(
        f'<li><a href="{strecke_pfad(x, lang)}">{img(x, lang=lang)}<div><h3>{e(x["name"])}</h3>{diff_tag(x, lang)}'
        f'<p>{e(t_kurz(x, lang))}</p></div></a></li>' for x in nachbarn + gleich)
    play = (f'<span class="wege"><a class="los klein-los" href="{play_link(t, lang)}" rel="noopener">{e(s["play"])}</a>'
            f'<small class="hier-info" style="margin-top:0">{e(s["play_info"].format(name=t["name"]))}</small></span>')
    body = f"""{nav(lang, pfad)}
<main id="inhalt">
<section class="seitenkopf"><div class="wrap">
  <p class="klein" style="margin:0 0 10px"><a href="{PFAD[lang]['tracks']}">{e(s['zurueck'])}</a></p>
  <h1 style="margin-bottom:12px">{e(t['name'])}</h1>
  <p style="margin:0 0 18px">{diff_tag(t, lang)}</p>
  <div class="strecke" style="border-top:0;padding-top:0">
    {img(t, breit=True, lazy=False, lang=lang)}
    <div><p class="lead" style="margin:0 0 18px">{e(t_lang(t, lang))}</p>{play}</div>
  </div>
</div></section>
<section style="padding-top:8px"><div class="wrap text">
  <h2>{e(s['h_info'])}</h2>
  <div class="tabelle"><table>{tab}</table></div>
  <h2>{e(s['h_tipps'])}</h2>
  <ul>{tipps}</ul>
  <p>{tx(lang, 'tracks_more')}{(' ' + extra) if extra else ''}</p>
</div></section>
<section class="dunkel"><div class="wrap">
  <h2>{e(s['h_weitere'])}</h2>
  <ul class="strecken">{weitere}</ul>
  <a class="mehr" href="{PFAD[lang]['tracks']}">{e(tx(lang, 'more_tracks'))}</a>
</div></section>
<section><div class="wrap">{ride(lang)}</div></section>
</main>"""
    seite_ld = {'@type': 'WebPage', '@id': SITE + pfad, 'url': SITE + pfad, 'name': titel, 'inLanguage': HL[lang],
                'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': SITE + '/#game'},
                'primaryImageOfPage': {'@type': 'ImageObject', 'url': SITE + bild_url(t), 'width': 960, 'height': 540,
                                       'caption': bild_alt(t, lang)}}
    ld = graph(seite_ld, breadcrumb3(lang, s['crumb'], PFAD[lang]['tracks'], t['name'], pfad))
    return seite(lang, pfad, titel, desc, body, ld, og_bild=(bild_url(t), 960, 540, bild_alt(t, lang)))


# ── Themenseiten (SEO 02.12.2026): Dirt Bike Game, Supercross Game, Motorrad-Spiel, Motocross-Spiel ───
def themenseite(k):
    pfad, lang, th = THEMEN_PFAD[k], THEMEN_LANG[k], THEMEN[k]
    by_id = {t['id']: t for t in TRACKS}
    links = {f't_{t["id"]}': strecke_pfad(t, lang) for t in TRACKS}
    c = dict(ctx(lang), **links)
    bilder = ''.join(
        f'<li><a href="{strecke_pfad(by_id[i], lang)}">{img(by_id[i], lang=lang)}<div><h3>{e(by_id[i]["name"])}</h3>'
        f'{diff_tag(by_id[i], lang)}</div></a></li>' for i in th['bilder'])
    faq = [(q, a.format(**c)) for q, a in th['faq']]
    faq_html = ''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q, a in faq)
    h_faq = TX[lang]['h_faq']
    body = f"""{nav(lang, pfad)}
<main id="inhalt">
<section class="seitenkopf"><div class="wrap text">
  <h1>{th['h1']}</h1>
  <p class="lead">{e(th['lead'].format(**c))}</p>
  {ride(lang)}
</div></section>
<section style="padding-top:8px"><div class="wrap">
  <h2 style="font-size:clamp(28px,5vw,40px);margin:0 0 18px">{tx(lang, 'h_tracks')}</h2>
  <ul class="strecken">{bilder}</ul>
</div></section>
<section style="padding-top:0"><div class="wrap text">
{th['html'].format(**c)}
</div></section>
<section class="dunkel" id="faq"><div class="wrap faq">
  <h2>{h_faq}</h2>
  {faq_html}
  <p style="margin-top:28px">{ride(lang)}</p>
</div></section>
</main>"""
    faq_ld = {'@type': 'FAQPage', '@id': SITE + pfad + '#faq', 'inLanguage': HL[lang],
              'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}
    seite_ld = {'@type': 'WebPage', '@id': SITE + pfad, 'url': SITE + pfad, 'name': th['titel'], 'inLanguage': HL[lang],
                'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': SITE + '/#game'}}
    ld = graph(seite_ld, faq_ld, breadcrumb(lang, pfad, th['crumb']))
    erstes = by_id[th['bilder'][0]]
    return seite(lang, pfad, th['titel'], th['desc'].format(**c), body, ld, og_bild=(bild_url(erstes), 960, 540, bild_alt(erstes, lang)))


# ── Presse (nur EN/DE) ─────────────────────────────────────────────────────────────────────────────
ZIP = '/presse/mx-royale-press-kit.zip'


def faktenblatt_txt():
    c = ctx('en')
    zeilen = ['MX Royale – fact sheet', f'Last updated: {STAND}', '']
    zeilen += [f'{k}: {v.format(**c)}' for k, v in TX['en']['about_rows']]
    zeilen += ['', 'Short description (100 words):', PRESSE['en']['texte'][1][1].format(**c), '',
               'Website: https://mxroyale.com/  ·  Press: https://mxroyale.com/press/  ·  Contact: press@mxroyale.com', '']
    return '\n'.join(zeilen)


def baue_zip():
    """Pressepaket als ZIP mit festen Zeitstempeln (gleicher Inhalt → gleiche Datei, kein Git-Rauschen)."""
    import zipfile
    ziel = os.path.join(ROOT, ZIP.lstrip('/'))
    dateien = [('mx-royale-logo-1080.png', 'presse/mxroyale_logo_1080.png'), ('mx-royale-key-art-1920.jpg', 'presse/mxroyale_key_art_1920.jpg')]
    dateien += [(n, 'presse/' + n) for _, n, _, _ in PRESSE_SHOTS]
    with zipfile.ZipFile(ziel + '.tmp', 'w', zipfile.ZIP_DEFLATED) as z:
        for name, rel in dateien:
            zi = zipfile.ZipInfo('mx-royale-press-kit/' + name, date_time=(2026, 11, 27, 0, 0, 0))
            z.writestr(zi, open(os.path.join(ROOT, rel), 'rb').read(), compress_type=zipfile.ZIP_STORED)
        zi = zipfile.ZipInfo('mx-royale-press-kit/factsheet.txt', date_time=(2026, 11, 27, 0, 0, 0))
        z.writestr(zi, faktenblatt_txt().encode('utf-8'), compress_type=zipfile.ZIP_DEFLATED)
    os.replace(ziel + '.tmp', ziel)
    return ziel


def pressseite(lang):
    pfad = PFAD[lang]['press']
    t, c = PRESSE[lang], ctx(lang)
    tab = ''.join(f'<tr><th scope="row">{e(k)}</th><td>{e(v.format(**c))}</td></tr>' for k, v in TX[lang]['about_rows'])
    texte = ''.join(f'<div class="box"><b>{e(k)}</b>{e(v.format(**c))}</div>' for k, v in t['texte'])
    mb = os.path.getsize(os.path.join(ROOT, ZIP.lstrip('/'))) / 1e6
    dl = ''.join(f'<a href="/presse/{f}" download><img src="/presse/{f}" alt="{e(n)}" loading="lazy" width="480" height="270" style="object-fit:contain;aspect-ratio:16/9;background:#000">{e(n)}</a>' for f, n in t['dl'])
    shots = ''.join(
        f'<a href="/presse/{n}" download><img src="/presse/vorschau/{n.replace(".jpg", "-480.webp")}" width="480" height="270" alt="{e(en_ if lang == "en" else de_)} – MX Royale" loading="lazy">{e(en_ if lang == "en" else de_)}</a>'
        for _, n, en_, de_ in PRESSE_SHOTS)
    body = f"""{nav(lang, pfad)}
<main id="inhalt">
<section class="seitenkopf"><div class="wrap text">
  <h1>{t['h1']}</h1>
  <p class="lead">{e(t['intro'])}</p>
  <h2>{e(t['h_fakten'])}</h2>
  <div class="tabelle"><table>{tab}</table></div>
  <h2>{e(t['h_texte'])}</h2>
  {texte}
  <h2>{e(t['h_dl'])}</h2>
  <p><a href="{ZIP}" download>{e(t['zip'])} · {mb:.1f} MB</a></p>
  <div class="dl">{dl}</div>
  <h3 style="margin-top:28px">{e(t['shots'])}</h3>
  <div class="dl">{shots}</div>
  <p>{e(t['clips'])}</p>
  <h2>{e(t['h_kontakt'])}</h2>
  <p>{t['kontakt']}</p>
</div></section>
</main>"""
    ld = graph(breadcrumb(lang, pfad, t['crumb']))
    return seite(lang, pfad, t['titel'], t['desc'], body, ld, og_bild=('/presse/mxroyale_key_art_1920.jpg', 1920, 1080, 'MX Royale key art'))


# ── Neuigkeiten + Atom-Feed (nur EN/DE) ────────────────────────────────────────────────────────────
def feed_url(lang):
    return NEWS_PFAD[lang] + 'feed.xml'


def newsseite(lang):
    pfad, t = NEWS_PFAD[lang], NEWS_TX[lang]
    eintraege = ''.join(
        f'<article id="{n["id"]}" style="margin:0 0 36px"><p class="klein" style="margin:0"><time datetime="{n["datum"]}">{n["datum"]}</time></p>'
        f'<h2 style="font-size:clamp(26px,4.5vw,36px);margin:6px 0 10px">{e(n[lang][0])}</h2><p>{e(n[lang][1])}</p></article>'
        for n in NEWS)
    body = f"""{nav(lang, pfad)}
<main id="inhalt">
<section class="seitenkopf"><div class="wrap text">
  <h1>{t['h1']}</h1>
  <p class="klein"><a href="{feed_url(lang)}">{e(t['feed'])}</a></p>
  {eintraege}
  {ride(lang)}
</div></section>
</main>"""
    blog = {'@type': 'Blog', '@id': SITE + pfad, 'url': SITE + pfad, 'name': t['titel'], 'inLanguage': HL[lang],
            'publisher': {'@id': SITE + '/#org'}, 'about': {'@id': SITE + '/#game'},
            'blogPost': [{'@type': 'BlogPosting', 'headline': n[lang][0], 'datePublished': n['datum'], 'url': SITE + pfad + '#' + n['id'],
                          'author': {'@id': SITE + '/#org'}} for n in NEWS]}
    feed = f'<link rel="alternate" type="application/atom+xml" title="{e(t["titel"])}" href="{SITE}{feed_url(lang)}">\n'
    return seite(lang, pfad, t['titel'], t['desc'], body, graph(blog, breadcrumb(lang, pfad, t['crumb'])), head_extra=feed)


def atom(lang):
    from xml.sax.saxutils import escape as x
    pfad, t = NEWS_PFAD[lang], NEWS_TX[lang]
    z = ['<?xml version="1.0" encoding="utf-8"?>', f'<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{HL[lang]}">',
         f'  <title>{x(t["titel"])}</title>', f'  <id>{SITE}{pfad}</id>', f'  <link href="{SITE}{pfad}"/>',
         f'  <link rel="self" href="{SITE}{feed_url(lang)}"/>', f'  <updated>{NEWS[0]["datum"]}T12:00:00Z</updated>',
         '  <author><name>MX Royale</name><email>info@mxroyale.com</email></author>']
    for n in NEWS:
        z += ['  <entry>', f'    <title>{x(n[lang][0])}</title>', f'    <id>{SITE}{pfad}#{n["id"]}</id>',
              f'    <link href="{SITE}{pfad}#{n["id"]}"/>', f'    <updated>{n["datum"]}T12:00:00Z</updated>',
              f'    <summary>{x(n[lang][1])}</summary>', '  </entry>']
    z.append('</feed>\n')
    return '\n'.join(z)


# ── Textdateien ────────────────────────────────────────────────────────────────────────────────────
def bilder_fuer(p):
    """Bilder einer Seite für die Bilder-Sitemap."""
    if p in [PFAD[l]['home'] for l in SPRACHEN]:
        return ['/img/hero-beach-jump-1600.webp', '/img/og.jpg'] + [bild_url(t) for t in TRACKS]
    if p in ('/press/', '/presse/'):
        return ['/presse/mxroyale_key_art_1920.jpg'] + ['/presse/' + n for _, n, _, _ in PRESSE_SHOTS]
    if p in [PFAD[l]['tracks'] for l in SPRACHEN]:
        return [bild_url(t) for t in TRACKS]
    for t in TRACKS:
        if p in [strecke_pfad(t, l) for l in STRECKE_BASIS]:
            return [bild_url(t)]
    for k, q in THEMEN_PFAD.items():
        if p == q:
            return [bild_url(t) for t in TRACKS if t['id'] in THEMEN[k]['bilder']]
    return []


def sitemap(lastmod):
    z = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" '
         'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for g in GRUPPEN:
        for p in g.values():
            z.append(f'  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{lastmod[p]}</lastmod>\n    <priority>{prio(p)}</priority>')
            for l, q in g.items():
                z.append(f'    <xhtml:link rel="alternate" hreflang="{HL[l]}" href="{SITE}{q}"/>')
            if 'en' in g:
                z.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{g["en"]}"/>')
            for b in bilder_fuer(p):
                z.append(f'    <image:image><image:loc>{SITE}{b}</image:loc></image:image>')
            z.append('  </url>')
    z.append('</urlset>\n')
    return '\n'.join(z)


ROBOTS_BOTS = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'PerplexityBot', 'Perplexity-User', 'ClaudeBot', 'Claude-SearchBot',
               'Claude-User', 'Google-Extended', 'Googlebot', 'Bingbot', 'Applebot', 'Applebot-Extended', 'CCBot', 'DuckAssistBot']


def robots():
    z = ['# mxroyale.com – Suchmaschinen und KI-Assistenten sind ausdrücklich willkommen.', '']
    for b in ROBOTS_BOTS:
        z += [f'User-agent: {b}', 'Allow: /', '']
    z += ['User-agent: *', 'Allow: /', '', f'Sitemap: {SITE}/sitemap.xml', '']
    return '\n'.join(z)


def llms(voll):
    fakten = f"""- Price: free, no in-game purchases. No ads on mxroyale.com (the CrazyGames version shows ads between races; the team receives a share).
- Platform: web browser (Chrome, Edge, Firefox, Safari) on PC, Mac, phones and tablets. No download, no install.
- Controls: keyboard (remappable), touch controls in landscape with optional tilt steering, gamepad.
- Modes: race vs. up to 11 AI riders, time trial with ghost and medal times, Daily Challenge with day streak, Championship (4 races), freeride, trick school, public online races (real players from mxroyale.com, CrazyGames and itch together; bots marked BOT fill empty spots), races with friends via a 5-character room code.
- Social (free account): friend list with friend code and chat, clubs with a [TAG] and club chat; chat is filtered, players can be reported and blocked. One shared leaderboard per track for website, CrazyGames and itch.
- Tracks: {N_RACE} race tracks + {N_FREE} freeride maps, including 2 supercross tracks.
- Tricks: whips, scrubs, backflips, Superman, Nac-Nac, Can-Can, heel clicker, seat grab, cliffhanger.
- Bikes: 450 four-stroke, 250 two-stroke, electric.
- Languages: English, German, Spanish, French, Brazilian Portuguese.
- Account: optional; guests can ride every mode, including public races. Friends and clubs need an account.
- Status: open beta since {BETA}.
- Developer: three students from Austria (independent project).
- Play: on CrazyGames {CG} or directly at {PLAY}
- Social: TikTok, Instagram and YouTube as @mxroyalegame."""
    weitere = '\n'.join(
        f'- [{TX[l]["lang_name"]} – {TX[l]["home"]}]({SITE}{PFAD[l]["home"]}), [{TX[l]["nav_tracks"]}]({SITE}{PFAD[l]["tracks"]}), '
        f'[{TX[l]["nav_how"]}]({SITE}{PFAD[l]["how"]}), [{TX[l]["nav_about"]}]({SITE}{PFAD[l]["about"]})'
        + (f', [Presse]({SITE}/presse/)' if l == 'de' else '')
        for l in SPRACHEN if l != 'en')
    seiten = f"""## Pages

- [Home (English)]({SITE}/): overview, track list and FAQ
- [Motocross game online]({SITE}/motocross-game-online/): free, no download, public races, friends and clubs
- [Tracks]({SITE}/tracks/): all tracks with descriptions
- [How to play]({SITE}/how-to-play/): controls for keyboard, phone and controller; whips, scrubs, pop, gate start
- [Fact sheet]({SITE}/about/): answer-first summary and feature table
- [Press & creators]({SITE}/press/): press kit, logo, key art, screenshots
- [News]({SITE}/news/): dated updates (Atom feed: {SITE}/news/feed.xml)
{weitere}

## Optional

- [Privacy]({SITE}/privacy/): no cross-site tracking, no third-party analytics (only anonymous game statistics without IDs), no ads on mxroyale.com
- [Legal notice]({SITE}/legal/)
- [Full text for language models]({SITE}/llms-full.txt)
"""
    kopf = f"""# MX Royale

> MX Royale is a free motocross racing game that runs in the web browser. No download and no account are needed; it works on PC, Mac, phones and tablets with keyboard, touch controls or a gamepad. It has {N_RACE} race tracks (including supercross), {N_FREE} freeride maps, whips, scrubs and flips, races against AI, time trial with ghosts, public online races with real players and races with friends.

Also known as: MXRoyale

Last updated: {STAND}

## Facts

{fakten}

"""
    if not voll:
        return kopf + seiten
    strecken = '\n'.join(f'- **{t["name"]}** ({DIFF[t["diff"]][0]}, {t["typ"][0]}): {t["en"]}' for t in TRACKS)
    faq = '\n\n'.join(f'### {q}\n\n{a}' for q, a in faq_liste('en'))
    steuerung = """### Keyboard

W/S throttle/brake · A/D steer (in the air: whip) · ←/→ lean the bike (scrub, lay it flat) · ↑/↓ weight forward/back · Space crouch/pop · Shift rear brake · R respawn · C camera · Q look back · G ghost · Esc pause. All riding keys can be remapped.

### Phone (landscape)

Left thumb: a stick appears where you touch (steer, weight). Right thumb: hold GAS, brake to its left; drag left/right on the throttle to lean (scrub), drag down and release at the lip to pop. Optional tilt steering in Settings.

### Gamepad

RT throttle, LT brake (analog) · left stick steer/whip · right stick weight and lean · A crouch/pop · X rear brake · Y respawn · Start pause · freeride tricks: hold LB or RB + left stick.

### Whip, scrub, gate start

Whip: steer in just before the lip, hold in the air, let go about half a second before landing. Scrub: lay the bike down on the ramp face and stand it up before the end of the lip. Gate start: hold throttle and brake from the "5" board, release the brake when the gate drops."""
    return (kopf + f"## Tracks\n\n{strecken}\n\n## Controls\n\n{steuerung}\n\n## FAQ\n\n{faq}\n\n" + seiten)


# ── Echtes lastmod je Seite (SEO 02.12.2026) ───────────────────────────────────────────────────────
# Datum = letzte Änderung am INHALT (Titel, Description, <main>), nicht am Rahmen (Footer, Skripte). Merker: _werkzeug/lastmod.json
# {pfad: {"h": hash, "d": "YYYY-MM-DD"}}. Ohne Eintrag: alte Datei vergleichen → gleicher Inhalt = Git-Datum der Datei, sonst heute.
LASTMOD_JSON = os.path.join(ROOT, '_werkzeug', 'lastmod.json')


def kern_hash(text):
    import hashlib
    teile = re.findall(r'<title>.*?</title>|<meta name="description"[^>]*>|<main.*?</main>', text.replace('\r\n', '\n'), re.S)
    return hashlib.sha1('\n'.join(teile).encode('utf-8')).hexdigest()[:16]


def git_datum(rel):
    import subprocess
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', rel], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError) as err:
        print('git-Datum fehlt für', rel, err)
        out = ''
    return out or None


def datei_von(pfad):
    return os.path.join(ROOT, pfad.lstrip('/'), 'index.html')


def lastmod_berechnen(seiten, alt):
    import datetime
    heute = datetime.date.today().isoformat()
    try:
        merker = json.load(open(LASTMOD_JSON, encoding='utf-8'))
    except FileNotFoundError:
        merker = {}
    neu, lastmod = {}, {}
    for g in GRUPPEN:
        for p in g.values():
            if p not in seiten:  # von Hand gepflegt (Impressum, Datenschutz …): Git-Datum der Datei
                lastmod[p] = git_datum(os.path.relpath(datei_von(p), ROOT).replace(os.sep, '/')) or STAND
                continue
            h = kern_hash(seiten[p])
            m = merker.get(p)
            if m and m['h'] == h:
                d = m['d']
            elif m:
                d = heute
            elif alt.get(p) and kern_hash(alt[p]) == h:
                d = git_datum(os.path.relpath(datei_von(p), ROOT).replace(os.sep, '/')) or heute
            else:
                d = heute
            neu[p] = {'h': h, 'd': d}
            lastmod[p] = d
    tmp = LASTMOD_JSON + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(neu, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    os.replace(tmp, LASTMOD_JSON)
    return lastmod


# ── Schreiben (atomar) + Selbstprüfung ─────────────────────────────────────────────────────────────
def schreibe(rel, inhalt):
    ziel = os.path.join(ROOT, rel.lstrip('/'))
    if ziel.endswith(os.sep) or rel.endswith('/'):
        ziel = os.path.join(ziel, 'index.html')
    os.makedirs(os.path.dirname(ziel), exist_ok=True)
    tmp = ziel + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write(inhalt)
    os.replace(tmp, ziel)
    return ziel


def pruefe_ld(text, rel):
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        d = json.loads(block)
        assert d['@context'] == 'https://schema.org', rel
        for item in d['@graph']:
            assert '@type' in item, rel


def pruefe_hreflang(seiten):
    """Jede gebaute Seite: canonical = eigene URL, hreflang-Satz = Gruppe, und jede Zielseite verweist zurück."""
    alle = {}
    for pfad, text in seiten.items():
        canon = re.search(r'<link rel="canonical" href="([^"]+)">', text).group(1)
        assert canon == SITE + pfad, (pfad, canon)
        alle[pfad] = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="https://mxroyale\.com([^"]+)">', text))
    for pfad, alts in alle.items():
        assert alts.get('x-default') == gruppe(pfad).get('en'), pfad
        for hl, ziel in alts.items():
            if hl != 'x-default' and ziel in alle:
                assert alle[ziel] == alts, (pfad, ziel)
        assert re.search(r'[{}]', re.sub(r'<style>.*?</style>|<script.*?</script>', '', seiten[pfad], flags=re.S)) is None, ('Platzhalter übrig', pfad)


def main():
    gebaut, seiten = [], {}
    alt = {}
    for g in GRUPPEN:
        for p in g.values():
            try:
                alt[p] = open(datei_von(p), encoding='utf-8').read()
            except FileNotFoundError:
                pass
    for lang in STRECKE_BASIS:  # SEO 02.12.: Streckenseiten
        for t in TRACKS:
            pfad = strecke_pfad(t, lang)
            txt = streckenseite_einzeln(t, lang)
            pruefe_ld(txt, pfad)
            seiten[pfad] = txt
            gebaut.append(schreibe(pfad, txt))
    for k, pfad in THEMEN_PFAD.items():  # SEO 02.12.: Themenseiten
        txt = themenseite(k)
        pruefe_ld(txt, pfad)
        seiten[pfad] = txt
        gebaut.append(schreibe(pfad, txt))
    for lang in SPRACHEN:
        p = PFAD[lang]
        for pfad, fn in ((p['home'], startseite), (p['tracks'], streckenseite), (p['how'], anleitung), (p['about'], ueber)):
            txt = fn(lang)
            pruefe_ld(txt, pfad)
            seiten[pfad] = txt
            gebaut.append(schreibe(pfad, txt))
    baue_zip()
    for lang in ('en', 'de'):
        txt = pressseite(lang)
        pruefe_ld(txt, PFAD[lang]['press'])
        seiten[PFAD[lang]['press']] = txt
        gebaut.append(schreibe(PFAD[lang]['press'], txt))
    for lang in ('en', 'de'):
        txt = newsseite(lang)
        pruefe_ld(txt, NEWS_PFAD[lang])
        seiten[NEWS_PFAD[lang]] = txt
        gebaut.append(schreibe(NEWS_PFAD[lang], txt))
        gebaut.append(schreibe(feed_url(lang), atom(lang)))
        import xml.dom.minidom
        xml.dom.minidom.parse(os.path.join(ROOT, feed_url(lang).lstrip('/')))
    pruefe_hreflang(seiten)
    for code, name in KURZLINKS.items():  # SOCIAL-LINKS: nicht in die Sitemap (noindex)
        gebaut.append(schreibe(f'/{code}/', kurzlink_seite(code, name)))
    gebaut.append(schreibe('/team/', team_seite()))
    gebaut.append(schreibe('sitemap.xml', sitemap(lastmod_berechnen(seiten, alt))))
    gebaut.append(schreibe('robots.txt', robots()))
    gebaut.append(schreibe('llms.txt', llms(False)))
    gebaut.append(schreibe('llms-full.txt', llms(True)))
    import xml.dom.minidom
    xml.dom.minidom.parse(os.path.join(ROOT, 'sitemap.xml'))
    for g in gebaut:
        print('ok', os.path.relpath(g, ROOT))


if __name__ == '__main__':
    sys.exit(main())
