"""
Controleur - Fonctionnalite : Se garer.

Suit le diagramme d'activite "Se garer" :
    recuperer les infos de la voiture -> statut du client
    -> [super abonne]     : actionner le teleporteur
    -> [non super abonne] : chercher une place
          -> [aucune place]  : afficher un message
          -> [place trouvee] : [abonne]     proposer les services
                               [non abonne] mode de paiement + abonnements
                               puis delivrer le ticket et actionner le teleporteur

@author: Yao AMETOWOSSI - Audrey BONTE
"""

MSG_AUCUNE_PLACE = "Aucune place disponible pour votre vehicule"
MSG_PAIEMENT_INVALIDE = "Mode de paiement invalide"


def se_garer(client, parking, mode_paiement="CB",
             choix_abonnement=None, choix_services=None):
    """
    Gare la voiture du client dans le parking et renvoie un message.
    Les reponses du client aux questions de la borne sont des parametres :
        mode_paiement    : "CB" ou "ESPECES" (client non abonne)
        choix_abonnement : un Abonnement ou None (client non abonne)
        choix_services   : liste de services (client abonne)
    """
    # Recuperer les infos de la voiture
    voiture = client.voiture

    # Branche [client super abonne] : on actionne directement le teleporteur
    if client.est_super_abonne():
        voiture.est_dans_parking = True
        return "Place garantie pour la voiture " + voiture.immatriculation

    # Branche [client non super abonne] : chercher si une place est disponible
    place = parking.rechercher_place(voiture)

    # [aucune place] : afficher un message et terminer
    if place is None:
        return MSG_AUCUNE_PLACE

    # [une place trouvee] : demander si le client est abonne
    if client.est_abonne():
        # Client abonne : proposer la liste des services et recuperer le choix
        client.services = choix_services or []
    else:
        # Client non abonne : demander le mode de paiement
        if mode_paiement not in ("CB", "ESPECES"):
            return MSG_PAIEMENT_INVALIDE
        client.mode_paiement = mode_paiement
        # Proposer les abonnements et recuperer le choix (le client peut refuser)
        if choix_abonnement is not None:
            client.abonnement = choix_abonnement

    # Delivrer le ticket
    client.ticket = parking.delivrer_ticket()

    # Actionner le teleporteur : la voiture occupe la place
    place.occuper(voiture, client.ticket)

    return "Ticket " + client.ticket + " : place " + place.id_place()