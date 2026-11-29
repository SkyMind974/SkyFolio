# -*- coding: utf-8 -*-
"""Tous les textes du site. Chaque paire est (français, anglais).
Après une modification : python build.py
"""

EMAIL = "stevengrenier97410@gmail.com"


def thumb(video_id):
    return f"https://i.ytimg.com/vi/{video_id}/maxresdefault.jpg"
GITHUB = "https://github.com/SkyMind974"
LINKEDIN = "https://www.linkedin.com/in/steven-grenier-3a8963227/"
SITE = "https://skymind974.github.io/SkyFolio/"

CATEGORIES = [
    ("jeux", ("Mes jeux", "My games"),
     ("Les jeux que je conçois de mon côté.", "Games I design on my own time.")),
    ("equipe", ("Jeux en équipe", "Team games"),
     ("Game jams, projets d'école et stage.", "Game jams, school projects and internship.")),
    ("ia", ("IA et simulation", "AI and simulation"),
     ("Nuées et évolution.", "Flocks and evolution.")),
    ("3d", ("3D et rendu", "3D and rendering"),
     ("Géométrie et synthèse d'image.", "Geometry and image synthesis.")),
    ("outils", ("Outils", "Tools"),
     ("Des logiciels utiles au quotidien.", "Software built to be used.")),
    ("debuts", ("Premiers projets", "Early projects"),
     ("Là où tout a commencé.", "Where it started.")),
]

