# -*- coding: utf-8 -*-
"""
SEO-Ausbau (02.12.2026): Texte für die Streckenseiten (/tracks/<slug>/, /de/strecken/<slug>/) und die Themenseiten
(/dirt-bike-game/, /supercross-game/, /de/motorrad-spiel/, /de/motocross-spiel/) – von build.py gelesen.
Tipps beruhen auf der Steuerung aus der Anleitung (Pop, Scrub, Whip, Gewicht, Gatterstart) und den Strecken-Merkmalen in
build.py/TRACKS. Nichts erfinden, was das Spiel nicht hat.
"""

# Pfade der neuen Seiten
STRECKE_BASIS = {'en': '/tracks/', 'de': '/de/strecken/', 'es': '/es/pistas/', 'fr': '/fr/circuits/', 'pt': '/pt/pistas/'}  # ES/FR/PT seit 03.12.
THEMEN_PFAD = {'dirt': '/dirt-bike-game/', 'sx': '/supercross-game/', 'motorrad': '/de/motorrad-spiel/', 'mxde': '/de/motocross-spiel/'}
THEMEN_LANG = {'dirt': 'en', 'sx': 'en', 'motorrad': 'de', 'mxde': 'de'}

# Strecken-Seiten: Titel-Stichwort (EN, DE) und 3 Tipps je Sprache
STRECKE_KW = {
    'sunvale': ('Beginner Motocross Track', 'Einsteiger-Strecke'),
    'larkmeadow': ('Supercross Stadium Track', 'Supercross im Stadion'),
    'frostline': ('Snow Motocross Track', 'Motocross im Schnee'),
    'monsoon': ('Rice Terrace MX Track', 'Strecke über Reisterrassen'),
    'mirage-flats': ('Desert Jump Park', 'Wüsten-Sprungpark'),
    'herbst': ('Autumn Forest MX Track', 'Herbstwald-Strecke'),
    'rustleaf': ('Technical Forest Track', 'Technische Waldstrecke'),
    'neonharbor': ('Night Supercross Track', 'Supercross bei Nacht'),
    'pine-ridge': ('Forest Grand Prix Track', 'Wald-Grand-Prix'),
    'sandglass': ('Desert Canyon Grand Prix', 'Canyon-Grand-Prix'),
    'highcrest': ('Mountain Grand Prix', 'Berg-Grand-Prix'),
    'canopy': ('Rainforest MX Track', 'Regenwald-Strecke'),
    'tidewater': ('Beach Sand Track', 'Sandstrecke am Strand'),
    'ironcut': ('Quarry MX Track', 'Steinbruch-Strecke'),
    'saltpan': ('Salt Flat Grand Prix', 'Salzsee-Grand-Prix'),
    'freeride': ('Freeride Dirt Bike Map', 'Freeride-Map'),
    'arena': ('Freestyle Motocross Arena', 'Freestyle-Arena'),
}

