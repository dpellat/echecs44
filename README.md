# echecs44.fr

Site du Comité du Jeu d'Échecs de Loire-Atlantique, en HTML statique.
Aucune installation : ouvrir `index.html` dans un navigateur pour voir le site.

| Fichier | Contenu |
|---|---|
| `index.html` | Accueil, calendrier de la saison, liens utiles |
| `clubs.html` | Clubs du département |
| `interclubs.html` | Équipes interclubs du département |
| `comite.html` | Bureau, responsables, contact |
| `style.css` | Mise en forme commune à toutes les pages |

## Mises à jour

- **Calendrier, bureau, textes** : modifier directement `index.html` ou `comite.html`.
- **Clubs et équipes** (en début de saison) : `python outils/maj_ffe.py`.
  Le script relit le site de la FFE et réécrit la liste entre les marqueurs
  `FFE:DEBUT` et `FFE:FIN` de `clubs.html` et `interclubs.html`. Le reste de ces pages se modifie à la main.
  Les coupes (Coupe de France tour par tour, Loubatière avec son classement) sont ajoutées en fin de page interclubs.