# Chaque projet : slug, cat, title, year, tagline, tags, cover (fichier de media/ sans extension, ou None),
# (cover et miniature acceptent aussi une adresse https), video (mp4 de media/), youtube (id, format, miniature), gallery [(image, légende)], links [(libellé, url)],
# facts [(libellé, valeur)], sections [(titre, [paragraphe (fr,en) ou liste [(fr,en)]])]
PROJECTS = [
{
 "slug": "aethra", "cat": "jeux", "title": "Aethra : Survivor",
 "featured": True,
 "tagline": ("Fusionnez les éléments, survivez à la horde. Un roguelite coopératif jusqu'à 4, en cours de développement.",
             "Fuse the elements, survive the horde. A co-op roguelite for up to 4 players, in development."),
 "tags": ["Unreal Engine 5.8", "C++", "Co-op", "Roguelite"],
 "cover": "aethra-camp",
 "youtube": ("w8pcjX7FLN4", "short", "aethra-short"),
 "gallery": [
   ("aethra-foret", ("La forêt, en vue de dessus", "The forest, seen from above")),
   ("aethra-salon", ("Le salon : le camp autour du feu", "The lobby: the camp around the fire")),
   ("aethra-eveil", ("L'Éveil : choisir une fusion", "The Awakening: choosing a fusion")),
   ("aethra-magma", ("La fusion Magma", "The Magma fusion")),
   ("aethra-permagel", ("La fusion Permagel", "The Permafrost fusion")),
   ("aethra-plasma", ("La fusion Plasma", "The Plasma fusion")),
   ("aethra-sorts", ("Plusieurs sorts à la fois", "Several spells at once")),
 ],
 "links": [(("Chaîne YouTube", "YouTube channel"), "https://www.youtube.com/@AethraSurvivor"),
           (("TikTok", "TikTok"), "https://www.tiktok.com/@Aethra_Survivor")],
 "facts": [(("Rôle", "Role"), ("Développement en solo", "Solo developer")),
           (("Moteur", "Engine"), ("Unreal Engine 5.8, C++", "Unreal Engine 5.8, C++")),
           (("Joueurs", "Players"), ("1 à 4 en coopération", "1 to 4, co-op")),
           (("Statut", "Status"), ("En développement", "In development"))],
 "sections": [
   (("Le jeu", "The game"), [
     ("Un survivor vu de dessus où l'on incarne un mage à quatre sorts. On combine les éléments pour obtenir des fusions : 40 sorts au total, à partir de 5 éléments.",
      "A top-down survivor where you play a mage with four spells. You combine elements into fusions: 40 spells in total, built from 5 elements."),
   ]),
   (("Une expédition", "A run"), [
     ("Une partie enchaîne trois zones : la Plaine, la Forêt enchantée et la Forêt maudite.",
      "A run chains three zones: the Plain, the Enchanted Forest and the Cursed Forest."),
     [("Chaque zone a son chrono, sa horde, ses élites et son boss.", "Each zone has its timer, horde, elites and boss."),
      ("Entre deux zones, la Halte permet de passer chez le marchand.", "Between zones, a rest stop lets you visit the merchant."),
      ("Pendentifs pour les statistiques, grimoires pour la classe, forge pour la progression entre les parties.",
       "Pendants for stats, grimoires for classes, a forge for progression between runs.")],
   ]),
   (("Technique", "Under the hood"), [
     ("Le jeu est écrit en C++. La coopération repose sur un serveur d'écoute (un joueur héberge) et des codes de partie via Epic Online Services.",
      "The game is written in C++. Co-op uses a listen server (one player hosts) with join codes through Epic Online Services."),
     ("Les visuels s'appuient en partie sur des packs d'assets (Epic, Fab) et sur des modèles 3D Blender et Tripo.",
      "Visuals rely partly on asset packs (Epic, Fab) and on Blender and Tripo 3D models."),
   ]),
 ],
},
{
 "slug": "mage-survivor", "cat": "jeux", "title": "Mage Survivor",
 "tagline": ("La version d'essai faite avant Aethra : un survivor 3D coopératif jusqu'à 8.",
             "The test version made before Aethra: a 3D co-op survivor for up to 8 players."),
 "tags": ["Three.js", "Node.js", "WebSocket", "Electron"],
 "cover": "mageweb-menu",
 "gallery": [("mageweb-menu", ("Le menu principal, devant le camp", "Main menu, in front of the camp")),
             ("mageweb-jeu", ("Premier étage : la Forêt des Murmures", "First floor: the Whispering Forest"))],
 "links": [(("Télécharger (Windows)", "Download (Windows)"), "https://github.com/SkyMind974/mage-survivor/releases/latest")],
 "facts": [(("Statut", "Status"), ("Version de test, avant Aethra", "Test version, before Aethra")),
           (("Rendu", "Rendering"), ("Three.js (WebGL 2)", "Three.js (WebGL 2)")),
           (("Serveur", "Server"), ("Node.js, autoritaire", "Node.js, authoritative")),
           (("Joueurs", "Players"), ("1 à 8 en coopération", "1 to 8, co-op")),
           (("Contrôles", "Controls"), ("Clavier ou joystick tactile", "Keyboard or touch joystick"))],
 "sections": [
   (("Avant Aethra", "Before Aethra"), [
     ("Mage Survivor est une version de test, réalisée avant de commencer Aethra : Survivor, mon jeu actuel sous Unreal Engine.",
      "Mage Survivor is a test version, made before starting Aethra: Survivor, my current game in Unreal Engine."),
     ("Il se joue dans le navigateur ou en application Windows.",
      "It runs in the browser or as a Windows app."),
   ]),
   (("Le jeu", "The game"), [
     ("Les survivants traversent, étage après étage, des forêts de plus en plus hostiles, dans l'esprit de Vampire Survivors.",
      "Survivors cross increasingly hostile forests, floor after floor, in the spirit of Vampire Survivors."),
     [("7 héros, 13 armes qui montent en niveau et évoluent.", "7 heroes, 13 weapons that level up and evolve."),
      ("3 biomes, chacun avec ses bêtes et son gardien.", "3 biomes, each with its own beasts and guardian."),
      ("4 modes : Expédition, Sans fin, Grande chasse, Nuit de sang.", "4 modes: Expedition, Endless, Great Hunt, Blood Night."),
      ("Un camp en 3D qui sert de menu et de salon multijoueur.", "A 3D camp that doubles as menu and multiplayer lobby.")],
   ]),
   (("Technique", "Under the hood"), [
     [("Serveur autoritaire Node.js, prédiction côté client et interpolation.", "Authoritative Node.js server, client-side prediction and interpolation."),
      ("Jeu à distance par code de partie, grâce à un petit relais en ligne.", "Remote play with a join code, through a small online relay."),
      ("Application Windows (Electron) avec mises à jour automatiques.", "Windows app (Electron) with automatic updates.")],
     ("L'installateur n'est pas signé : Windows peut afficher un avertissement au premier lancement.",
      "The installer is unsigned: Windows may show a warning on first launch."),
   ]),
 ],
},
{
 "slug": "misty-vr", "cat": "equipe", "title": "MistyVR",
 "tagline": ("Une aventure narrative en réalité virtuelle sur Meta Quest 3.",
             "A narrative virtual reality adventure for Meta Quest 3."),
 "tags": ["Unreal Engine", "VR", "Game jam"],
 "cover": "misty",
 "youtube": ("bvIAjSrV-1o", "wide", "misty"),
 "links": [(("Jouer sur itch.io", "Play on itch.io"), "https://karimasoul.itch.io/mistyvr"),
           (("Code (GitHub)", "Code (GitHub)"), "https://github.com/Antoine-Vuillet/MistyVR")],
 "facts": [(("Équipe", "Team"), ("5 personnes", "5 people")),
           (("Moteur", "Engine"), ("Unreal Engine", "Unreal Engine")),
           (("Casque", "Headset"), ("Meta Quest 3", "Meta Quest 3"))],
 "sections": [
   (("L'histoire", "The story"), [
     ("Plongé dans le coma après des événements récents, le personnage revit une soirée entre amis autour d'un feu de camp, guidé par son chat, Misty. Un dilemme moral met ces liens à l'épreuve.",
      "In a coma after recent events, the character relives an evening with friends around a campfire, guided by their cat, Misty. A moral dilemma puts those bonds to the test."),
     [("Exploration psychologique et deux mini-jeux.", "Psychological exploration and two mini-games."),
      ("Personnages doublés par l'équipe, avec sous-titres.", "Characters voiced by the team, with subtitles.")],
   ]),
   (("Ma part", "My part"), [
     [("Le menu et la carte de la forêt, avec son feu de camp.", "The menu and the forest map, with its campfire."),
      ("Les scènes de la commedia dell'arte et de l'hôpital.", "The commedia dell'arte and hospital scenes."),
      ("L'ambiance sonore.", "The sound ambience."),
      ("Des corrections, dont un ralentissement lié à des effets Niagara.", "Fixes, including a slowdown caused by Niagara effects.")],
   ]),
 ],
},
{
 "slug": "lampadaire-horror", "cat": "equipe", "title": "Lampadaire Horror",
 "tagline": ("Un lampadaire effrayant vous poursuit dans un parc. Sautez, grimpez, affrontez le boss.",
             "A scary street lamp chases you through a park. Jump, climb, face the boss."),
 "tags": ["Godot", "Platformer"],
 "cover": "lampadaire",
 "links": [(("Jouer sur itch.io", "Play on itch.io"), "https://xadosiv.itch.io/lampadaire-horror"),
           (("Code (GitHub)", "Code (GitHub)"), "https://github.com/XadosIV/Lampadaire-Simulator")],
 "facts": [(("Équipe", "Team"), ("3 personnes", "3 people")),
           (("Moteur", "Engine"), ("Godot", "Godot")),
           (("Cadre", "Context"), ("Projet étudiant", "Student project"))],
 "sections": [
   (("Le jeu", "The game"), [
     ("Parti d'une blague, ce jeu de plateforme sert à apprendre Godot : il faut sauter sur les bancs et les arbres pour atteindre le lampadaire boss et le vaincre.",
      "Started as a joke to learn Godot: hop across benches and trees to reach the street lamp boss and defeat it."),
   ]),
   (("Ma part", "My part"), [
     [("Menu, crédits et écran de victoire.", "Menu, credits and victory screen."),
      ("Barre de vie du boss et message d'explication du combat.", "Boss health bar and fight tutorial popup."),
      ("Travail sur les ennemis « bumpadaire » et « multipadaire », dont une explosion.", "Work on the “bumpadaire” and “multipadaire” enemies, including an explosion."),
      ("Musique globale.", "Global music.")],
   ]),
 ],
},
{
 "slug": "grandmas-home", "cat": "equipe", "title": "Grandma's Home",
 "tagline": ("Un prop hunt multijoueur cartoon : des enfants contre des fantômes dans la maison de leur grand-mère.",
             "A cartoon multiplayer prop hunt: children against ghosts in their grandmother's house."),
 "tags": ["Unity", "Prop hunt", "Multiplayer"],
 "cover": thumb("RpZFyioL7S0"),
 "youtube": ("RpZFyioL7S0", "wide", thumb("RpZFyioL7S0")),
 "links": [(("Jouer sur itch.io", "Play on itch.io"), "https://gamagora.itch.io/grandmas-home")],
 "facts": [(("Équipe", "Team"), ("17 étudiants", "17 students")),
           (("Moteur", "Engine"), ("Unity", "Unity")),
           (("Cadre", "Context"), ("Formation Gamagora", "Gamagora programme")),
           (("Plateformes", "Platforms"), ("Windows, macOS, Linux", "Windows, macOS, Linux")),
           (("Contrôles", "Controls"), ("Clavier et souris, ou manette", "Keyboard and mouse, or gamepad"))],
 "sections": [
   (("Le jeu", "The game"), [
     ("Deux camps s'affrontent dans la maison : les enfants doivent neutraliser les fantômes avant qu'ils ne sabotent trop d'objets, sans abîmer les meubles.",
      "Two sides clash in the house: the children must neutralise the ghosts before too many objects get sabotaged, without damaging the furniture."),
     [("Les fantômes sabotent des objets, puis tentent de s'échapper.", "Ghosts sabotage objects, then try to escape."),
      ("Ils ont plusieurs compétences et peuvent se transformer en objets de la maison.", "They have several skills and can turn into household objects."),
      ("Les enfants disposent de deux armes.", "The children have two weapons.")],
   ]),
   (("Ma part", "My part"), [
     [("Programmation du gameplay.", "Gameplay programming."),
      ("Programmation des systèmes.", "Systems programming."),
      ("Programmation de l'interface (UI/UX).", "UI/UX programming.")],
   ]),
 ],
},
{
 "slug": "eco-campus", "cat": "equipe", "title": "Éco-campus",
 "tagline": ("Un serious game repris et amélioré pendant un stage de Master 1.",
             "A serious game improved during a first-year Master's internship."),
 "tags": ["Serious game", "Internship"],
 "cover": None,
 "facts": [(("Équipe", "Team"), ("5 personnes", "5 people")),
           (("Cadre", "Context"), ("Stage de Master 1", "Master's year 1 internship"))],
 "sections": [
   (("Le projet", "The project"), [
     ("Amélioration d'un jeu existant nommé Éco-campus, en équipe de 5.",
      "Improving an existing game called Éco-campus, in a team of 5."),
   ]),
 ],
},
{
 "slug": "quoridor", "cat": "jeux", "title": "Quoridor IA",
 "tagline": ("Atteindre l'autre bord avant l'IA, en posant des murs. Dijkstra ou A*, au choix.",
             "Reach the far side before the AI, placing walls. Dijkstra or A*, your pick."),
 "tags": ["Godot 4", "GDScript", "Pathfinding"],
 "cover": "quoridor",
 "youtube": ("TBVMe6HLxjs", "wide", "quoridor"),
 "links": [(("Jouer sur itch.io", "Play on itch.io"), "https://skymind974.itch.io/quoridor-dijkstrastar"),
           (("Code (GitHub)", "Code (GitHub)"), "https://github.com/SkyMind974/quoridor")],
 "facts": [(("Moteur", "Engine"), ("Godot 4", "Godot 4")),
           (("Plateau", "Board"), ("13 × 13 cases", "13 × 13 tiles")),
           (("Modes", "Modes"), ("Contre l'IA, ou à 2 sur le même clavier", "Against the AI, or 2 players on one keyboard"))],
 "sections": [
   (("Les règles", "Rules"), [
     ("À chaque tour, on avance d'une case ou on pose un mur. Un mur qui bloquerait totalement un joueur est refusé.",
      "Each turn you move one tile or place a wall. A wall that would fully block a player is rejected."),
     ("Des cases piégées font passer le tour suivant.", "Stun tiles make you skip your next turn."),
   ]),
   (("L'IA", "The AI"), [
     [("Deux algorithmes de recherche de chemin : Dijkstra et A*.", "Two pathfinding algorithms: Dijkstra and A*."),
      ("Les cases piégées coûtent 3 au lieu de 1 dans le calcul.", "Stun tiles cost 3 instead of 1 in the search."),
      ("L'IA pose aussi des murs pour ralentir l'adversaire.", "The AI also places walls to slow you down."),
      ("Un mode debug affiche les distances calculées sur le plateau.", "A debug view prints the computed distances on the board."),
      ("Dans le menu, deux IA jouent l'une contre l'autre en fond.", "In the menu, two AIs play each other in the background.")],
   ]),
 ],
},
{
 "slug": "boid3d", "cat": "ia", "title": "Boid3D",
 "tagline": ("2 000 lucioles qui volent en nuée, puis se mettent en formation.",
             "2,000 fireflies flocking in 3D, then moving into formation."),
 "tags": ["Godot", "GDScript", "Simulation"],
 "cover": "boids",
 "youtube": ("N2tdTi9fh-o", "wide", "boids"),
 "links": [(("Code (GitHub)", "Code (GitHub)"), "https://github.com/SkyMind974/Boid3D")],
 "facts": [(("Moteur", "Engine"), ("Godot", "Godot")),
           (("Agents", "Agents"), ("2 000 par défaut", "2,000 by default"))],
 "sections": [
   (("Le principe", "The idea"), [
     ("Chaque individu suit des règles simples, et un comportement de groupe apparaît.",
      "Each agent follows simple rules, and group behaviour emerges."),
     [("Cohésion : se rapprocher de ses voisins.", "Cohesion: move towards neighbours."),
      ("Alignement : voler dans la même direction.", "Alignment: fly the same way."),
      ("Séparation : ne pas se percuter.", "Separation: avoid collisions."),
      ("Une petite part de hasard pour garder du mouvement.", "A bit of randomness to keep things alive.")],
   ]),
   (("Performance", "Performance"), [
     [("Grille de hachage spatiale pour ne chercher que les voisins proches.", "Spatial hash grid to search only nearby neighbours."),
      ("Affichage de tous les agents avec un MultiMesh.", "All agents drawn through a single MultiMesh.")],
   ]),
   (("Formations", "Formations"), [
     ("La touche F lance un cycle : cercle, ligne, centre, puis dispersion.",
      "The F key starts a cycle: circle, line, centre, then scatter."),
   ]),
 ],
},
{
 "slug": "algo-genetique", "cat": "ia", "title": ("Arène génétique", "Genetic Arena"),
 "tagline": ("Des guerriers et des assassins qui apprennent à se battre, génération après génération.",
             "Warriors and assassins learning to fight, generation after generation."),
 "tags": ["Godot", "GDScript", "Genetic algorithm"],
 "cover": thumb("ysr2a1vcDJ0"),
 "youtube": ("ysr2a1vcDJ0", "wide", thumb("ysr2a1vcDJ0")),
 "links": [(("Code (GitHub)", "Code (GitHub)"), "https://github.com/SkyMind974/algo-genetique")],
 "facts": [(("Moteur", "Engine"), ("Godot", "Godot")),
           (("Populations", "Populations"), ("2 camps de 9 combattants", "2 sides of 9 fighters")),
           (("Manches", "Rounds"), ("20 secondes", "20 seconds"))],
 "sections": [
   (("Le principe", "The idea"), [
     ("Deux populations évoluent l'une contre l'autre dans des arènes 3D. Chaque combattant a un génome de 9 valeurs : agressivité, distance, esquive, attaque, défense, vitesse, retraite, réflexion et ruée.",
      "Two populations evolve against each other in 3D arenas. Each fighter carries 9 genes: aggression, distance, dodge, attack, defence, speed, retreat, thinking and dash."),
     ("Les points sont limités : devenir meilleur d'un côté coûte ailleurs.",
      "Points are budgeted: getting better at one thing costs another."),
   ]),
   (("L'évolution", "Evolution"), [
     [("Le meilleur passe tel quel à la génération suivante, en 2 exemplaires (élitisme).", "The best fighter carries over unchanged, twice (elitism)."),
      ("Sélection des parents par tournoi, puis croisement.", "Tournament selection of parents, then crossover."),
      ("Mutations, avec une pression qui augmente au fil des générations.", "Mutation, with pressure rising over generations."),
      ("Une distance entre génomes sert à garder de la diversité.", "A genome distance helps keep diversity.")],
   ]),
 ],
},
{
 "slug": "geometrie-3d", "cat": "3d", "title": ("Géométrie 3D et rendu", "3D geometry and rendering"),
 "tagline": ("Les travaux pratiques de modélisation et de synthèse d'image du Master.",
             "Master's coursework in modelling and image synthesis."),
 "tags": ["Unity", "C#", "C++", "Ray tracing"],
 "cover": "raytracer",
 "gallery": [("raytracer", ("Image calculée par mon lancer de rayons en C++", "Image computed by my C++ ray tracer"))],
 "links": [(("Lancer de rayons", "Ray tracer"), "https://github.com/SkyMind974/Synthese_image"),
           (("Maillages", "Meshes"), "https://github.com/SkyMind974/Modelisation"),
           (("Fichiers OFF", "OFF files"), "https://github.com/SkyMind974/OFFmaillage"),
           (("Voxels", "Voxels"), "https://github.com/SkyMind974/Voxel-TP3"),
           (("Subdivision", "Subdivision"), "https://github.com/SkyMind974/Subdivision"),
           (("Simplification", "Simplification"), "https://github.com/SkyMind974/TP4_Simplification_Modelisation_geometrique")],
 "facts": [(("Langages", "Languages"), ("C# (Unity) et C++", "C# (Unity) and C++")),
           (("Cadre", "Context"), ("Master, Lyon 2", "Master's, Lyon 2"))],
 "sections": [
   (("Géométrie, sous Unity", "Geometry, in Unity"), [
     [("Maillages procéduraux : plan, cylindre, sphère, cône.", "Procedural meshes: plane, cylinder, sphere, cone."),
      ("Lecture et export de fichiers de maillage OFF.", "Loading and exporting OFF mesh files."),
      ("Voxels et octree : union et intersection de sphères.", "Voxels and octrees: union and intersection of spheres."),
      ("Subdivision de courbes (Chaikin) et de surfaces (Loop).", "Curve (Chaikin) and surface (Loop) subdivision."),
      ("Simplification de maillage par regroupement sur grille.", "Mesh simplification by grid clustering.")],
   ]),
   (("Lancer de rayons, en C++", "Ray tracer, in C++"), [
     [("Intersections avec des sphères, des plans et des triangles.", "Intersections with spheres, planes and triangles."),
      ("Chargement de modèles OBJ.", "OBJ model loading."),
      ("Ombres douces avec des lumières étendues, et réflexions.", "Soft shadows from area lights, and reflections.")],
   ]),
 ],
},
{
 "slug": "aqo-module", "cat": "outils", "title": "Aqo Module",
 "tagline": ("Un compagnon Windows non officiel pour le jeu Wakfu : combats, alertes et artisanat.",
             "An unofficial Windows companion for the game Wakfu: fights, alerts and crafting."),
 "tags": ["Python", "Windows", "HTML / CSS / JS", "Cloudflare"],
 "cover": thumb("yQlkCb0VG6c"),
 "youtube": ("yQlkCb0VG6c", "wide", thumb("yQlkCb0VG6c")),
 "facts": [(("Plateforme", "Platform"), ("Windows 10 / 11", "Windows 10 / 11")),
           (("Langage", "Language"), ("Python, interface web", "Python, web interface")),
           (("Code", "Code"), ("Privé", "Private"))],
 "sections": [
   (("Ce qu'il fait", "What it does"), [
     [("Compteur de combat en direct, dans une bulle par-dessus le jeu.", "Live combat meter in an overlay bubble."),
      ("Historique des combats et alertes du chat.", "Fight history and chat alerts."),
      ("Liste d'artisanat avec suivi des achats à l'hôtel des ventes.", "Crafting list that tracks auction house purchases.")],
     ("Il lit uniquement les journaux texte que le jeu écrit déjà : aucune modification du jeu, aucune lecture de sa mémoire.",
      "It only reads the text logs the game already writes: no game modification, no memory reading."),
   ]),
   (("Technique", "Under the hood"), [
     [("Application Python compilée en un seul fichier .exe (Nuitka).", "Python app compiled into a single .exe (Nuitka)."),
      ("Clés d'activation gérées par un serveur Cloudflare.", "Activation keys handled by a Cloudflare server."),
      ("Mises à jour automatiques, vérifiées par signature et empreinte.", "Automatic updates, checked by signature and hash.")],
   ]),
 ],
},
{
 "slug": "bataille-navale", "cat": "debuts", "title": ("Bataille navale", "Battleship"),
 "tagline": ("Le jeu de bataille navale, programmé en C.", "The game of Battleship, written in C."),
 "tags": ["C"],
 "cover": "naval",
 "youtube": ("Lzc0VR3Tk2E", "wide", "naval"),
 "facts": [(("Langage", "Language"), ("C", "C"))],
 "sections": [
   (("Le projet", "The project"), [
     ("Une bataille navale programmée en C. La vidéo la présente.",
      "A game of Battleship written in C. The video shows it."),
   ]),
 ],
},
{
 "slug": "sokoban", "cat": "debuts", "title": "Sokoban",
 "tagline": ("Le casse-tête des caisses à ranger, jouable en ligne.", "The box-pushing puzzle, playable online."),
 "tags": ["HTML", "CSS", "JavaScript"],
 "cover": "sokoban", "video": "sokoban",
 "links": [(("Jouer en ligne", "Play online"), "https://skymind974.github.io/"),
           (("Code (GitHub)", "Code (GitHub)"), "https://github.com/SkyMind974/SkyMind974.github.io")],
 "facts": [(("Technologies", "Tech"), ("HTML, CSS, JavaScript", "HTML, CSS, JavaScript"))],
 "sections": [
   (("Le projet", "The project"), [
     ("Un Sokoban dans le navigateur, avec plusieurs niveaux.", "A Sokoban in the browser, with several levels."),
   ]),
 ],
},
{
 "slug": "cybersecurite", "cat": "debuts", "title": ("Vidéo cybersécurité", "Cybersecurity video"),
 "tagline": ("Quatre bonnes pratiques à avoir en informatique, en vidéo.", "Four good security habits, on video (in French)."),
 "tags": ["Video", "Security"],
 "cover": "cyber",
 "youtube": ("GmlFrIodFdc", "wide", "cyber"),
 "facts": [(("Format", "Format"), ("Vidéo de prévention", "Prevention video, in French"))],
 "sections": [
   (("Le projet", "The project"), [
     ("Une vidéo de prévention informatique qui présente quatre bonnes pratiques.",
      "A prevention video presenting four good computing habits."),
   ]),
 ],
},
]