TIPPS = {
    'sunvale': {
        'en': ['Learn the pop here: hold crouch on the face of the small tables and let go at the lip.',
               'Set the rider aids to Beginner or Normal for your first laps – the rider then pops off the jumps for you.',
               'Try your first whip on the small tables: steer in before the lip and let go about half a second before landing.'],
        'de': ['Lern hier den Pop: an der Rampe der kleinen Tables ducken und an der Kante loslassen.',
               'Stell die Fahrhilfen für die ersten Runden auf Einsteiger oder Normal – dann springt der Fahrer von selbst ab.',
               'Probier den ersten Whip an den kleinen Tables: vor der Kante einlenken und etwa eine halbe Sekunde vor der Landung loslassen.'],
    },
    'larkmeadow': {
        'en': ['Supercross is rhythm: in the rhythm lanes, do not overjump the first jump or the whole lane falls apart.',
               'In the whoops, keep your weight back and stay on the throttle instead of braking.',
               'The finish triple needs a clean exit from the last turn – carry speed and pop at the lip.'],
        'de': ['Supercross ist Rhythmus: Spring in den Rhythmus-Reihen den ersten Sprung nicht zu weit, sonst passt die ganze Reihe nicht.',
               'In den Whoops das Gewicht nach hinten und am Gas bleiben, statt zu bremsen.',
               'Für das Triple über die Ziellinie brauchst du einen sauberen Ausgang aus der letzten Kurve – Tempo mitnehmen und an der Kante poppen.'],
    },
    'frostline': {
        'en': ['The Frozen Creek Gap needs commitment: hit it with speed and pop at the lip.',
               'Scrub the snow rollers to stay low and keep your speed.',
               'Land the big jump into the finish straight on the downslope – that speed carries you to the line.'],
        'de': ['Der Frozen Creek Gap braucht Mut: mit Tempo anfahren und an der Kante poppen.',
               'Scrub die Schneewellen, dann bleibst du flach und behältst dein Tempo.',
               'Lande den großen Sprung auf die Zielgerade im Gefälle – das Tempo trägt dich bis über die Linie.'],
    },
    'monsoon': {
        'en': ['On the terrace chain, aim for the downslope of each terrace instead of jumping as far as possible.',
               'Brake a little earlier before the turns and roll out on the throttle – flow is faster than force here.',
               'A good track for time trial: your ghost shows exactly where a smoother line gains time.'],
        'de': ['Zieh bei der Terrassen-Kette auf das Gefälle jeder Terrasse, statt so weit wie möglich zu springen.',
               'Brems vor den Kurven etwas früher und roll mit Gas heraus – hier ist Flow schneller als Gewalt.',
               'Gute Strecke fürs Zeitfahren: Dein Geist zeigt genau, wo eine sauberere Linie Zeit bringt.'],
    },
    'mirage-flats': {
        'en': ['Hit the Rail Gap at full speed and pop – coming up short is the main risk.',
               'On the washboard, keep your weight back and stay on the throttle.',
               'Stop whipping about half a second before touching down so the bike lands straight.'],
        'de': ['Fahr den Rail Gap mit Vollgas an und poppe – zu kurz springen ist hier das größte Risiko.',
               'Im Waschbrett das Gewicht nach hinten und am Gas bleiben.',
               'Hör etwa eine halbe Sekunde vor der Landung auf zu whippen, dann landet das Bike gerade.'],
    },
    'herbst': {
        'en': ['The big step-up on the climb needs speed: get on the throttle early and pop at the lip.',
               'On the big step-down, do not pop – let the bike float and land on the downslope into the valley.',
               'The evening light is low: if you lose the line, switch cameras with C (or the camera button on the phone).'],
        'de': ['Der große Step-up bergauf braucht Tempo: früh aufs Gas und an der Kante poppen.',
               'Beim großen Step-down nicht poppen – lass das Bike fliegen und lande im Gefälle ins Tal.',
               'Das Abendlicht ist flach: Wenn du die Linie verlierst, wechsle mit C (am Handy mit dem Kamera-Knopf) die Kamera.'],
    },
    'rustleaf': {
        'en': ['Precision beats speed: brake before the turns, not in them.',
               'Over the roots and through the muddy hollow, keep your weight back.',
               'Learn the line with the chase camera first; the twisting track is easier to read from behind the bike.'],
        'de': ['Genauigkeit schlägt Tempo: vor den Kurven bremsen, nicht in ihnen.',
               'Über die Wurzeln und durch die Matsch-Senke das Gewicht nach hinten.',
               'Lern die Linie zuerst mit der Verfolger-Kamera; die kurvige Strecke liest sich von hinten leichter.'],
    },
    'neonharbor': {
        'en': ['Scrub the container table – staying low gets you back on the ground and on the throttle sooner.',
               'The crane turn is tight: brake early and take the inside line.',
               'Dock whoops: weight back and throttle on, then set up for the Harbor Triple.'],
        'de': ['Scrub den Container-Table – flach bleiben heißt früher wieder am Boden und am Gas.',
               'Die Kran-Kehre ist eng: früh bremsen und innen fahren.',
               'Dock-Whoops: Gewicht nach hinten, am Gas bleiben, dann sauber fürs Harbor Triple ausrichten.'],
    },
    'pine-ridge': {
        'en': ['Long laps reward consistency: a crash costs more than a slightly slower line.',
               'Up Horsepower Hill, stay on the throttle and move your weight forward so the front wheel stays down.',
               'Pop the Stump Double and the Ridge Double at the lip and keep the bike straight on the ridge.'],
        'de': ['Lange Runden belohnen Beständigkeit: Ein Sturz kostet mehr als eine etwas langsamere Linie.',
               'Den Horsepower Hill hinauf am Gas bleiben und das Gewicht nach vorn, damit das Vorderrad unten bleibt.',
               'Stump Double und Ridge Double an der Kante poppen und das Bike am Kamm gerade halten.'],
    },
    'sandglass': {
        'en': ['On the rock steps and the cliff drop, do not pop – keep your weight back and land on the downslope.',
               'The slot canyon is narrow: brake before you enter, not inside.',
               'The Road Gap over the highway needs full speed – do not lift off the throttle on the run-up.'],
        'de': ['An den Felsstufen und beim Klippen-Drop nicht poppen – Gewicht nach hinten und im Gefälle landen.',
               'Der Slot-Canyon ist eng: vor der Einfahrt bremsen, nicht drinnen.',
               'Der Road Gap über den Highway braucht Vollgas – beim Anlauf nicht vom Gas gehen.'],
    },
    'highcrest': {
        'en': ['The fastest outdoor track: scrub the jumps to stay low and carry speed.',
               'On the switchbacks to the summit, brake early and take the tight inside line.',
               'Through the rock gate and past the waterfall on the way down, keep your weight back and the bike straight.'],
        'de': ['Die schnellste Outdoor-Strecke: Scrub die Sprünge, bleib flach und nimm das Tempo mit.',
               'In den Serpentinen zum Gipfel früh bremsen und eng innen fahren.',
               'Bergab durchs Felstor und am Wasserfall vorbei: Gewicht nach hinten, Bike gerade halten.'],
    },
    'canopy': {
        'en': ['The canyon gap needs full speed and a pop – check your exit from the turn before it.',
               'Cross the suspension bridge in a straight line without steering.',
               'On the dragon’s back, small controlled hops work best – too much pop throws you off the line.'],
        'de': ['Der Schlucht-Gap braucht Vollgas und Pop – achte auf den Ausgang aus der Kurve davor.',
               'Über die Hängebrücke gerade fahren, ohne zu lenken.',
               'Auf dem Dragon’s Back gehen kleine, kontrollierte Sprünge am besten – zu viel Pop wirft dich aus der Linie.'],
    },
    'tidewater': {
        'en': ['In the soft sand, momentum is everything: stay on the throttle and avoid hard braking.',
               'Pop the tidal creek gap at the lip so you do not land in the water.',
               'Line up early for the shipwreck – the line through it is narrow.'],
        'de': ['Im weichen Sand ist Schwung alles: am Gas bleiben und nicht hart bremsen.',
               'Den Priel-Gap an der Kante poppen, damit du nicht im Wasser landest.',
               'Richte dich früh fürs Schiffswrack aus – die Linie hindurch ist schmal.'],
    },
    'ironcut': {
        'en': ['A short lap means the start counts: from the “5” board, hold throttle and brake together and release the brake when the gate drops.',
               'Up the switchbacks, brake early and stay on the inside of each terrace.',
               'On the steep drop back into the pit, do not pop – land on the downslope.'],
        'de': ['Bei einer kurzen Runde zählt der Start: ab der „5“-Tafel Gas und Bremse halten, Bremse loslassen, wenn das Gatter fällt.',
               'In den Serpentinen früh bremsen und auf jeder Terrasse innen bleiben.',
               'Beim steilen Drop zurück in die Grube nicht poppen – im Gefälle landen.'],
    },
    'saltpan': {
        'en': ['Long straights: scrub every jump and stay low to keep top speed.',
               'The Salt Crust Triple needs full speed and a pop at the lip.',
               'The track is wide – pick your line early and stick to it instead of weaving.'],
        'de': ['Lange Geraden: jeden Sprung scrubben und flach bleiben, dann hältst du das Höchsttempo.',
               'Das Salt Crust Triple braucht Vollgas und Pop an der Kante.',
               'Die Strecke ist breit – such dir früh deine Linie und bleib dabei, statt hin und her zu fahren.'],
    },
    'freeride': {
        'en': ['Learn the tricks in the trick school first, then try them here without a timer.',
               'Tricks in the air: hold LB or RB on a controller and use the left stick; on the keyboard, Space plus the arrow keys.',
               'Use the foam pit for your first backflips – a failed try costs nothing.'],
        'de': ['Lern die Tricks zuerst in der Trick-Schule und probier sie dann hier ohne Uhr.',
               'Tricks in der Luft: am Controller LB oder RB halten und den linken Stick nutzen; an der Tastatur Leertaste plus Pfeiltasten.',
               'Nimm für die ersten Backflips die Foam-Pit – ein missglückter Versuch kostet nichts.'],
    },
    'arena': {
        'en': ['Each ramp has its job: the whip kickers for whips, the flip ramp for backflips, the big ramp for big air.',
               'Let go of a trick early enough to land with the bike straight.',
               'Combine tricks once the single ones work: Nac-Nac, Can-Can and Superman are all in the trick school.'],
        'de': ['Jede Rampe hat ihren Zweck: Kicker für Whips, die Flip-Rampe für Backflips, die große Rampe für Big Air.',
               'Lass den Trick rechtzeitig los, damit das Bike gerade landet.',
               'Wenn die einzelnen Tricks sitzen, kombinier sie: Nac-Nac, Can-Can und Superman gibt es alle in der Trick-Schule.'],
    },
}

