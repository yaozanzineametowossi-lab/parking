"""
Point d'entree du projet Parking DreamPark.

Lancer depuis la racine du projet : python main.py
    1. execute tous les tests unitaires du dossier tests/
    2. lance une demonstration : on gare plusieurs voitures puis on les reprend

@author: Yao AMETOWOSSI - Audrey BONTE
"""

import unittest

from modele.voiture import Voiture
from modele.abonnement import Abonnement
from modele.client import Client
from modele.parking import Parking
from controleur.se_garer import se_garer
from controleur.reprendre_voiture import reprendre_voiture


def lancer_tests():
    """Execute les tests unitaires. Renvoie True si tout passe."""
    chargeur = unittest.TestLoader()
    # Les tests sont charges par leur nom de module (independant du dossier de lancement)
    suite = chargeur.loadTestsFromNames([
        "tests.test_modele",
        "tests.test_se_garer",
        "tests.test_reprendre_voiture",
    ])
    resultat = unittest.TextTestRunner(verbosity=2).run(suite)
    return resultat.wasSuccessful()


def afficher_etat(parking):
    """Affiche le nombre de places libres et l'etat de chaque place."""
    print("   Places libres :", parking.nb_places_libres())
    for place in parking.places:
        if place.est_libre:
            etat = "libre"
        else:
            etat = "occupee par " + place.voiture.immatriculation
        print("   ", place.id_place(), ":", etat)


def demonstration():
    """Gare plusieurs voitures puis les reprend."""
    # Parking de 3 places sur un niveau
    parking = Parking(1, 3, 5.0, 2.0)
    mensuel = Abonnement("Mensuel", 50.0)
    pack = Abonnement("Pack garantie", 120.0, est_pack_gar=True)

    alice = Client("Alice", Voiture("AA-111-AA", 1.5, 4.2))
    bob = Client("Bob", Voiture("BB-222-BB", 1.6, 4.4), abonnement=mensuel)
    david = Client("David", Voiture("DD-444-DD", 1.5, 4.0), abonnement=pack)
    chloe = Client("Chloe", Voiture("CC-333-CC", 1.5, 4.0))
    frank = Client("Frank", Voiture("FF-666-FF", 1.5, 4.0))

    print("=== ENTREES ===")
    print("Alice (non abonnee) :", se_garer(alice, parking))
    print("Bob (abonne)        :", se_garer(bob, parking, choix_services=["Entretien"]))
    print("David (super abonne):", se_garer(david, parking))
    print("Chloe (non abonnee) :", se_garer(chloe, parking))
    print("Frank (non abonne)  :", se_garer(frank, parking))
    afficher_etat(parking)

    print()
    print("=== SORTIES ===")
    print("Alice reprend sa voiture :", reprendre_voiture(alice, parking))
    afficher_etat(parking)
    print("Alice retente avec le meme ticket :", reprendre_voiture(alice, parking))
    print("Frank n'a jamais ete gare :", reprendre_voiture(frank, parking))
    print("David reprend sa voiture :", reprendre_voiture(david, parking))
    print("Bob reprend sa voiture :", reprendre_voiture(bob, parking))
    afficher_etat(parking)

    print()
    print("=== NOUVELLE ENTREE (la place liberee est reutilisee) ===")
    print("Frank (non abonne)  :", se_garer(frank, parking))
    afficher_etat(parking)


if __name__ == "__main__":
    print("=== TESTS UNITAIRES ===")
    tout_passe = lancer_tests()
    print()
    if tout_passe:
        print("=== DEMONSTRATION ===")
        demonstration()
    else:
        print("Des tests ont echoue : demonstration non lancee")