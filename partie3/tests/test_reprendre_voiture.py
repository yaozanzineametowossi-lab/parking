"""
Tests unitaires de la fonctionnalite Reprendre la voiture.

@author: Yao AMETOWOSSI - Audrey BONTE
"""

import unittest

from modele.voiture import Voiture
from modele.abonnement import Abonnement
from modele.client import Client
from modele.parking import Parking
from controleur.se_garer import se_garer
from controleur.reprendre_voiture import (reprendre_voiture, MSG_AUCUN_TICKET,
                                          MSG_TICKET_INCONNU, MSG_TICKET_UTILISE)


class TestReprendreVoiture(unittest.TestCase):

    def setUp(self):
        # Parking neuf pour chaque test : 1 niveau, 2 places
        self.parking = Parking(1, 2, 5.0, 2.0)
        self.pack = Abonnement("Pack garantie", 120.0, est_pack_gar=True)
        self.alice = Client("Alice", Voiture("AA-111-AA", 1.5, 4.2))
        self.bob = Client("Bob", Voiture("BB-222-BB", 1.6, 4.4))

    def test_ticket_valide(self):
        se_garer(self.alice, self.parking)
        msg = reprendre_voiture(self.alice, self.parking)
        self.assertEqual(msg, "Voiture AA-111-AA rendue. Place A1 de nouveau disponible")
        self.assertEqual(self.parking.nb_places_libres(), 2)
        self.assertFalse(self.alice.voiture.est_dans_parking)
        self.assertIn("T1", self.parking.tickets_utilises)

    def test_ticket_deja_utilise(self):
        se_garer(self.alice, self.parking)
        reprendre_voiture(self.alice, self.parking)
        msg = reprendre_voiture(self.alice, self.parking)
        self.assertEqual(msg, MSG_TICKET_UTILISE)
        self.assertEqual(self.parking.nb_places_libres(), 2)

    def test_aucun_ticket(self):
        msg = reprendre_voiture(self.alice, self.parking)
        self.assertEqual(msg, MSG_AUCUN_TICKET)

    def test_ticket_inconnu(self):
        self.alice.ticket = "T99"
        msg = reprendre_voiture(self.alice, self.parking)
        self.assertEqual(msg, MSG_TICKET_INCONNU)

    def test_la_place_des_autres_clients_reste_occupee(self):
        se_garer(self.alice, self.parking)
        se_garer(self.bob, self.parking)
        reprendre_voiture(self.alice, self.parking)
        self.assertEqual(self.parking.nb_places_libres(), 1)
        self.assertTrue(self.bob.voiture.est_dans_parking)
        self.assertFalse(self.parking.places[1].est_libre)

    def test_place_liberee_est_reutilisee(self):
        se_garer(self.alice, self.parking)
        se_garer(self.bob, self.parking)
        reprendre_voiture(self.alice, self.parking)
        chloe = Client("Chloe", Voiture("CC-333-CC", 1.5, 4.0))
        msg = se_garer(chloe, self.parking)
        self.assertEqual(msg, "Ticket T3 : place A1")

    def test_super_abonne_reprend_sa_voiture(self):
        david = Client("David", Voiture("DD-444-DD", 1.5, 4.0), abonnement=self.pack)
        se_garer(david, self.parking)
        msg = reprendre_voiture(david, self.parking)
        self.assertEqual(msg, "Voiture DD-444-DD rendue (place garantie)")
        self.assertFalse(david.voiture.est_dans_parking)
        self.assertEqual(self.parking.nb_places_libres(), 2)

    def test_super_abonne_voiture_absente(self):
        david = Client("David", Voiture("DD-444-DD", 1.5, 4.0), abonnement=self.pack)
        msg = reprendre_voiture(david, self.parking)
        self.assertEqual(msg, "La voiture DD-444-DD n'est pas dans le parking")

    def test_client_devenu_super_abonne_libere_sa_place(self):
        # Eve s'abonne au pack garantie en se garant : elle a un ticket et une place
        eve = Client("Eve", Voiture("EE-555-EE", 1.5, 4.0))
        se_garer(eve, self.parking, choix_abonnement=self.pack)
        self.assertEqual(self.parking.nb_places_libres(), 1)
        reprendre_voiture(eve, self.parking)
        self.assertEqual(self.parking.nb_places_libres(), 2)
        self.assertFalse(eve.voiture.est_dans_parking)


if __name__ == "__main__":
    unittest.main()