# echecs44.fr

Site du Comité du Jeu d'Échecs de Loire-Atlantique, en HTML statique : pas de base de données,
pas de compilation, pas de dépendance à installer.

Le site est publié par GitHub Pages à l'adresse **www.echecs44.fr** (fichier `CNAME`) :
tout ce qui est poussé sur la branche `main` est en ligne une ou deux minutes plus tard.

## Contenu

| Fichier | Contenu |
|---|---|
| `index.html` | Accueil, calendrier de la saison, liens utiles |
| `clubs.html` | Clubs du département |
| `interclubs.html` | Équipes interclubs du département |
| `documents.html` | Comptes rendus et calendriers à télécharger (fichiers dans `documents/`) |
| `comite.html` | Bureau, responsables, contact |
| `style.css` | Mise en forme commune à toutes les pages |
| `images/` | Logo, favicon, cachet du Comité |
| `polices/` | Polices League Spartan (titres) et Geist (texte), servies par le site |
| `outils/maj_ffe.py` | Mise à jour des clubs et équipes depuis le site de la FFE |
| `CNAME` | Nom de domaine pour GitHub Pages ; ne pas modifier ni supprimer |

## Installer le projet sur un nouvel ordinateur

Il faut seulement Git et un accès SSH à GitHub :

1. Créer une clé SSH (`ssh-keygen -t ed25519`) et ajouter la clé publique (`~/.ssh/id_ed25519.pub`)
   sur GitHub : *Settings → SSH and GPG keys → New SSH key*.
2. Cloner le dépôt :
   ```
   git clone git@github.com:dpellat/echecs44.git
   ```
3. Ouvrir le dossier `echecs44` dans VS Code.

Python 3 n'est nécessaire que pour `outils/maj_ffe.py`. Le script utilise seulement la
bibliothèque standard, il n'y a rien à installer avec `pip`.

## Voir le site en local

Ouvrir `index.html` dans un navigateur suffit. On peut aussi lancer un petit serveur depuis le
dossier du projet, qui se comporte comme le vrai site :

```
python3 -m http.server 8000      # Mac
python -m http.server 8000       # Windows
```

puis aller sur http://localhost:8000.

## Travailler à plusieurs endroits (PC Windows et Mac)

GitHub sert de référence entre les deux machines :

```
git pull                          # avant de commencer : récupérer le travail fait ailleurs
# ... modifications ...
git add -A
git commit -m "Ce qui a changé"
git push                          # à la fin : publier, et rendre disponible sur l'autre machine
```

Ne pas faire passer le dossier par OneDrive ou une clé USB : la synchronisation peut abîmer le
dossier caché `.git`.

## Mises à jour du contenu

- **Calendrier, bureau, textes** : modifier directement `index.html` ou `comite.html`.
- **Documents** : déposer le fichier dans `documents/comptes-rendus/` ou `documents/calendriers/`
  (dossiers à créer au premier document ; nom sans espaces ni accents, commençant par la date,
  par exemple `2026-09-22-comite-directeur.pdf`), puis ajouter sa ligne dans `documents.html`
  en suivant le modèle en commentaire.
  Tout ce qui est poussé est public : pas de signatures ni de données personnelles.
- **Clubs et équipes** (en début de saison, une fois les équipes inscrites sur le site fédéral) :
  ```
  python3 outils/maj_ffe.py        # Mac
  python outils/maj_ffe.py         # Windows
  ```
  Le script relit le site de la FFE et réécrit la liste entre les marqueurs
  `FFE:DEBUT` et `FFE:FIN` de `clubs.html` et `interclubs.html`. Le reste de ces pages se modifie à la main.
  Les coupes (Coupe de France tour par tour, Loubatière avec son classement) sont ajoutées en fin de page interclubs.
  Vérifier le résultat avec `git diff` avant de pousser.