# --- Accueil et parcours --------------------------------------------------

ROLE = ("Master 2 Informatique, jeux vidéo · Gamagora, Lyon 2",
        "Computer Science Master's, game development · Gamagora, Lyon 2")
PITCH = ("Je développe des jeux et des logiciels : gameplay, outils et IA.",
         "I build games and software: gameplay, tools and AI.")
ABOUT = [
 ("Je m'appelle Steven Grenier, j'ai 23 ans. Après un BUT à La Réunion, j'étudie aujourd'hui le développement de jeux vidéo à Lyon 2, au sein de Gamagora.",
  "I'm Steven Grenier, 23. After a technology degree on Réunion Island, I now study game development at Lyon 2, in the Gamagora programme."),
 ("J'aime concevoir des systèmes solides et faciles à maintenir. En alternance chez Live Vendor, j'ai travaillé en full-stack sur le back-office et une application mobile. Aujourd'hui, je veux mettre ces compétences au service du jeu vidéo.",
  "I enjoy building solid, maintainable systems. During a work-study year at Live Vendor, I worked full-stack on the back office and a mobile app. Today I want to bring those skills to games."),
]
QUOTE = ("L'informatique est une science des fainéants qui travaillent beaucoup.",
         "Computer science is a lazy person's science… that requires a lot of work.")

