"""
Modele - Classe Abonnement.

@author: Yao AMETOWOSSI - Audrey BONTE
"""


class Abonnement:
    """Une formule d'abonnement (le pack garantie donne le statut super abonne)."""

    def __init__(self, libelle, prix, est_pack_gar=False):
        self.libelle = libelle
        self.prix = prix
        self.est_pack_gar = est_pack_gar