STRECKE_TX = {
    'en': dict(h_info='Track facts', h_tipps='Tips for this track', h_weitere='More tracks', zurueck='← All tracks',
               play='Play this track', play_info='Opens MX Royale with {name} selected – free, in your browser.',
               typ='Type', diff='Difficulty', laenge='Lap length', feld='Race field', modi='Modes',
               feld_n='{n} riders (you + AI)', modi_rennen='Race vs. AI, time trial with ghost and medals, public online races and races with friends',
               modi_free='Free riding and tricks – no laps, no timer, no opponents', km='{km} km',
               intro_sx='Like this one? Read more about the <a href="/supercross-game/">supercross game</a> in MX Royale.',
               intro_free='More about riding without a timer: the <a href="/dirt-bike-game/">dirt bike game</a> page.',
               crumb='Tracks', suffix=' Ride it free in your browser.', vorher='Previous', nachher='Next'),
    'de': dict(h_info='Fakten zur Strecke', h_tipps='Tipps für diese Strecke', h_weitere='Weitere Strecken', zurueck='← Alle Strecken',
               play='Diese Strecke spielen', play_info='Öffnet MX Royale mit {name} – kostenlos im Browser.',
               typ='Typ', diff='Schwierigkeit', laenge='Rundenlänge', feld='Starterfeld', modi='Modi',
               feld_n='{n} Fahrer (du + KI)', modi_rennen='Rennen gegen KI, Zeitfahren mit Geist und Medaillen, Public-Rennen online und Rennen mit Freunden',
               modi_free='Freies Fahren und Tricks – ohne Runden, Uhr und Gegner', km='{km} km',
               intro_sx='Mehr über Motocross und Supercross im Browser: das <a href="/de/motocross-spiel/">Motocross-Spiel</a> MX Royale.',
               intro_free='Ohne Download am Handy oder PC fahren: mehr zum <a href="/de/motorrad-spiel/">Motorrad-Spiel</a>.',
               crumb='Strecken', suffix=' Kostenlos im Browser fahren.', vorher='Vorherige', nachher='Nächste'),
}