SKILLS = [
 (("Langages", "Languages"), ["C", "C++", "C#", "Python", "Java", "GDScript", "SQL"]),
 (("Moteurs", "Engines"), ["Unreal Engine", "Unity", "Godot"]),
 (("Web", "Web"), ["HTML", "CSS", "JavaScript", "PHP"]),
 (("Outils", "Tools"), ["Git / GitHub", "Blender", "Visual Studio", "VS Code", "Ubuntu (Bash)", "RStudio", "Jupyter"]),
]
SPOKEN = [("Français : langue maternelle", "French: native"),
          ("Anglais : B2 – C1", "English: B2 – C1"),
          ("Espagnol : quelques notions", "Spanish: basics")]

EDUCATION = [
 ("2025 – 2027", ("Master 2 Informatique, jeux vidéo (Gamagora)", "Master's year 2, Computer Science, games (Gamagora)"), "Université Lyon 2"),
 ("2024 – 2025", ("Master 1 Informatique", "Master's year 1, Computer Science"), "Université Lyon 2"),
 ("2023 – 2024", ("Bachelor Concepteur développeur d'applications", "Bachelor's, Application Designer and Developer"), "Doranco, Lyon"),
 ("2023 – 2024", ("Formation Java", "Java course"), "Codecademy"),
 ("2021 – 2023", ("BUT Réseaux et télécommunications", "Technology degree, Networks and Telecommunications"), "Université de La Réunion"),
 ("2018 – 2021", ("Bac général, mention Bien (maths, NSI, maths expertes)", "French baccalaureate with honours (maths, computer science)"), "Lycée Roland Garros, Le Tampon"),
]

