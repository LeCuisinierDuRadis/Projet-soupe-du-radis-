# -*- coding: utf-8 -*-
"""
Projet soupe du radis — code FICTIF et BLAGUE.

Ce fichier ne fait pas vraiment de la soupe : c'est la conception
de la soupe écrite comme si on écrivait du code Python.
"""


def create_soupe(restes_de_la_veille, radis):
    """Initialise la soupe avec les restes de la veille et le radis."""
    soupe = list(restes_de_la_veille) + [radis]
    print("Soupe initialisée avec les restes de la veille.")
    return soupe


def gouter_par_le_chef(soupe):
    """Le chef goûte la soupe et dit s'il la trouve assez épicée."""
    avis = input("Selon le chef, la soupe est-elle assez épicée ? (oui/non) : ")
    return avis.strip().lower() == "oui"


def servir_la_soupe(soupe):
    """Tant que la soupe n'est pas assez épicée selon le chef..."""
    while not gouter_par_le_chef(soupe):
        soupe.append("10 g de poivre")
        print("Pas assez épicé selon le chef : on rajoute 10 g de poivre !")
    print("Enfin ! La soupe est assez épicée selon le chef. Servez !")
    return soupe


if __name__ == "__main__":
    restes_de_la_veille = ["eau", "un peu de tout ce qui traînait"]
    soupe = create_soupe(restes_de_la_veille, "radis")
    soupe = servir_la_soupe(soupe)
    print("Soupe finale :", " + ".join(soupe))
