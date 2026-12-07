"""Met à jour clubs.html et interclubs.html à partir du site de la FFE.

Usage (depuis le dossier echecs44) :  python outils/maj_ffe.py

Le script lit la liste des clubs du Comité 44 puis les équipes de chaque club,
et réécrit uniquement la partie située entre <!-- FFE:DEBUT --> et <!-- FFE:FIN -->
dans les deux pages. Le reste des pages peut être modifié librement.
À relancer en début de saison, une fois les équipes inscrites sur le site fédéral.
"""

import datetime
import html
import re
import sys
import time
import unicodedata
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FFE_LECTURE = "http://www.echecs.asso.fr/"   # pour télécharger
FFE_LIEN = "https://www.echecs.asso.fr/"     # pour les liens affichés
COMITE = "44"

# La FFE écrit les communes en majuscules sans accents.
COMMUNES = {
    "AIGREFEUILLE SUR MAINE": "Aigrefeuille-sur-Maine",
    "CHATEAUBRIANT": "Châteaubriant",
    "GETIGNE": "Gétigné",
    "GUERANDE": "Guérande",
    "LE GAVRE": "Le Gâvre",
    "REZE": "Rezé",
    "SAINT HERBLAIN": "Saint-Herblain",
    "SAINT NAZAIRE": "Saint-Nazaire",
    "SUCE SUR ERDRE": "Sucé-sur-Erdre",
}
NOMS_CLUBS = {
    "REZE ECHECS": "Rezé Échecs",
    "ORVAULT ECHECS CLUB": "Orvault Échecs Club",
}

# Ordre d'affichage : (titre de section, [(compétition FFE, division FFE, libellé affiché)]).
# Une division absente de cette liste (nouvelle appellation, etc.) atterrit dans « Autres divisions ».
SECTIONS = [
    ("Nationaux", [
        ("Interclubs", "Top 12", "Top 12"),
        ("Interclubs", "Nationale 1", "Nationale 1"),
        ("Interclubs", "Nationale 2", "Nationale 2"),
        ("Interclubs", "Nationale 3", "Nationale 3"),
        ("Interclubs", "Nationale 4", "Nationale 4"),
    ]),
    ("Régional et départemental", [
        ("Ligue des Pays de la Loire", "Pays de la Loire 1", "Régionale — Pays de la Loire 1"),
        ("Ligue des Pays de la Loire", "Pays de la Loire 2", "Régionale — Pays de la Loire 2"),
        ("Ligue des Pays de la Loire", "Loire Atlantique 1", "Départementale 1"),
        ("Ligue des Pays de la Loire", "Loire Atlantique 2", "Départementale 2"),
    ]),
    ("Féminins", [
        ("Interclubs Feminins", "Top 12 F", "Top 12 Féminin"),
        ("Interclubs Feminins", "Nationale 1 F", "Nationale 1 Féminine"),
        ("Interclubs Feminins", "Nationale 2 F", "Nationale 2 Féminine"),
    ]),
    ("Jeunes", [
        ("Interclubs Jeunes", "Top Jeunes", "Top Jeunes"),
        ("Interclubs Jeunes", "Nationale I", "Nationale 1 Jeunes"),
        ("Interclubs Jeunes", "Nationale II", "Nationale 2 Jeunes"),
        ("Ligue des Pays de la Loire", "Nationale III Jeunes", "Nationale 3 Jeunes"),
        ("Ligue des Pays de la Loire", "Loire Atlantique 1 Jeunes", "Départementale 1 Jeunes"),
        ("Ligue des Pays de la Loire", "Loire Atlantique 2 Jeunes", "Départementale 2 Jeunes"),
    ]),
]


def tri(valeur):
    """Clé de tri alphabétique qui ignore accents et majuscules (Gétigné avant Guérande)."""
    return unicodedata.normalize("NFD", valeur).encode("ascii", "ignore").decode().lower()


# Noms affichés des coupes, dans l'ordre de la page. Les autres coupes suivent avec leur nom FFE.
COUPES = {
    "Coupe de France": "Coupe de France",
    "Coupe Jean-Claude Loubatiere": "Coupe Loubatière",
}