JOB = {
 "title": ("Développeur full-stack en alternance", "Full-stack developer (work-study)"),
 "place": "Live Vendor",
 "url": "https://live-vendor.com",
 "years": "2023 – 2024",
 "intro": ("J'ai travaillé en PHP, JavaScript et SQL, sur les outils internes de la start-up et sur une application mobile reliée aux mêmes données.",
           "I worked in PHP, JavaScript and SQL on the start-up's internal tools and on a mobile app sharing the same data."),
 "done": [
   (("Back-office", "Back office"), ("Pages internes, CRUD, vues de données, formulaires et validation.", "Internal pages, CRUD, data views, forms and validation.")),
   (("Application mobile", "Mobile app"), ("Fonctionnalités connectées aux données du back-office.", "Features connected to back-office data.")),
   (("Base de données", "Database"), ("Requêtes SQL, cohérence des données, débogage.", "SQL queries, data consistency, debugging.")),
   (("Équipe", "Teamwork"), ("Retours utilisateurs et débogage en conditions réelles.", "User feedback and real-world debugging.")),
 ],
}

# Carrousel de l'accueil : (projet, image)
FEATURED = [
    ("aethra", "aethra-camp"),
    ("mage-survivor", "mageweb-jeu"),
    ("grandmas-home", thumb("RpZFyioL7S0")),
    ("misty-vr", "misty"),
    ("quoridor", "quoridor"),
    ("aqo-module", thumb("yQlkCb0VG6c")),
]

