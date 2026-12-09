"""
Modele - Classe Voiture.

@author: Yao AMETOWOSSI - Audrey BONTE
"""


class Voiture:
    """Une voiture avec son immatriculation et ses dimensions."""

    def __init__(self, immatriculation, hauteur, longueur):
        self.immatriculation = immatriculation
        self.hauteur = hauteur
        self.longueur = longueur
        self.est_dans_parking = False