# ── Themenseiten ───────────────────────────────────────────────────────────────────────────────────
# bilder = Strecken-ids für die Bildreihe; faq = (Frage, Antwort); html = Hauptteil ({ride} = Spielknopf, {nr}/{nf} Anzahl,
# Links auf Streckenseiten über {t_<id>} = Pfad der Streckenseite in der Sprache der Themenseite)
THEMEN = {
    'dirt': dict(
        titel='Dirt Bike Game – Free Online in Your Browser | MX Royale',
        desc='A free dirt bike game you play online: ride 450 and 250 bikes on {nr} tracks and 2 freeride maps, whip, scrub and flip. No download, phone or PC.',
        h1='Dirt bike <span>game</span> online', crumb='Dirt bike game', bilder=['freeride', 'mirage-flats', 'tidewater'],
        lead='MX Royale is a free dirt bike game that runs online in your browser. Pick a bike, pick a track or an open freeride map and ride – on a PC, a Mac, a phone or a tablet, with keyboard, touch or a controller. There is nothing to download and no account to create.',
        html="""
<h2>Three bikes, one throttle hand</h2>
<p>You can ride a 450 four-stroke, a 250 two-stroke or an electric bike. Whichever you pick, you ride it the same way: throttle, brake, steering and your body weight decide how you get through jumps, ruts and berms.</p>
<h2>Freeride: no laps, no timer</h2>
<p>Not every ride has to be a race. <a href="{t_freeride}">Dust Devil Freeride</a> is an open desert map with jump lines, a step-up, a hip and a foam pit. <a href="{t_arena}">Midnight Arena</a> is a freestyle stadium at night with kickers for whips, a flip ramp, a big-air ramp and a quarterpipe. Both are made for messing around and learning tricks without anyone passing you.</p>
<h2>Tricks you can actually learn</h2>
<p>The dirt bike basics are the same as on a real bike: <b>pop</b> (crouch on the ramp, release at the lip), <b>scrub</b> (lay the bike down on the jump face to stay low) and <b>whip</b> (throw the bike sideways in the air and bring it back before landing). In freeride and the trick school you add backflips, Supermans, Nac-Nacs, heel clickers, Can-Cans, seat grabs and cliffhangers. The trick school explains every trick step by step and tells you what went wrong. The full controls are on the <a href="/how-to-play/">how to play</a> page.</p>
<h2>Where you ride</h2>
<p>There are {nr} race tracks: a beginner park on farmland (<a href="{t_sunvale}">Sunvale MX Park</a>), two supercross tracks, autumn forests, a desert jump park with a rail gap over freight wagons (<a href="{t_mirage-flats}">Mirage Flats</a>), red rock canyons, a ski slope in the snow, a rainforest, a quarry, a salt lake and a beach at low tide with a line straight through a shipwreck (<a href="{t_tidewater}">Tidewater Flats</a>). Every track has its own page with tips on the <a href="/tracks/">tracks overview</a>.</p>
<h2>Race when you want to</h2>
<p>When you are ready to race: line up at the gate against up to 11 AI riders, ride a four-race Championship, chase your own ghost in time trial or try the Daily Challenge. To race friends online, one player creates a room and shares a 5-character code. More on stadium racing is on the <a href="/supercross-game/">supercross game</a> page.</p>
<h2>On your phone</h2>
<p>Turn the phone to landscape. Your left thumb gets a stick wherever you touch the screen, your right thumb holds the throttle. Drag on the throttle to lean the bike and scrub, or switch on tilt steering in the settings. On a PC you can use a gamepad with analog throttle and brake on the triggers.</p>
""",
        faq=[('Is there a free dirt bike game I can play online?', 'Yes. MX Royale is a free dirt bike and motocross game that runs in the browser on PC, Mac, phones and tablets, with no download and no account.'),
             ('Which bikes can I ride in MX Royale?', 'MX Royale has a 450 four-stroke, a 250 two-stroke and an electric bike.'),
             ('Can I do tricks without racing?', 'Yes. The freeride map Dust Devil and the freestyle stadium Midnight Arena have no laps and no timer, and the trick school teaches backflips, whips and other tricks step by step.')],
    ),
    'sx': dict(
        titel='Supercross Game – Free Stadium Racing Online | MX Royale',
        desc='Play a free supercross game in your browser: night stadium tracks with rhythm lanes, whoops and triples, races vs. AI or friends online. No download.',
        h1='Supercross <span>game</span>', crumb='Supercross game', bilder=['larkmeadow', 'neonharbor', 'arena'],
        lead='Supercross is motocross squeezed into a stadium: short laps, tight turns and jumps packed so close together that rhythm matters more than top speed. MX Royale has two supercross tracks and a freestyle stadium, free to ride in your browser on PC or phone.',
        html="""
<h2>The supercross tracks</h2>
<p><a href="{t_larkmeadow}">Larkmeadow SX</a> is a short, tight track in a stadium under floodlights. Rhythm lanes, a whoops section and a sand section follow each other closely, and the lap ends with an SX double and a triple over the finish line. Its race field has 12 riders.</p>
<p><a href="{t_neonharbor}">Neon Harbor SX</a> moves the stadium into a harbour hall at night. You jump a table built from shipping containers, turn under a crane, fight through the dock whoops and finish with the Harbor Triple.</p>
<p><a href="{t_arena}">Midnight Arena</a> is not a race track but a freestyle motocross show: separate ramps for whips, backflips, Nac-Nacs, Can-Cans and big air, a quarterpipe and fireworks.</p>
<h2>How supercross rides differently</h2>
<ul>
<li><b>Rhythm lanes:</b> several jumps in a row. If you overjump the first one, the rest of the lane no longer fits. Steady speed into the lane beats full throttle.</li>
<li><b>Whoops:</b> a row of small bumps. Keep your weight back and stay on the throttle so the bike skims across the tops instead of dropping into every gap.</li>
<li><b>Triples:</b> three jumps cleared in one go. They need a clean exit from the turn before them and a pop at the lip.</li>
<li><b>Scrubs:</b> in a stadium every tenth counts. Laying the bike down on the jump face keeps you low and gets you back on the throttle sooner.</li>
<li><b>Gate start:</b> laps are short, so the start decides a lot. From the “5” board, hold throttle and brake together and release the brake when the gate drops.</li>
</ul>
<p>All controls for keyboard, phone and controller are on the <a href="/how-to-play/">how to play</a> page.</p>
<h2>Race the AI or your friends</h2>
<p>Line up against up to 11 AI riders, chase your own ghost in time trial for medal times, or create a room and send the 5-character code to your friends for an online supercross race. Bots can fill up the gate. The outdoor tracks, from forest Grand Prix to desert canyons, are on the <a href="/tracks/">tracks page</a>, and the <a href="/dirt-bike-game/">dirt bike game</a> page covers freeride and tricks.</p>
""",
        faq=[('Is there a free supercross game in the browser?', 'Yes. MX Royale has two supercross tracks, Larkmeadow SX and Neon Harbor SX, and runs free in the browser with no download.'),
             ('Can I race supercross online with friends?', 'Yes. One player creates a room in MX Royale and shares the 5-character code; the others enter it, and bots can fill the field.'),
             ('How do I get through the whoops?', 'Keep your weight back and stay on the throttle so the bike skims across the bumps instead of dropping into them.')],
    ),
    'motorrad': dict(
        titel='Motorrad Spiel online – kostenlos, ohne Download | MX Royale',
        desc='Motorrad Spiel online und kostenlos: MX Royale läuft im Browser am Handy, PC oder mit Controller. Ohne Download, ohne Konto, mit Online-Rennen.',
        h1='Motorrad-Spiel <span>online</span>', crumb='Motorrad-Spiel', bilder=['sunvale', 'highcrest', 'herbst'],
        lead='Du suchst ein Motorrad-Spiel, das du sofort online spielen kannst? MX Royale ist ein kostenloses Motocross-Spiel im Browser. Es läuft am PC, am Mac, am Handy und am Tablet – ohne Download, ohne Installation und ohne Konto.',
        html="""
<h2>Einfach starten</h2>
<p>Auf „Gratis auf CrazyGames spielen“ oder „direkt hier auf mxroyale.com spielen“ tippen, Strecke wählen, Gas geben. Das Spiel lädt im Browser (Chrome, Edge, Firefox oder Safari) und braucht nur WebGL 2, das alle aktuellen Browser können. Ein Konto ist freiwillig.</p>
<h2>Am Handy</h2>
<p>Dreh das Handy ins Querformat. Der linke Daumen bekommt einen Stick, wo immer du hintippst: links und rechts lenkt, hoch und runter verlagert das Gewicht. Der rechte Daumen hält das Gas, die Bremse liegt daneben. Wer lieber neigt, schaltet in den Einstellungen die Neige-Steuerung ein. Auf den Stufen Einsteiger und Normal springt der Fahrer an Sprüngen sogar von selbst ab.</p>
<h2>Am PC – mit Tastatur oder Controller</h2>
<p>An der Tastatur fährst du mit W/S (Gas, Bremse) und A/D (lenken), die Pfeiltasten verlagern das Gewicht und kippen das Bike. Alle Fahr-Tasten lassen sich umbelegen. Mit einem Gamepad liegen Gas und Bremse analog auf den Triggern, der linke Stick lenkt, der rechte verlagert das Gewicht. Die ganze Steuerung steht in der <a href="/de/anleitung/">Anleitung</a>.</p>
<h2>Welche Motorräder?</h2>
<p>Drei Bikes stehen zur Wahl: ein 450er-Viertakter, ein 250er-Zweitakter und ein Elektro-Bike. Gefahren wird Motocross – also Offroad auf Erde, Sand, Schnee und Fels, mit Sprüngen, Anliegern und Whoops. Straßenrennen gibt es in MX Royale nicht.</p>
<h2>Wo du fährst</h2>
<p>{nr} Rennstrecken und {nf} Freeride-Maps: vom Einsteiger-Park <a href="{t_sunvale}">Sunvale MX Park</a> über den schnellen Berg-Grand-Prix <a href="{t_highcrest}">Highcrest Valley GP</a> bis zur Herbstwald-Strecke <a href="{t_herbst}">Glutwald MX</a> mit Feuer an drei Sprüngen. Alle Strecken mit Tipps findest du auf der <a href="/de/strecken/">Strecken-Seite</a>.</p>
<h2>Allein oder mit Freunden</h2>
<p>Fahr Rennen gegen bis zu 11 KI-Fahrer, eine Meisterschaft über vier Rennen oder Zeitfahren gegen deinen eigenen Geist. Für Online-Rennen erstellt einer einen Raum und schickt den 5-stelligen Code an die anderen. Mehr über Rennen, Supercross und Tricks steht auf der Seite zum <a href="/de/motocross-spiel/">Motocross-Spiel</a>.</p>
""",
        faq=[('Brauche ich für das Motorrad-Spiel einen Download?', 'Nein. MX Royale ist ein kostenloses Motocross-Spiel, das im Browser am PC und am Handy läuft, ohne Download, ohne Installation und ohne Konto.'),
             ('Kostet das Motorrad-Spiel etwas?', 'Nein, MX Royale ist komplett kostenlos und hat keine In-Game-Käufe. Auf mxroyale.com gibt es keine Werbung; die Version auf CrazyGames zeigt zwischen den Rennen Werbung.'),
             ('Kann ich am Handy Motorrad fahren?', 'Ja, MX Royale läuft am Handy und Tablet im Querformat mit Touch-Steuerung und auf Wunsch Neige-Steuerung.')],
    ),
    'mxde': dict(
        titel='Motocross Spiel: Rennen, Supercross & Tricks | MX Royale',
        desc='Ein Motocross Spiel von Fahrern: Gatterstart, Whips, Scrubs, Supercross und Meisterschaft – kostenlos im Browser, gegen KI oder Freunde.',
        h1='Motocross-<span>Spiel</span>', crumb='Motocross-Spiel', bilder=['pine-ridge', 'larkmeadow', 'sandglass'],
        lead='MX Royale ist ein Motocross-Spiel, das drei Schüler aus Österreich bauen, die selbst fahren. Deshalb geht es hier um das, was Motocross ausmacht: Gatterstart, Linienwahl, Sprünge sauber treffen und im richtigen Moment am Gas sein. Gespielt wird kostenlos im Browser.',
        html="""
<h2>Das Rennen beginnt am Gatter</h2>
<p>Wie im echten Rennen stehst du mit bis zu 11 Gegnern am Startgatter. Ab der „5“-Tafel hältst du Gas und Bremse zusammen und baust Drehzahl auf, wenn das Gatter fällt, lässt du die Bremse los. Wer vorher Gas ohne Bremse gibt, hat einen Frühstart. Danach entscheidet die Linie: innen eng um den Anlieger oder außen mit Schwung.</p>
<h2>Springen wie auf dem Bike</h2>
<ul>
<li><b>Pop:</b> an der Rampe ducken und an der Kante loslassen – du springst höher und weiter.</li>
<li><b>Scrub:</b> das Bike an der Rampe flach legen und vor dem Ende der Kante aufrichten. Du bleibst flach und bist früher wieder am Gas.</li>
<li><b>Whip:</b> das Bike in der Luft quer werfen und etwa eine halbe Sekunde vor der Landung zurückholen. Gewertet wird ab 40°.</li>
<li><b>Landen:</b> im Gefälle hinter dem Sprung aufsetzen, dann behältst du das Tempo.</li>
</ul>
<h2>Outdoor und Supercross</h2>
<p>Die Outdoor-Strecken sind lang und schnell: der Wald-Grand-Prix <a href="{t_pine-ridge}">Pine Ridge GP</a> mit dem Horsepower Hill, der Canyon-GP <a href="{t_sandglass}">Sandglass Canyon GP</a> mit Klippen-Drop und Road Gap, dazu Schnee, Strand, Steinbruch und Salzsee. Supercross ist das Gegenteil: kurze Runden im Stadion, Rhythmus-Reihen, Whoops und Triples. Die Stadion-Strecke <a href="{t_larkmeadow}">Larkmeadow SX</a> fährt man unter Flutlicht, Neon Harbor SX nachts in einer Hafenhalle.</p>
<h2>Spielmodi</h2>
<ul>
<li><b>Rennen</b> gegen bis zu 11 KI-Fahrer</li>
<li><b>Meisterschaft</b> über vier Rennen</li>
<li><b>Zeitfahren</b> gegen den eigenen Geist, mit Medaillenzeiten</li>
<li><b>Tages-Challenge</b></li>
<li><b>Online-Rennen</b> mit Freunden über einen 5-stelligen Raum-Code</li>
<li><b>Freeride</b> und <b>Trick-Schule</b> für Backflip, Superman, Nac-Nac und Co.</li>
</ul>
<h2>Fahrhilfen für jedes Level</h2>
<p>Fünf Stufen von Einsteiger bis Sim: Anfänger bekommen Hilfe beim Absprung, Profis fahren ohne Netz. Starte auf der Einsteiger-Strecke Sunvale MX Park und dreh die Fahrhilfen zurück, wenn du schneller wirst. Alle Strecken mit Tipps stehen auf der <a href="/de/strecken/">Strecken-Seite</a>, die Steuerung in der <a href="/de/anleitung/">Anleitung</a>. Wer einfach nur am Handy losfahren will, liest die Seite zum <a href="/de/motorrad-spiel/">Motorrad-Spiel online</a>.</p>
""",
        faq=[('Ist MX Royale ein echtes Motocross-Spiel?', 'Ja. MX Royale ist ein Arcade-Motocross-Spiel mit Gatterstart, Scrubs, Whips, Supercross- und Outdoor-Strecken. Eine Simulation wie MX Bikes ist es nicht, dafür läuft es kostenlos im Browser.'),
             ('Gibt es eine Meisterschaft?', 'Ja, MX Royale hat eine Meisterschaft über vier Rennen gegen KI-Fahrer.'),
             ('Wie viele Motocross-Strecken gibt es?', 'MX Royale hat {nr} Rennstrecken, davon zwei Supercross-Strecken, und {nf} Freeride-Maps.')],
    ),
}
THEMEN_NAV = {'en': [('mxen', 'Motocross game online'), ('dirt', 'Dirt bike game'), ('sx', 'Supercross game')],
              'de': [('motorrad', 'Motorrad-Spiel online'), ('mxde', 'Motocross-Spiel')],
              'es': [('mxes', 'Juego de motocross online')], 'fr': [('mxfr', 'Jeu de motocross en ligne')], 'pt': [('mxpt', 'Jogo de motocross online')]}