# Couleur de chaque projet, reprise de ses images (texte blanc lisible dessus).
COLORS = {
    "aethra": "#8f2f08", "mage-survivor": "#24442b", "misty-vr": "#15296a",
    "lampadaire-horror": "#4a5263", "grandmas-home": "#99410a", "eco-campus": "#1f6440",
    "quoridor": "#8c2432", "boid3d": "#1b1440", "algo-genetique": "#0f525c",
    "geometrie-3d": "#661b58", "aqo-module": "#0a548c", "bataille-navale": "#2f4d66",
    "sokoban": "#6f1d6c", "cybersecurite": "#12294a",
}

# Logos des compétences : bibliothèque Devicon (licence MIT), version figée.
DEVICON = "https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons"
ICONS = {
    "C": "c/c-original", "C++": "cplusplus/cplusplus-original", "C#": "csharp/csharp-original",
    "Python": "python/python-original", "Java": "java/java-original", "GDScript": "godot/godot-original",
    "SQL": "mysql/mysql-original", "Unreal Engine": "unrealengine/unrealengine-original",
    "Unity": "unity/unity-original", "Godot": "godot/godot-original", "HTML": "html5/html5-original",
    "CSS": "css3/css3-original", "JavaScript": "javascript/javascript-original", "PHP": "php/php-original",
    "Git / GitHub": "github/github-original", "Blender": "blender/blender-original",
    "Visual Studio": "visualstudio/visualstudio-original", "VS Code": "vscode/vscode-original",
    "Ubuntu (Bash)": "ubuntu/ubuntu-original", "RStudio": "rstudio/rstudio-original",
    "Jupyter": "jupyter/jupyter-original",
}
# Drapeaux des langues parlées, dans le même ordre que SPOKEN.
SPOKEN_FLAGS = ["flag-fr.png", "flag-en.png", "flag-es.svg"]

