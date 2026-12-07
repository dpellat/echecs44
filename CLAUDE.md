# CLAUDE.md

Site du Comité du Jeu d'Échecs de Loire-Atlantique (CDJE 44), en ligne sur https://www.echecs44.fr.
HTML statique, sans build ni dépendance. Le contenu et les commits sont en français.

## Publication

- Hébergé sur **GitHub Pages**, dépôt public `dpellat/echecs44`, branche `main`, racine du dépôt.
  **Chaque push sur `main` met le site en ligne** en une minute environ : ne pousser qu'avec l'accord de l'utilisateur.
- Le fichier `CNAME` (`www.echecs44.fr`) déclare le domaine à GitHub Pages : ne pas le supprimer ni le renommer.
- DNS chez Squarespace : 4 enregistrements A sur `@` (185.199.108.153 à 185.199.111.153) et un CNAME `www` → `dpellat.github.io`.
  `echecs44.fr` redirige vers `https://www.echecs44.fr`, et « Enforce HTTPS » est activé.
- Rien à voir avec le VPS ni le Caddyfile du projet Carquefou Échecs : ce site n'en dépend pas.

## Tout ce qui est poussé est public

Le dépôt et le site sont publics. Avant de publier un document (PV, compte rendu, calendrier), le lire en entier et signaler à l'utilisateur :
signatures manuscrites, données personnelles (téléphones, adresses, situations individuelles), notes internes ou décisions non finalisées,
et versions provisoires ou périmées. Ne rien publier sans son accord explicite. Un fichier à garder hors de git sur une machine
se met dans `.git/info/exclude` (local, non versionné).

## Structure

| Fichier | Rôle |
|---|---|
| `index.html` | Accueil : calendrier de la saison (écrit à la main), liens utiles |
| `clubs.html`, `interclubs.html` | Listes générées par `outils/maj_ffe.py` entre `<!-- FFE:DEBUT -->` et `<!-- FFE:FIN -->` ; le reste de ces pages se modifie à la main |
| `actualites.html` | Articles avec photos sur les événements du Comité ; photos dans `images/actualites/` ; modèle d'article en commentaire |
| `documents.html` | Comptes rendus et calendriers à télécharger ; fichiers dans `documents/comptes-rendus/` et `documents/calendriers/` ; modèle de ligne en commentaire |
| `comite.html` | Bureau, responsables, contact (`comite44echecs@gmail.com`) |
| `style.css` | Feuille commune ; couleurs en variables `:root` reprises de carquefou-echecs.fr |
| `polices/` | Geist et League Spartan hébergées localement (pas d'appel à Google Fonts, pour le RGPD) |
| `images/` | `logo.png` (cachet à fond transparent), `favicon.png`, `cachet-cdje44.jpg` (original) |

L'en-tête et le menu sont recopiés dans chaque page : toute modification du menu se fait dans les **six** fichiers HTML.

## Mises à jour courantes

- **Calendrier** : une ligne `<li><span class="date">…</span><span>…</span></li>` par événement dans `index.html`, ordre chronologique.
- **Actualités** : un `<article class="actu carte">` par événement dans `actualites.html`, plus récent en haut ;
  photos réduites à ~1600 px de large, nommées avec la date (`2027-01-15-cdj-1.jpg`), texte `alt` pour chacune.
  L'utilisateur a l'autorisation des parents pour les photos de jeunes ; signaler quand même tout nom ou donnée personnelle d'enfant dans le texte.
- **Documents** : nom de fichier sans espaces ni accents, préfixé par la date (`2026-09-22-comite-directeur.pdf`), plus récent en haut ;
  retirer la ligne « Aucun … pour le moment » de la section concernée.
- **Clubs et équipes** (début de saison, ou après chaque tour de Coupe de France) : `python outils/maj_ffe.py`
  (`python3` sur Mac). Le script lit le site de la FFE en `http://` et ménage le serveur (1 s entre requêtes).
  Il est idempotent : le relancer sans changement côté FFE ne modifie pas les fichiers.

## Vérifier un changement

Ouvrir la page dans un navigateur suffit. Pour une capture sans interface sous Windows :
`msedge.exe --headless --screenshot=… --window-size=1280,900 <url>` (lancer via PowerShell `Start-Process`).
Pour tester une largeur mobile, une page locale contenant des `<iframe>` de 375 px de large est fiable,
Edge en mode headless ne descendant pas sous ~500 px de fenêtre.

Sur le PC Windows de l'utilisateur, `curl` échoue en https vers echecs.asso.fr (certificat), alors que les navigateurs y accèdent normalement :
ce n'est pas un lien cassé.

## Points ouverts

- `comite.html` affiche le bureau élu le 6 septembre 2025 ; une élection à la présidence était prévue en octobre 2026. À faire confirmer avant toute modification.
- Calendrier de l'accueil : le TE du 20 mars 2027 est marqué « lieu à préciser » (Pornic d'après un calendrier provisoire, non confirmé),
  la finale TE du 23 mai aussi.
