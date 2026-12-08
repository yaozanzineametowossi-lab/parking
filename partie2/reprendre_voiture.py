"""
Parking - Fonctionnalite : Reprendre la voiture (partie 2).

Principe : le client se presente a l'acces avec son ticket, le teleporteur
ramene sa voiture, la place est liberee et redevient disponible.

    -> [ticket valide]            : ramener la voiture, liberer la place
    -> [pas de ticket, super abonne] : rendre la voiture (place garantie)
    -> [sinon]                    : refuser et afficher la raison

Les classes necessaires (copiees de se_garer.py) permettent de garer des
voitures au lancement du fichier, puis de les reprendre.

Modifications par rapport a se_garer.py (voir les commentaires "PARTIE 2") :
    - Place.ticket          : retient le ticket de la voiture garee
    - Place.liberer()       : nouvelle methode
    - Parking.tickets_utilises, Parking.trouver_place(), Parking.liberer_place()
    - Client.reprendre_voiture()

@author: Yao AMETOWOSSI - Audrey BONTE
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
        self.ticket = None          # PARTIE 2 : ticket de la voiture garee ici

    def id_place(self):
        """Identifiant unique : niveau + numero (ex : A1)."""
        return self.niveau + str(self.numero)

    def convient_a(self, voiture):
        """Vrai si la place est libre et assez grande pour la voiture."""
        return (self.est_libre
                and self.longueur >= voiture.longueur
                and self.hauteur >= voiture.hauteur)

    def liberer(self):
        """PARTIE 2 : la voiture quitte la place, qui redevient disponible."""
        self.voiture.est_dans_parking = False
        self.voiture = None
        self.ticket = None
        self.est_libre = True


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
        self.tickets = []               # tous les tickets delivres
        self.tickets_utilises = []      # PARTIE 2 : tickets deja utilises a la sortie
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

    def trouver_place(self, ticket):
        """PARTIE 2 : place occupee par la voiture de ce ticket, ou None."""
        for place in self.places:
            if place.ticket == ticket:
                return place
        return None

    def liberer_place(self, ticket):
        """
        PARTIE 2 : le teleporteur informe le parking que la place est libre.
        Le ticket est alors marque comme utilise (usage unique).
        """
        place = self.trouver_place(ticket)
        place.liberer()
        self.tickets_utilises.append(ticket)
        return place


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
        Deroule le diagramme "Se garer" et renvoie un message (voir se_garer.py).
        """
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
            self.services = choix_services or []
        else:
            if mode_paiement not in ("CB", "ESPECES"):
                return "Mode de paiement invalide"
            self.mode_paiement = mode_paiement
            if choix_abonnement is not None:
                self.abonnement = choix_abonnement

        # Delivrer le ticket
        parking.tickets.append("T" + str(len(parking.tickets) + 1))
        self.ticket = parking.tickets[-1]

        # Actionner le teleporteur : la voiture occupe la place
        place.est_libre = False
        place.voiture = voiture
        place.ticket = self.ticket      # PARTIE 2 : la place retient le ticket
        voiture.est_dans_parking = True

        return "Ticket " + self.ticket + " : place " + place.id_place()

    def reprendre_voiture(self, parking):
        """
        PARTIE 2 : le client presente son ticket a l'acces pour reprendre sa voiture.
        Renvoie un message qui indique le resultat.
        """
        voiture = self.voiture

        # Le ticket est-il valide ? Il doit exister et ne pas avoir deja servi
        ticket_valide = (self.ticket is not None
                         and self.ticket in parking.tickets
                         and self.ticket not in parking.tickets_utilises)

        # Cas 1 : ticket valide -> le teleporteur ramene la voiture, la place est liberee
        if ticket_valide:
            place = parking.liberer_place(self.ticket)
            return ("Voiture " + voiture.immatriculation + " rendue. Place "
                    + place.id_place() + " de nouveau disponible")

        # Cas 2 : super abonne sans ticket valide -> sa voiture est rendue directement
        if self.est_super_abonne():
            if not voiture.est_dans_parking:
                return "La voiture " + voiture.immatriculation + " n'est pas dans le parking"
            voiture.est_dans_parking = False
            return "Voiture " + voiture.immatriculation + " rendue (place garantie)"

        # Cas 3 : refus, on indique la raison
        if self.ticket is None:
            return "Aucun ticket presente"
        if self.ticket not in parking.tickets:
            return "Ticket inconnu"
        return "Ticket deja utilise"


# ---------------------------------------------------------------------------
# Demonstration : on gare plusieurs voitures puis on les reprend
# Lancer le fichier avec "python reprendre_voiture.py"
# ---------------------------------------------------------------------------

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
    print("Alice (non abonnee) :", alice.entrer_parking(parking))
    print("Bob (abonne)        :", bob.entrer_parking(parking, choix_services=["Entretien"]))
    print("David (super abonne):", david.entrer_parking(parking))
    print("Chloe (non abonnee) :", chloe.entrer_parking(parking))
    print("Frank (non abonne)  :", frank.entrer_parking(parking))
    afficher_etat(parking)

    print()
    print("=== SORTIES ===")
    print("Alice reprend sa voiture :", alice.reprendre_voiture(parking))
    afficher_etat(parking)
    print("Alice retente avec le meme ticket :", alice.reprendre_voiture(parking))
    print("Frank n'a jamais ete gare :", frank.reprendre_voiture(parking))
    print("David reprend sa voiture :", david.reprendre_voiture(parking))
    print("Bob reprend sa voiture :", bob.reprendre_voiture(parking))
    afficher_etat(parking)

    print()
    print("=== NOUVELLE ENTREE (la place liberee est reutilisee) ===")
    print("Frank (non abonne)  :", frank.entrer_parking(parking))
    afficher_etat(parking)


if __name__ == "__main__":
    demonstration()