# Période de chaque projet (début et fin dans Git ; à défaut, date du CV ou de la vidéo).
DATES = {
    "aethra": ("Depuis octobre 2026", "Since October 2026"),
    "mage-survivor": ("Octobre 2026", "October 2026"),
    "misty-vr": ("Novembre 2025 – janvier 2026", "November 2025 – January 2026"),
    "lampadaire-horror": ("Novembre – décembre 2025", "November – December 2025"),
    "grandmas-home": ("Mai 2026", "May 2026"),
    "eco-campus": ("2025", "2025"),
    "quoridor": ("Novembre – décembre 2025", "November – December 2025"),
    "boid3d": ("Décembre 2025", "December 2025"),
    "algo-genetique": ("Janvier 2026", "January 2026"),
    "geometrie-3d": ("Octobre 2025 – janvier 2026", "October 2025 – January 2026"),
    "aqo-module": ("Depuis septembre 2026", "Since September 2026"),
    "bataille-navale": ("Janvier 2023", "January 2023"),
    "sokoban": ("Février 2022 – janvier 2023", "February 2022 – January 2023"),
    "cybersecurite": ("Octobre 2021", "October 2021"),
}

# Date de mise en ligne de chaque vidéo YouTube.
VIDEO_DATES = {
    "w8pcjX7FLN4": "2026-11-28", "RpZFyioL7S0": "2026-05-05", "yQlkCb0VG6c": "2026-10-03",
    "bvIAjSrV-1o": "2026-01-09", "TBVMe6HLxjs": "2025-12-10", "N2tdTi9fh-o": "2025-12-30",
    "ysr2a1vcDJ0": "2026-02-03", "Lzc0VR3Tk2E": "2023-01-23", "GmlFrIodFdc": "2021-10-22",
}

