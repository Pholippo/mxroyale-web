# -*- coding: utf-8 -*-
"""
SEO 03.12.2026: Landing-Seite „Motocross-Spiel online“ in EN/ES/FR/PT, als hreflang-Gruppe zusammen mit /de/motocross-spiel/.
Stand des Spiels: Runde 4 + XXL (Public-Rennen mit Crossplay und Bots, Freunde/Clubs mit Chat, Tages-Serie, eine Rangliste).
Nur Wahres schreiben – Quelle: Spiel-Repo src/i18n/*.ts (q.*, fd.*, club.*, dt.serie) und freunde_2026-12-02/RELEASE_2200.md.
Format wie THEMEN in texte_seo.py: {nr}/{nf} Anzahl, {how}/{tracks} Pfade, {t_<id>} = Streckenseite in der Sprache der Seite.
"""

LANDING_PFAD = {'mxen': '/motocross-game-online/', 'mxes': '/es/juego-de-motocross/', 'mxfr': '/fr/jeu-de-motocross/',
                'mxpt': '/pt/jogo-de-motocross/'}
LANDING_LANG = {'mxen': 'en', 'mxes': 'es', 'mxfr': 'fr', 'mxpt': 'pt'}

LANDING = {
    'mxen': dict(
        titel='Motocross Game Online – Free, No Download | MX Royale',
        desc='Play a free motocross game online in your browser: {nr} tracks, supercross, public races with real riders, friends and clubs. No download needed.',
        h1='Motocross game <span>online</span>', crumb='Motocross game online', bilder=['sunvale', 'larkmeadow', 'sandglass'],
        lead='MX Royale is a free motocross game you play online, right in your browser – on a PC, a Mac, a phone or a tablet. Pick a track, line up at the gate and race real riders, your friends or the AI. There is nothing to download and nothing to install.',
        html="""
<h2>Free, in the browser, no download</h2>
<p>Press “Play free on CrazyGames” or play the same game here on mxroyale.com. MX Royale loads in Chrome, Edge, Firefox and Safari and only needs WebGL 2, which every current browser has. The game is free and has no in-game purchases. An account is optional: as a guest you can ride every mode, including online races, under a random rider name.</p>
<h2>Online races with real riders</h2>
<p>In a <b>public race</b> you ride with real players from mxroyale.com, CrazyGames and itch in the same race. If the gate is not full, bots marked BOT take the empty spots, and every new rider who joins takes the place of a bot – so you never wait alone. To race only your friends, one player creates a room and shares the 5-character code; bots can fill up that field too.</p>
<h2>Friends, clubs and one leaderboard</h2>
<p>With a free account you get a friend code. Add friends, see who is online and chat with them. You can also start a club or join one: the club tag shows in front of your name in lobbies, races and on the leaderboard, and the club has its own chat. Chat is filtered, and players can be reported and blocked. The website, CrazyGames and itch share one leaderboard per track, and the Daily Challenge counts your streak – ride it every day and the start screen shows how many days in a row you have.</p>
<h2>{nr} motocross and supercross tracks</h2>
<p>Start on the beginner track <a href="{t_sunvale}">Sunvale MX Park</a>, try stadium racing on <a href="{t_larkmeadow}">Larkmeadow SX</a> and work your way up to long outdoor Grand Prix tracks like <a href="{t_sandglass}">Sandglass Canyon GP</a> with its cliff drop and road gap. There are forest, desert, snow, beach, quarry and salt-lake tracks, plus {nf} freeride maps without a timer. All of them are on the <a href="{tracks}">tracks page</a>, each with its own tips. More on stadium racing: the <a href="/supercross-game/">supercross game</a> page; more on bikes and freeride: the <a href="/dirt-bike-game/">dirt bike game</a> page.</p>
<h2>Ride it like motocross</h2>
<ul>
<li><b>Gate start:</b> from the “5” board, hold throttle and brake together and release the brake when the gate drops.</li>
<li><b>Pop:</b> crouch on the ramp and release at the lip to jump higher and further.</li>
<li><b>Scrub:</b> lay the bike down on the jump face to stay low and get back on the throttle sooner.</li>
<li><b>Whip:</b> throw the bike sideways in the air and bring it back about half a second before landing.</li>
</ul>
<p>Five levels of rider aids, from Beginner to Sim, let you start easy and turn the help down as you get faster. On the first laps, soft fences and a brake hint help new riders through the first corners. The full controls for keyboard, phone and controller are on the <a href="{how}">how to play</a> page.</p>
""",
        faq=[('Can I play a motocross game online for free?', 'Yes. MX Royale is a free motocross game that runs online in the browser on PC, Mac, phones and tablets. There is no download, no install and no in-game purchases.'),
             ('Can I race real people online?', 'Yes. Public races mix real players from mxroyale.com, CrazyGames and itch, and bots marked BOT fill the empty spots. With friends, one player creates a room and shares the 5-character code.'),
             ('Do I need an account?', 'No. Guests can ride every mode, including public races, under a random rider name. Friends, clubs and keeping your progress on every device need a free account.'),
             ('Is MX Royale unblocked?', 'MX Royale runs on ordinary web pages – mxroyale.com, play.mxroyale.com and CrazyGames – with nothing to install. Whether a school or work network lets you open them depends on that network’s filter; MX Royale does not try to get around filters.')],
    ),
    'mxes': dict(
        titel='Juego de motocross online gratis, sin descargar | MX Royale',
        desc='Juego de motocross gratis online en tu navegador: {nr} pistas, supercross, carreras públicas, amigos y clubes. Sin descargas, en celular o PC.',
        h1='Juego de motocross <span>online</span>', crumb='Juego de motocross', bilder=['sunvale', 'larkmeadow', 'sandglass'],
        lead='MX Royale es un juego de motocross gratis que juegas online, directo en tu navegador: en PC, Mac, celular o tablet. Elige una pista, sal desde la reja y corre contra pilotos reales, tus amigos o la IA. No hay nada que descargar ni instalar.',
        html="""
<h2>Gratis, en el navegador, sin descargas</h2>
<p>Toca “Juega gratis en CrazyGames” o juega el mismo juego aquí en mxroyale.com. MX Royale carga en Chrome, Edge, Firefox y Safari y solo necesita WebGL 2, que tienen todos los navegadores actuales. Es gratis y no tiene compras dentro del juego. La cuenta es opcional: como invitado puedes jugar todos los modos, también las carreras online, con un nombre de piloto al azar.</p>
<h2>Carreras online con pilotos reales</h2>
<p>En una <b>carrera pública</b> corres con jugadores reales de mxroyale.com, CrazyGames e itch en la misma carrera. Si la reja no está llena, los bots marcados como BOT ocupan los lugares libres, y cada piloto nuevo que entra toma el lugar de un bot. Para correr solo con tus amigos, un jugador crea una sala y comparte el código de 5 caracteres; los bots también pueden completar esa parrilla.</p>
<h2>Amigos, clubes y un solo ranking</h2>
<p>Con una cuenta gratis recibes un código de amigo. Agrega amigos, mira quién está conectado y chatea con ellos. También puedes fundar un club o unirte a uno: el tag del club aparece delante de tu nombre en salas, carreras y en el ranking, y el club tiene su propio chat. El chat tiene filtro y puedes reportar y bloquear jugadores. La web, CrazyGames e itch comparten un ranking por pista, y el Desafío diario cuenta tu racha de días seguidos.</p>
<h2>{nr} pistas de motocross y supercross</h2>
<p>Empieza en la pista para principiantes <a href="{t_sunvale}">Sunvale MX Park</a>, prueba el supercross en el estadio de <a href="{t_larkmeadow}">Larkmeadow SX</a> y sube hasta los Grand Prix largos como <a href="{t_sandglass}">Sandglass Canyon GP</a>, con su caída desde el acantilado y el road gap. Hay pistas en el bosque, el desierto, la nieve, la playa, una cantera y un lago de sal, además de {nf} mapas de freeride sin cronómetro. Todas están en la página de <a href="{tracks}">pistas</a>, cada una con sus consejos.</p>
<h2>Se maneja como motocross</h2>
<ul>
<li><b>Largada:</b> desde el cartel “5”, mantén acelerador y freno juntos y suelta el freno cuando cae la reja.</li>
<li><b>Pop:</b> agáchate en la rampa y suelta en el labio para saltar más alto y más lejos.</li>
<li><b>Scrub:</b> acuesta la moto en la cara del salto para volar bajo y volver antes al acelerador.</li>
<li><b>Whip:</b> cruza la moto en el aire y enderézala más o menos medio segundo antes de aterrizar.</li>
</ul>
<p>Cinco niveles de ayudas, de Principiante a Sim, te dejan empezar fácil y quitar ayuda a medida que vas más rápido. Toda la información sobre teclado, celular y control está en <a href="{how}">cómo jugar</a>.</p>
""",
        faq=[('¿Hay un juego de motocross online gratis?', 'Sí. MX Royale es un juego de motocross gratis que funciona online en el navegador, en PC, Mac, celulares y tablets. No hay descargas, ni instalación, ni compras dentro del juego.'),
             ('¿Puedo correr contra personas reales?', 'Sí. Las carreras públicas juntan a jugadores reales de mxroyale.com, CrazyGames e itch, y los bots marcados como BOT llenan los lugares libres. Con amigos, un jugador crea una sala y comparte el código de 5 caracteres.'),
             ('¿Necesito una cuenta?', 'No. Como invitado puedes jugar todos los modos, también las carreras públicas, con un nombre al azar. Amigos, clubes y guardar tu progreso en todos tus dispositivos requieren una cuenta gratis.')],
    ),
    'mxfr': dict(
        titel='Jeu de motocross gratuit en ligne | MX Royale',
        desc='Jeu de motocross gratuit en ligne dans ton navigateur : {nr} circuits, supercross, courses publiques, amis et clubs. Sans téléchargement, mobile ou PC.',
        h1='Jeu de motocross <span>en ligne</span>', crumb='Jeu de motocross', bilder=['sunvale', 'larkmeadow', 'sandglass'],
        lead='MX Royale est un jeu de motocross gratuit auquel tu joues en ligne, directement dans ton navigateur : sur PC, Mac, téléphone ou tablette. Choisis un circuit, mets-toi en grille et affronte de vrais pilotes, tes amis ou l’IA. Rien à télécharger, rien à installer.',
        html="""
<h2>Gratuit, dans le navigateur, sans téléchargement</h2>
<p>Appuie sur « Joue gratuitement sur CrazyGames » ou joue au même jeu ici, sur mxroyale.com. MX Royale se lance dans Chrome, Edge, Firefox et Safari et a seulement besoin de WebGL 2, que tous les navigateurs actuels prennent en charge. Le jeu est gratuit et sans achats intégrés. Le compte est facultatif : en invité, tu peux jouer à tous les modes, courses en ligne comprises, avec un nom de pilote tiré au hasard.</p>
<h2>Courses en ligne avec de vrais pilotes</h2>
<p>Dans une <b>course publique</b>, tu roules avec de vrais joueurs de mxroyale.com, de CrazyGames et d’itch dans la même course. Si la grille n’est pas pleine, des bots marqués BOT prennent les places libres, et chaque nouveau pilote qui arrive prend la place d’un bot. Pour rouler seulement entre amis, un joueur crée un salon et partage le code à 5 caractères ; là aussi, des bots peuvent compléter la grille.</p>
<h2>Amis, clubs et un seul classement</h2>
<p>Avec un compte gratuit, tu reçois un code ami. Ajoute des amis, vois qui est en ligne et discute avec eux. Tu peux aussi fonder un club ou en rejoindre un : le tag du club apparaît devant ton nom dans les salons, les courses et le classement, et le club a son propre chat. Le chat est filtré, et on peut signaler et bloquer des joueurs. Le site, CrazyGames et itch partagent un classement par circuit, et le Défi du jour compte ta série de jours d’affilée.</p>
<h2>{nr} circuits de motocross et de supercross</h2>
<p>Commence sur le circuit débutant <a href="{t_sunvale}">Sunvale MX Park</a>, essaie le supercross en stade à <a href="{t_larkmeadow}">Larkmeadow SX</a> et monte jusqu’aux longs Grand Prix comme <a href="{t_sandglass}">Sandglass Canyon GP</a>, avec son saut depuis la falaise et son road gap. Il y a des circuits en forêt, dans le désert, sur la neige, à la plage, dans une carrière et sur un lac salé, plus {nf} cartes freeride sans chrono. Tous sont sur la page <a href="{tracks}">circuits</a>, chacun avec ses conseils.</p>
<h2>Ça se pilote comme du motocross</h2>
<ul>
<li><b>Départ :</b> dès le panneau « 5 », garde gaz et frein ensemble et lâche le frein quand la grille tombe.</li>
<li><b>Pop :</b> accroupis-toi sur la rampe et relâche au bord pour sauter plus haut et plus loin.</li>
<li><b>Scrub :</b> couche la moto sur la face du saut pour rester bas et remettre les gaz plus tôt.</li>
<li><b>Whip :</b> mets la moto en travers en l’air et redresse-la environ une demi-seconde avant l’atterrissage.</li>
</ul>
<p>Cinq niveaux d’aides, de Débutant à Sim, te permettent de commencer facilement et de réduire l’aide quand tu vas plus vite. Toutes les commandes au clavier, au téléphone et à la manette sont sur la page <a href="{how}">comment jouer</a>.</p>
""",
        faq=[('Existe-t-il un jeu de motocross gratuit en ligne ?', 'Oui. MX Royale est un jeu de motocross gratuit qui tourne en ligne dans le navigateur, sur PC, Mac, téléphone et tablette. Pas de téléchargement, pas d’installation, pas d’achats intégrés.'),
             ('Peut-on affronter de vrais joueurs ?', 'Oui. Les courses publiques réunissent de vrais joueurs de mxroyale.com, de CrazyGames et d’itch, et des bots marqués BOT complètent les places libres. Entre amis, un joueur crée un salon et partage le code à 5 caractères.'),
             ('Faut-il un compte ?', 'Non. En invité, tu peux jouer à tous les modes, courses publiques comprises, avec un nom tiré au hasard. Les amis, les clubs et la sauvegarde de ta progression sur tous tes appareils demandent un compte gratuit.')],
    ),
    'mxpt': dict(
        titel='Jogo de motocross online grátis, sem baixar | MX Royale',
        desc='Jogo de motocross grátis online no navegador: {nr} pistas, supercross, corridas públicas, amigos e clubes. Sem download, no celular ou PC.',
        h1='Jogo de motocross <span>online</span>', crumb='Jogo de motocross', bilder=['sunvale', 'larkmeadow', 'sandglass'],
        lead='MX Royale é um jogo de motocross grátis que você joga online, direto no navegador: no PC, Mac, celular ou tablet. Escolha uma pista, alinhe no gate e corra contra pilotos reais, seus amigos ou a IA. Não tem nada para baixar nem instalar.',
        html="""
<h2>Grátis, no navegador, sem download</h2>
<p>Toque em “Jogue grátis no CrazyGames” ou jogue o mesmo jogo aqui no mxroyale.com. MX Royale abre no Chrome, Edge, Firefox e Safari e só precisa de WebGL 2, que todo navegador atual tem. O jogo é grátis e não tem compras dentro do jogo. A conta é opcional: como convidado você joga todos os modos, inclusive as corridas online, com um nome de piloto aleatório.</p>
<h2>Corridas online com pilotos reais</h2>
<p>Numa <b>corrida pública</b> você corre com jogadores reais do mxroyale.com, CrazyGames e itch na mesma corrida. Se o gate não estiver cheio, bots marcados como BOT ocupam as vagas livres, e cada piloto novo que entra fica com a vaga de um bot. Para correr só com os amigos, um jogador cria uma sala e compartilha o código de 5 caracteres; os bots também podem completar esse grid.</p>
<h2>Amigos, clubes e um só ranking</h2>
<p>Com uma conta grátis você ganha um código de amigo. Adicione amigos, veja quem está online e converse com eles. Você também pode criar um clube ou entrar num: a tag do clube aparece antes do seu nome nas salas, nas corridas e no ranking, e o clube tem seu próprio chat. O chat tem filtro, e dá para denunciar e bloquear jogadores. O site, o CrazyGames e o itch dividem um ranking por pista, e o Desafio diário conta sua sequência de dias seguidos.</p>
<h2>{nr} pistas de motocross e supercross</h2>
<p>Comece na pista para iniciantes <a href="{t_sunvale}">Sunvale MX Park</a>, experimente o supercross no estádio de <a href="{t_larkmeadow}">Larkmeadow SX</a> e avance até os Grand Prix longos como <a href="{t_sandglass}">Sandglass Canyon GP</a>, com o drop do penhasco e o road gap. Tem pistas na floresta, no deserto, na neve, na praia, numa pedreira e num lago de sal, além de {nf} mapas de freeride sem cronômetro. Todas estão na página de <a href="{tracks}">pistas</a>, cada uma com dicas.</p>
<h2>Pilota como motocross de verdade</h2>
<ul>
<li><b>Largada:</b> a partir da placa “5”, segure acelerador e freio juntos e solte o freio quando o gate cair.</li>
<li><b>Pop:</b> agache na rampa e solte na borda para saltar mais alto e mais longe.</li>
<li><b>Scrub:</b> deite a moto na face do salto para voar baixo e voltar mais cedo ao acelerador.</li>
<li><b>Whip:</b> jogue a moto de lado no ar e endireite cerca de meio segundo antes de pousar.</li>
</ul>
<p>Cinco níveis de ajudas, de Iniciante a Sim, deixam você começar fácil e tirar a ajuda conforme fica mais rápido. Todos os controles de teclado, celular e controle estão em <a href="{how}">como jogar</a>.</p>
""",
        faq=[('Existe jogo de motocross online grátis?', 'Sim. MX Royale é um jogo de motocross grátis que roda online no navegador, no PC, Mac, celular e tablet. Sem download, sem instalação e sem compras dentro do jogo.'),
             ('Posso correr contra pessoas reais?', 'Sim. As corridas públicas juntam jogadores reais do mxroyale.com, CrazyGames e itch, e bots marcados como BOT ocupam as vagas livres. Com amigos, um jogador cria uma sala e compartilha o código de 5 caracteres.'),
             ('Preciso de conta?', 'Não. Como convidado você joga todos os modos, inclusive as corridas públicas, com um nome aleatório. Amigos, clubes e salvar o progresso em todos os aparelhos precisam de uma conta grátis.')],
    ),
}
LANDING_NAV = {'en': ('mxen', 'Motocross game online'), 'es': ('mxes', 'Juego de motocross online'),
               'fr': ('mxfr', 'Jeu de motocross en ligne'), 'pt': ('mxpt', 'Jogo de motocross online')}
