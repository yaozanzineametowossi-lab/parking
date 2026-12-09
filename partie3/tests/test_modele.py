"""
Tests unitaires des classes du modele : Voiture, Place, Parking, Client.

@author: Yao AMETOWOSSI - Audrey BONTE
"""

import unittest

from modele.voiture import Voiture
from modele.place import Place
from modele.abonnement import Abonnement
from modele.client import Client
from modele.parking import Parking


class TestVoiture(unittest.TestCase):

    def test_voiture_hors_parking_au_depart(self):
        voiture = Voiture("AA-111-AA", 1.5, 4.2)
        self.assertFalse(voiture.est_dans_parking)


class TestPlace(unittest.TestCase):

    def setUp(self):
        # Une place A1 de 5.0 de long et 2.0 de haut
        self.place = Place(1, "A", 5.0, 2.0)

    def test_id_place(self):
        self.assertEqual(self.place.id_place(), "A1")

    def test_place_libre_au_depart(self):
        self.assertTrue(self.place.est_libre)
        self.assertIsNone(self.place.voiture)
        self.assertIsNone(self.place.ticket)

    def test_convient_a_voiture_normale(self):
        self.assertTrue(self.place.convient_a(Voiture("AA-111-AA", 1.5, 4.2)))

    def test_convient_a_voiture_aux_dimensions_exactes(self):
        self.assertTrue(self.place.convient_a(Voiture("AA-111-AA", 2.0, 5.0)))

    def test_ne_convient_pas_voiture_trop_longue(self):
        self.assertFalse(self.place.convient_a(Voiture("AA-111-AA", 1.5, 6.0)))

    def test_ne_convient_pas_voiture_trop_haute(self):
        self.assertFalse(self.place.convient_a(Voiture("AA-111-AA", 2.5, 4.0)))

    def test_ne_convient_pas_si_occupee(self):
        self.place.occuper(Voiture("BB-222-BB", 1.5, 4.0), "T1")
        self.assertFalse(self.place.convient_a(Voiture("AA-111-AA", 1.5, 4.2)))

    def test_occuper(self):
        voiture = Voiture("AA-111-AA", 1.5, 4.2)
        self.place.occuper(voiture, "T1")
        self.assertFalse(self.place.est_libre)
        self.assertIs(self.place.voiture, voiture)
        self.assertEqual(self.place.ticket, "T1")
        self.assertTrue(voiture.est_dans_parking)

    def test_liberer(self):
        voiture = Voiture("AA-111-AA", 1.5, 4.2)
        self.place.occuper(voiture, "T1")
        self.place.liberer()
        self.assertTrue(self.place.est_libre)
        self.assertIsNone(self.place.voiture)
        self.assertIsNone(self.place.ticket)
        self.assertFalse(voiture.est_dans_parking)


class TestParking(unittest.TestCase):

    def setUp(self):
        # 2 niveaux de 3 places = 6 places
        self.parking = Parking(2, 3, 5.0, 2.0)
        self.voiture = Voiture("AA-111-AA", 1.5, 4.2)

    def test_creation_des_places(self):
        identifiants = []
        for place in self.parking.places:
            identifiants.append(place.id_place())
        self.assertEqual(identifiants, ["A1", "A2", "A3", "B1", "B2", "B3"])

    def test_toutes_les_places_libres_au_depart(self):
        self.assertEqual(self.parking.nb_places_libres(), 6)

    def test_nb_places_libres_apres_occupation(self):
        self.parking.places[0].occuper(self.voiture, "T1")
        self.assertEqual(self.parking.nb_places_libres(), 5)

    def test_rechercher_place_renvoie_la_premiere(self):
        place = self.parking.rechercher_place(self.voiture)
        self.assertEqual(place.id_place(), "A1")

    def test_rechercher_place_saute_les_places_occupees(self):
        self.parking.places[0].occuper(Voiture("BB-222-BB", 1.5, 4.0), "T1")
        place = self.parking.rechercher_place(self.voiture)
        self.assertEqual(place.id_place(), "A2")

    def test_rechercher_place_voiture_trop_haute(self):
        voiture_haute = Voiture("HH-999-HH", 2.5, 4.0)
        self.assertIsNone(self.parking.rechercher_place(voiture_haute))

    def test_rechercher_place_parking_plein(self):
        numero = 1
        for place in self.parking.places:
            place.occuper(Voiture("V" + str(numero), 1.5, 4.0), "T" + str(numero))
            numero += 1
        self.assertIsNone(self.parking.rechercher_place(self.voiture))
        self.assertEqual(self.parking.nb_places_libres(), 0)

    def test_delivrer_ticket_donne_des_tickets_differents(self):
        self.assertEqual(self.parking.delivrer_ticket(), "T1")
        self.assertEqual(self.parking.delivrer_ticket(), "T2")
        self.assertEqual(self.parking.tickets, ["T1", "T2"])

    def test_trouver_place(self):
        place = self.parking.places[0]
        place.occuper(self.voiture, "T1")
        self.assertIs(self.parking.trouver_place("T1"), place)

    def test_trouver_place_ticket_inconnu(self):
        self.assertIsNone(self.parking.trouver_place("T99"))

    def test_liberer_place(self):
        place = self.parking.places[0]
        place.occuper(self.voiture, "T1")
        place_liberee = self.parking.liberer_place("T1")
        self.assertIs(place_liberee, place)
        self.assertTrue(place.est_libre)
        self.assertIn("T1", self.parking.tickets_utilises)


class TestClient(unittest.TestCase):

    def setUp(self):
        self.voiture = Voiture("AA-111-AA", 1.5, 4.2)
        self.mensuel = Abonnement("Mensuel", 50.0)
        self.pack = Abonnement("Pack garantie", 120.0, est_pack_gar=True)

    def test_client_non_abonne(self):
        client = Client("Alice", self.voiture)
        self.assertFalse(client.est_abonne())
        self.assertFalse(client.est_super_abonne())

    def test_client_abonne(self):
        client = Client("Bob", self.voiture, abonnement=self.mensuel)
        self.assertTrue(client.est_abonne())
        self.assertFalse(client.est_super_abonne())

    def test_client_super_abonne(self):
        client = Client("David", self.voiture, abonnement=self.pack)
        self.assertTrue(client.est_abonne())
        self.assertTrue(client.est_super_abonne())


if __name__ == "__main__":
    unittest.main()