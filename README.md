# echecs44.fr

Site du Comité du Jeu d'Échecs de Loire-Atlantique, en HTML statique.
Aucune installation : ouvrir `index.html` dans un navigateur pour voir le site.

| Fichier | Contenu |
|---|---|
| `index.html` | Accueil, calendrier de la saison, liens utiles |
| `clubs.html` | Clubs du département |
| `interclubs.html` | Équipes interclubs du département |
| `documents.html` | Comptes rendus et calendriers à télécharger (fichiers dans `documents/`) |
| `comite.html` | Bureau, responsables, contact |
| `style.css` | Mise en forme commune à toutes les pages |

## Mises à jour

- **Calendrier, bureau, textes** : modifier directement `index.html` ou `comite.html`.
- **Documents** : déposer le fichier dans `documents/comptes-rendus/` ou `documents/calendriers/`
  (nom sans espaces ni accents, commençant par la date), puis ajouter sa ligne dans `documents.html`
  en suivant le modèle en commentaire. Tout ce qui est poussé est public : pas de signatures ni de données personnelles.
- **Clubs et équipes** (en début de saison) : `python outils/maj_ffe.py`.
  Le script relit le site de la FFE et réécrit la liste entre les marqueurs
  `FFE:DEBUT` et `FFE:FIN` de `clubs.html` et `interclubs.html`. Le reste de ces pages se modifie à la main.
  Les coupes (Coupe de France tour par tour, Loubatière avec son classement) sont ajoutées en fin de page interclubs.
