# -*- coding: utf-8 -*-
"""
Plat du jour du radis — code FICTIF et BLAGUE (épisode 2).

Encore moins une vraie recette que la soupe du radis :
ici, la logique contredit carrément la physique de la cuisine. 🤡
"""

import datetime

# Référence ultime pour avoir un MAX d'épice 🌶️
PROJET_SOUPE_DU_RADIS = "https://github.com/LeCuisinierDuRadis/Projet-soupe-du-radis-"


def definir_le_plat():
    """Définit le plat du jour du radis."""
    plat = {
        "nom": "Plat du jour du radis",
        "viande": None,
        "carottes": [],
        "oignons": [],
        "accompagnement": None,
    }
    print("Plat du jour défini :", plat["nom"])
    return plat


def choisir_la_viande(viande):
    """Si trop de chair et pas assez d'os : on change la viande."""
    if viande["chair"] > viande["os"]:
        print("Trop de chair, pas assez d'os -> on change la viande !")
        viande = {"nom": "viande bien osseuse", "chair": 1, "os": 10, "poivre": 0}
    return viande


def cuisson_des_carottes(nb_carottes):
    """Si les carottes sont cuites : on les jette et on recommande.
    Tant que les carottes restent cuites, elles doivent sortir CRUES."""
    carottes = ["cuite"] * nb_carottes
    while any(c == "cuite" for c in carottes):
        print("Carottes cuites ! On les jette et on recommande...")
        carottes = ["crue"] * nb_carottes  # la nouvelle livraison arrive crue
    print("Carottes sorties crues, comme exigé.")
    return carottes


def initialiser_les_oignons(nb_oignons):
    """Initialise les oignons. Tant qu'ils ne sont pas assez gros,
    on recommande : il les faut GROS et CROQUANTS."""
    oignons = ["petit"] * nb_oignons
    while any(o == "petit" for o in oignons):
        print("Oignons pas assez gros -> on recommande !")
        oignons = ["gros et croquant"] * nb_oignons
    return oignons


def faire_les_tacos():
    """Cuisson des fajitas tant qu'elles ne sont pas croustillantes."""
    fajitas = "pas croustillante"
    while fajitas != "croustillante":
        print("Fajitas pas assez croustillantes : on continue la cuisson !")
        fajitas = "croustillante"
    print("Tacos prêts, fajitas bien croustillantes.")
    return "tacos"


def ajouter_coriandre_et_ananas(grammes_viande):
    """Coriandre et ananas dans un rapport 30 pour 1 par gramme de viande."""
    coriandre = 30 * grammes_viande
    ananas = 1 * grammes_viande
    print(f"Pour {grammes_viande} g de viande : {coriandre} g de coriandre "
          f"et {ananas} g d'ananas (rapport 30 pour 1).")
    return coriandre, ananas


def assaisonner_la_viande(viande):
    """Si la viande n'est pas assez épicée : on se réfère au projet
    soupe du radis pour avoir un MAX d'épice."""
    avis = input("La viande est-elle assez épicée selon le chef ? (oui/non) : ")
    while avis.strip().lower() != "oui":
        print("Pas assez épicé ! On se réfère au projet soupe du radis :",
              PROJET_SOUPE_DU_RADIS)
        viande["poivre"] = viande.get("poivre", 0) + 10
        print("+10 g de poivre (max d'épice, cf. soupe du radis) !")
        avis = input("La viande est-elle assez épicée selon le chef ? (oui/non) : ")
    return viande


if __name__ == "__main__":
    plat = definir_le_plat()
    plat["viande"] = choisir_la_viande(
        {"nom": "viande trop grasse", "chair": 100, "os": 2, "poivre": 0})
    plat["carottes"] = cuisson_des_carottes(3)
    plat["oignons"] = initialiser_les_oignons(2)
    if datetime.date.today().weekday() == 1:  # 1 = mardi
        plat["accompagnement"] = faire_les_tacos()
    else:
        print("Pas mardi : pas de tacos aujourd'hui.")
    ajouter_coriandre_et_ananas(plat["viande"]["chair"])
    plat["viande"] = assaisonner_la_viande(plat["viande"])
    print("Plat du jour servi :", plat)