def telecharger(chemin):
    requete = urllib.request.Request(FFE_LECTURE + chemin, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(requete, timeout=30) as reponse:
        return reponse.read().decode("utf-8", errors="replace")


def texte(cellule):
    return html.unescape(re.sub(r"<.*?>", "", cellule)).replace("\xa0", " ").strip()


def lire_clubs():
    page = telecharger(f"ListeClubs.aspx?Action=CLUBCOMITE&ComiteRef={COMITE}")
    clubs = []
    for ligne in re.findall(r"<tr height=20px.*?</tr>", page, re.S):
        td = re.findall(r"<td[^>]*>(.*?)</td>", ligne, re.S)
        commune = texte(td[1]).upper()
        nom = texte(td[2])
        site = re.search(r"href=['\"]?([^'\" >]+)", td[-1])
        clubs.append({
            "ref": re.search(r"Ref=(\d+)", td[2]).group(1),
            "nom": NOMS_CLUBS.get(nom, nom),
            "commune": COMMUNES.get(commune, commune.title()),
            "site": site.group(1) if site else "",
        })
    return sorted(clubs, key=lambda c: (tri(c["commune"]), tri(c["nom"])))


def lire_equipes(club):
    page = telecharger(f"ListeEquipes.aspx?ClubRef={club['ref']}")
    equipes = []
    for ligne in re.findall(r"<tr class=liste_(?:clair|fonce)>.*?</tr>", page, re.S):
        td = re.findall(r"<td[^>]*>(.*?)</td>", ligne, re.S)
        if len(td) < 4:
            continue
        equipe = re.search(r"Equipe=(\d+)", td[0])
        groupe = re.search(r"Groupe=(\d+)", td[3])
        equipes.append({
            "club": club,
            "nom": texte(td[0]),
            "equipe": equipe.group(1) if equipe else "",
            "competition": texte(td[1]),
            "division": texte(td[2]),
            "groupe": texte(td[3]),
            "groupe_ref": groupe.group(1) if groupe else "",
            "place": texte(td[4]) if len(td) > 4 else "",
        })
    return equipes


def e(valeur):
    return html.escape(valeur, quote=True)


def lien(url, libelle):
    return f'<a href="{e(url)}">{e(libelle)}</a>' if url else e(libelle)


def html_clubs(clubs, refs_avec_equipes):
    cartes = []
    for c in clubs:
        liens = [lien(f"{FFE_LIEN}FicheClub.aspx?Ref={c['ref']}", "Fiche FFE")]
        if c["site"]:
            liens.append(lien(c["site"], "Site du club"))
        if c["ref"] in refs_avec_equipes:
            liens.append(lien(f"interclubs.html?club={c['ref']}", "Équipes"))
        cartes.append(
            '    <div class="carte">\n'
            f'      <p class="ville">{e(c["commune"])}</p>\n'
            f'      <h3>{e(c["nom"])}</h3>\n'
            f'      <p class="liens">{" ".join(liens)}</p>\n'
            '    </div>'
        )
    return f'  <p class="note">{len(clubs)} clubs.</p>\n  <div class="grille">\n' + "\n".join(cartes) + "\n  </div>"


def est_coupe(t):
    return "Coupe" in t["competition"]


def tableau(titre, liste, entete_groupe="Groupe", avec_place=False):
    lignes = []
    for t in liste:
        url_equipe = f"{FFE_LIEN}ListeJoueurs.aspx?Action=EQUIPE&Equipe={t['equipe']}" if t["equipe"] else ""
        url_groupe = f"{FFE_LIEN}Equipes.aspx?Groupe={t['groupe_ref']}" if t["groupe_ref"] else ""
        cellules = [f"<td>{e(t['place'])}</td>"] if avec_place else []
        cellules += [
            f"<td>{lien(url_equipe, t['nom'])}</td>",
            f"<td>{e(t['club']['nom'])}</td>",
            f"<td>{lien(url_groupe, t['groupe'])}</td>",
        ]
        lignes.append(f'          <tr data-club="{t["club"]["ref"]}">{"".join(cellules)}</tr>')
    entetes = ("<th>Place</th>" if avec_place else "") + f"<th>Équipe</th><th>Club</th><th>{entete_groupe}</th>"
    return (
        f"  <section data-division>\n    <h3>{e(titre)}</h3>\n"
        '    <div class="tableau-defile">\n      <table>\n'
        f"        <thead><tr>{entetes}</tr></thead>\n"
        "        <tbody>\n" + "\n".join(lignes) + "\n        </tbody>\n      </table>\n    </div>\n  </section>"
    )


def bloc(titre, tableaux):
    return f"  <div data-division>\n  <h2>{e(titre)}</h2>\n" + "\n".join(tableaux) + "\n  </div>"


def numero_tour(division):
    """« 2e Tour - Dimanche… » → 2, pour ranger les tours de coupe dans l'ordre."""
    n = re.match(r"\d+", division)
    return (int(n.group()) if n else 999, tri(division))


def html_interclubs(clubs, equipes):
    championnats = [t for t in equipes if not est_coupe(t)]
    coupes = [t for t in equipes if est_coupe(t)]

    connues = {(comp, div) for _, divs in SECTIONS for comp, div, _ in divs}
    autres = sorted({(t["competition"], t["division"]) for t in championnats} - connues)
    sections = SECTIONS + ([("Autres divisions", [(c, d, f"{c} — {d}") for c, d in autres])] if autres else [])

    options = "\n".join(
        f'      <option value="{c["ref"]}">{e(c["nom"])} ({e(c["commune"])})</option>'
        for c in sorted(clubs, key=lambda c: tri(c["nom"]))
        if any(t["club"] is c for t in equipes)
    )
    morceaux = [
        '  <p class="filtre"><label for="filtre-club">Afficher le club : </label>\n'
        '    <select id="filtre-club">\n      <option value="">Tous les clubs</option>\n'
        f"{options}\n    </select></p>"
    ]
    for titre, divisions in sections:
        tableaux = []
        for comp, div, libelle in divisions:
            liste = sorted(
                (t for t in championnats if t["competition"] == comp and t["division"] == div),
                key=lambda t: (tri(t["groupe"]), tri(t["nom"])),
            )
            if liste:
                tableaux.append(tableau(libelle, liste))
        if tableaux:
            morceaux.append(bloc(titre, tableaux))

    # Coupes : un bloc par coupe, un tableau par tour ou phase.
    # Quand la FFE donne un classement (Loubatière), on trie par place.
    for comp in sorted({t["competition"] for t in coupes}, key=lambda c: (c not in COUPES, list(COUPES).index(c) if c in COUPES else 0, tri(c))):
        tableaux = []
        for div in sorted({t["division"] for t in coupes if t["competition"] == comp}, key=numero_tour):
            liste = [t for t in coupes if t["competition"] == comp and t["division"] == div]
            avec_place = all(t["place"].isdigit() for t in liste)
            liste.sort(key=(lambda t: int(t["place"])) if avec_place else (lambda t: tri(t["nom"])))
            tableaux.append(tableau(div, liste, "Résultats", avec_place))
        morceaux.append(bloc(COUPES.get(comp, comp), tableaux))

    morceaux.append(f'  <p class="note">Données issues du site de la FFE le {datetime.date.today():%d/%m/%Y}.</p>')
    return "\n".join(morceaux)


def remplacer(fichier, contenu):
    chemin = RACINE / fichier
    page = chemin.read_text(encoding="utf-8")
    motif = re.compile(r"(<!-- FFE:DEBUT[^>]*-->\n).*?\n?([ \t]*<!-- FFE:FIN -->)", re.S)
    if not motif.search(page):
        sys.exit(f"Marqueurs FFE:DEBUT / FFE:FIN introuvables dans {fichier}")
    chemin.write_text(motif.sub(lambda m: m.group(1) + contenu + "\n" + m.group(2), page), encoding="utf-8", newline="\n")


def main():
    clubs = lire_clubs()
    print(f"{len(clubs)} clubs trouvés")
    equipes = []
    for club in clubs:
        equipes += lire_equipes(club)
        time.sleep(1)  # on ménage le serveur de la FFE
    print(f"{sum(not est_coupe(t) for t in equipes)} équipes en championnat, {sum(est_coupe(t) for t in equipes)} engagements en coupe")
    refs = {t["club"]["ref"] for t in equipes}
    remplacer("clubs.html", html_clubs(clubs, refs))
    remplacer("interclubs.html", html_interclubs(clubs, equipes))
    print("clubs.html et interclubs.html mis à jour")


if __name__ == "__main__":
    main()
