"""
Modele - Classe Parking.

@author: Yao AMETOWOSSI - Audrey BONTE
"""

from modele.place import Place


class Parking:
    """Le parking : un ensemble de places, des abonnements et les tickets delivres."""

    def __init__(self, nb_niveaux, nb_places_par_niveau, longueur_place, hauteur_place):
        self.places = []
        self.abonnements = []
        self.tickets = []               # tous les tickets delivres
        self.tickets_utilises = []      # tickets deja utilises a la sortie
        # Creation des places : niveaux A, B, C... et numeros a partir de 1
        for i in range(nb_niveaux):
            niveau = chr(ord("A") + i)
            for numero in range(1, nb_places_par_niveau + 1):
                self.places.append(Place(numero, niveau, longueur_place, hauteur_place))

    def nb_places_libres(self):
        """Nombre de places libres dans tout le parking."""
        nb = 0
        for place in self.places:
            if place.est_libre:
                nb += 1
        return nb

    def rechercher_place(self, voiture):
        """Premiere place adaptee a la voiture, ou None s'il n'y en a pas."""
        for place in self.places:
            if place.convient_a(voiture):
                return place
        return None

    def delivrer_ticket(self):
        """Cree un nouveau ticket (T1, T2, ...), le memorise et le renvoie."""
        ticket = "T" + str(len(self.tickets) + 1)
        self.tickets.append(ticket)
        return ticket

    def trouver_place(self, ticket):
        """Place occupee par la voiture de ce ticket, ou None."""
        for place in self.places:
            if place.ticket == ticket:
                return place
        return None

    def liberer_place(self, ticket):
        """
        Libere la place du ticket et marque le ticket comme utilise
        (usage unique). Renvoie la place liberee.
        """
        place = self.trouver_place(ticket)
        place.liberer()
        self.tickets_utilises.append(ticket)
        return place
