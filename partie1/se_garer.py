"""
Parking - Fonctionnalite : Se garer.

Cette version suit uniquement le diagramme d'activite "Se garer" :
    recuperer les infos de la voiture -> statut du client
    -> [super abonne]     : actionner le teleporteur
    -> [non super abonne] : chercher une place
          -> [aucune place]  : afficher un message
          -> [place trouvee] : [abonne]     proposer les services
                               [non abonne] mode de paiement + abonnements
                               puis delivrer le ticket et actionner le teleporteur

@author: Yao AMETOWOSSI - - Audrey BONTE

Implémentation de la fonctionnalité "Se garer" pour un parking, avec gestion des clients
Avec des tests unitaires pour vérifier le bon fonctionnement de la fonctionnalité.

"""

MSG_AUCUNE_PLACE = "Aucune place disponible pour votre vehicule"


class Voiture:
    """Une voiture avec son immatriculation et ses dimensions."""

    def __init__(self, immatriculation, hauteur, longueur):
        self.immatriculation = immatriculation
        self.hauteur = hauteur
        self.longueur = longueur
        self.est_dans_parking = False


class Place:
    """Une place du parking, identifiee par son niveau et son numero."""

    def __init__(self, numero, niveau, longueur, hauteur):
        self.numero = numero
        self.niveau = niveau
        self.longueur = longueur
        self.hauteur = hauteur
        self.est_libre = True
        self.voiture = None

    def id_place(self):
        """Identifiant unique : niveau + numero (ex : A1)."""
        return self.niveau + str(self.numero)

    def convient_a(self, voiture):
        """Vrai si la place est libre et assez grande pour la voiture."""
        return (self.est_libre
                and self.longueur >= voiture.longueur
                and self.hauteur >= voiture.hauteur)


class Abonnement:
    """Une formule d'abonnement (le pack garantie donne le statut super abonne)."""

    def __init__(self, libelle, prix, est_pack_gar=False):
        self.libelle = libelle
        self.prix = prix
        self.est_pack_gar = est_pack_gar


class Parking:
    """Le parking : un ensemble de places, des abonnements et les tickets delivres."""

    def __init__(self, nb_niveaux, nb_places_par_niveau, longueur_place, hauteur_place):
        self.places = []
        self.abonnements = []
        self.tickets = []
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
        return self.abonnement is not None

    def est_super_abonne(self):
        return self.abonnement is not None and self.abonnement.est_pack_gar

    def entrer_parking(self, parking, mode_paiement="CB",
                       choix_abonnement=None, choix_services=None):
        """
        Deroule le diagramme "Se garer" et renvoie un message.
        Les reponses du client aux questions de la borne sont des parametres :
            mode_paiement    : "CB" ou "ESPECES" (client non abonne)
            choix_abonnement : un Abonnement ou None (client non abonne)
            choix_services   : liste de services (client abonne)
        """
        # Recuperer les infos de la voiture
        voiture = self.voiture

        # Branche [client super abonne] : on actionne directement le teleporteur
        if self.est_super_abonne():
            voiture.est_dans_parking = True
            return "Place garantie pour la voiture " + voiture.immatriculation

        # Branche [client non super abonne] : chercher si une place est disponible
        place = parking.rechercher_place(voiture)

        # [aucune place] : afficher un message et terminer
        if place is None:
            return MSG_AUCUNE_PLACE

        # [une place trouvee] : demander si le client est abonne
        if self.est_abonne():
            # Client abonne : proposer la liste des services et recuperer le choix
            self.services = choix_services or []
        else:
            # Client non abonne : demander le mode de paiement
            if mode_paiement not in ("CB", "ESPECES"):
                return "Mode de paiement invalide"
            self.mode_paiement = mode_paiement
            # Proposer les abonnements et recuperer le choix (le client peut refuser)
            if choix_abonnement is not None:
                self.abonnement = choix_abonnement

        # Delivrer le ticket
        parking.tickets.append("T" + str(len(parking.tickets) + 1))
        self.ticket = parking.tickets[-1]

        # Actionner le teleporteur : la voiture occupe la place
        place.est_libre = False
        place.voiture = voiture
        voiture.est_dans_parking = True

        return "Ticket " + self.ticket + " : place " + place.id_place()


# ---------------------------------------------------------------------------
# Tests : lancer le fichier avec "python se_garer.py"
# ---------------------------------------------------------------------------

def tester():
    # Parking de 2 places (1 niveau)
    parking = Parking(1, 2, 5.0, 2.0)
    mensuel = Abonnement("Mensuel", 50.0)
    pack = Abonnement("Pack garantie", 120.0, est_pack_gar=True)

    # Test 1 : client non abonne qui refuse les abonnements
    alice = Client("Alice", Voiture("AA-111-AA", 1.5, 4.2))
    msg = alice.entrer_parking(parking, mode_paiement="CB")
    assert msg == "Ticket T1 : place A1", msg
    assert parking.nb_places_libres() == 1
    assert alice.voiture.est_dans_parking
    assert not alice.est_abonne()
    print("Test 1 ok :", msg)

    # Test 2 : client abonne qui choisit un service
    bob = Client("Bob", Voiture("BB-222-BB", 1.6, 4.4), abonnement=mensuel)
    msg = bob.entrer_parking(parking, choix_services=["Entretien"])
    assert msg == "Ticket T2 : place A2", msg
    assert bob.services == ["Entretien"]
    assert parking.nb_places_libres() == 0
    print("Test 2 ok :", msg)

    # Test 3 : parking plein pour un client non abonne
    chloe = Client("Chloe", Voiture("CC-333-CC", 1.5, 4.0))
    msg = chloe.entrer_parking(parking)
    assert msg == MSG_AUCUNE_PLACE, msg
    assert not chloe.voiture.est_dans_parking
    assert chloe.ticket is None
    print("Test 3 ok :", msg)

    # Test 4 : super abonne, meme si le parking est plein
    david = Client("David", Voiture("DD-444-DD", 1.5, 4.0), abonnement=pack)
    msg = david.entrer_parking(parking)
    assert david.voiture.est_dans_parking
    assert parking.nb_places_libres() == 0
    print("Test 4 ok :", msg)

    # Test 5 : client non abonne qui accepte un abonnement
    parking2 = Parking(1, 1, 5.0, 2.0)
    eve = Client("Eve", Voiture("EE-555-EE", 1.5, 4.0))
    eve.entrer_parking(parking2, mode_paiement="ESPECES", choix_abonnement=mensuel)
    assert eve.est_abonne()
    assert eve.mode_paiement == "ESPECES"
    print("Test 5 ok : abonnement souscrit")

    # Test 6 : voiture trop haute pour toutes les places
    parking3 = Parking(1, 2, 5.0, 2.0)
    frank = Client("Frank", Voiture("FF-666-FF", 2.5, 4.0))
    assert frank.entrer_parking(parking3) == MSG_AUCUNE_PLACE
    assert parking3.nb_places_libres() == 2
    print("Test 6 ok : voiture trop haute refusee")

    print("Tous les tests sont passes")


if __name__ == "__main__":
    tester()