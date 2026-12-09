"""
Modele - Classe Place.

@author: Yao AMETOWOSSI - Audrey BONTE
"""


class Place:
    """Une place du parking, identifiee par son niveau et son numero."""

    def __init__(self, numero, niveau, longueur, hauteur):
        self.numero = numero
        self.niveau = niveau
        self.longueur = longueur
        self.hauteur = hauteur
        self.est_libre = True
        self.voiture = None         # voiture garee sur la place (None si libre)
        self.ticket = None          # ticket de la voiture garee (None si libre)

    def id_place(self):
        """Identifiant unique : niveau + numero (ex : A1)."""
        return self.niveau + str(self.numero)

    def convient_a(self, voiture):
        """Vrai si la place est libre et assez grande pour la voiture."""
        return (self.est_libre
                and self.longueur >= voiture.longueur
                and self.hauteur >= voiture.hauteur)

    def occuper(self, voiture, ticket):
        """La voiture est placee ici : la place retient la voiture et son ticket."""
        self.est_libre = False
        self.voiture = voiture
        self.ticket = ticket
        voiture.est_dans_parking = True

    def liberer(self):
        """La voiture quitte la place, qui redevient disponible."""
        self.voiture.est_dans_parking = False
        self.voiture = None
        self.ticket = None
        self.est_libre = True