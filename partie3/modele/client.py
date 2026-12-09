"""
Modele - Classe Client.

Le client ne contient que ses donnees. Les scenarios (se garer, reprendre
la voiture) sont des fonctions du dossier controleur.

@author: Yao AMETOWOSSI - Audrey BONTE
"""


class Client:
    """Un client : non abonne, abonne ou super abonne selon son abonnement."""

    def __init__(self, nom, voiture, abonnement=None):
        self.nom = nom
        self.voiture = voiture
        self.abonnement = abonnement
        self.services = []
        self.mode_paiement = None
        self.ticket = None

    def est_abonne(self):
        """Vrai si le client possede un abonnement."""
        return self.abonnement is not None

    def est_super_abonne(self):
        """Vrai si le client possede un abonnement de type pack garantie."""
        return self.abonnement is not None and self.abonnement.est_pack_gar