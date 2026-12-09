"""
Controleur - Fonctionnalite : Reprendre la voiture.

Le client se presente a l'acces avec son ticket, le teleporteur ramene sa
voiture, la place est liberee et redevient disponible.
    -> [ticket valide]               : ramener la voiture, liberer la place
    -> [pas de ticket, super abonne] : rendre la voiture (place garantie)
    -> [sinon]                       : refuser et afficher la raison

@author: Yao AMETOWOSSI - Audrey BONTE
"""

MSG_AUCUN_TICKET = "Aucun ticket presente"
MSG_TICKET_INCONNU = "Ticket inconnu"
MSG_TICKET_UTILISE = "Ticket deja utilise"


def reprendre_voiture(client, parking):
    """Le client reprend sa voiture. Renvoie un message qui indique le resultat."""
    voiture = client.voiture

    # Le ticket est-il valide ? Il doit exister et ne pas avoir deja servi
    ticket_valide = (client.ticket is not None
                     and client.ticket in parking.tickets
                     and client.ticket not in parking.tickets_utilises)

    # Cas 1 : ticket valide -> le teleporteur ramene la voiture, la place est liberee
    if ticket_valide:
        place = parking.liberer_place(client.ticket)
        return ("Voiture " + voiture.immatriculation + " rendue. Place "
                + place.id_place() + " de nouveau disponible")

    # Cas 2 : super abonne sans ticket valide -> sa voiture est rendue directement
    if client.est_super_abonne():
        if not voiture.est_dans_parking:
            return "La voiture " + voiture.immatriculation + " n'est pas dans le parking"
        voiture.est_dans_parking = False
        return "Voiture " + voiture.immatriculation + " rendue (place garantie)"

    # Cas 3 : refus, on indique la raison
    if client.ticket is None:
        return MSG_AUCUN_TICKET
    if client.ticket not in parking.tickets:
        return MSG_TICKET_INCONNU
    return MSG_TICKET_UTILISE