# Genre de chaque projet (menu « Genre » de l'accueil).
GENRES = {
    "aethra": ("Survivor", "Survivor"), "mage-survivor": ("Survivor", "Survivor"),
    "quoridor": ("Stratégie et puzzle", "Strategy and puzzle"),
    "misty-vr": ("Narratif", "Narrative"), "lampadaire-horror": ("Plateforme", "Platformer"),
    "grandmas-home": ("Party game", "Party game"), "eco-campus": ("Serious game", "Serious game"),
    "boid3d": ("Simulation", "Simulation"), "algo-genetique": ("Simulation", "Simulation"),
    "geometrie-3d": ("Rendu 3D", "3D rendering"), "aqo-module": ("Outil", "Tool"),
    "bataille-navale": ("Stratégie et puzzle", "Strategy and puzzle"),
    "sokoban": ("Stratégie et puzzle", "Strategy and puzzle"), "cybersecurite": ("Vidéo", "Video"),
}

# Pour trier par date : dernier mois travaillé (les projets en cours passent en tête).
SORT_DATES = {
    "aethra": "2026-11-30", "aqo-module": "2026-11-29", "mage-survivor": "2026-10-12",
    "grandmas-home": "2026-05-06", "algo-genetique": "2026-01-31", "geometrie-3d": "2026-01-22",
    "misty-vr": "2026-01-09", "boid3d": "2025-12-30", "quoridor": "2025-12-13",
    "lampadaire-horror": "2025-12-11", "eco-campus": "2025-06-01", "bataille-navale": "2023-01-23",
    "sokoban": "2023-01-22", "cybersecurite": "2021-10-22",
}
