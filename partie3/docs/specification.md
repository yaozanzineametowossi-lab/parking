# Giringanji Audrey BONTE - Yao Zanzine AMETOWOSSI

# Partie 0 — Spécification fonctionnelle et spécification des tests

## Périmètre issu du sujet
DreamPark possède des places identifiées de façon unique (numéro, niveau, longueur, hauteur) et deux accès. Chaque accès est décrit dans le sujet avec une caméra, une borne à tickets-paiement et deux téléporteurs. Le système affecte une place compatible avec les dimensions du véhicule, refuse l'entrée si aucune place n'est disponible et actualise le nombre de places libres.

Les fonctionnalités à couvrir sont : se garer, reprendre la voiture et statistiques.

## Classes et responsabilités
- `Place` : identifiant, niveau, dimensions, état ; vérifie la compatibilité dimensionnelle.
- `Vehicule` : immatriculation, longueur, hauteur.
- `Ticket` : identifiant, véhicule, place, accès, date, abonnement, paiement et services.
- `Passage` : trace d'entrée et de sortie d'un véhicule.
- `ParkingRepository` : persistance SQLite des places, tickets, abonnements, réservations et passages.
- `ParkingService` : règles métier d'affectation, entrée, sortie, services et statistiques.
- `ParkingController` : interface entre vue et logique métier (MVC).
- `ParkingApp` : interface graphique Tkinter.

## Contrats principaux
- `places_disponibles()` retourne le nombre de places libres.
- `affecter_place(longueur, hauteur)` retourne l'identifiant de la première place libre compatible, ou `None`.
- `se_garer(...)` crée un ticket, occupe une place et enregistre un passage ; retourne `None` si aucune place compatible n'existe ; lève `ValueError` pour les données invalides.
- `reprendre_voiture(numero_ticket)` clôt le passage, libère la place et invalide le ticket ; lève `ValueError` si le ticket est inconnu.
- `statistiques()` retourne le nombre total de passages, le nombre de véhicules présents, les totaux par service et la fréquentation par immatriculation.

## Plan de tests unitaires
| Classe / composant | Cas de test |
|---|---|
| Place / affectation | dimensions compatibles, trop longues, trop hautes, place occupée |
| ParkingService | entrée valide, parking complet, accès invalide, dimensions invalides |
| Abonnement | carte valide, carte absente ou invalide |
| Ticket / sortie | ticket valide, ticket inconnu, ticket déjà utilisé, place libérée |
| Historique | création du passage, clôture à la sortie |
| Statistiques | total, véhicules présents, regroupement par service et immatriculation |
| Repository | initialisation, insertion, lecture, mise à jour et persistance après réouverture |
| Controller / GUI | délégation des commandes et affichage des erreurs |

## Plan d'action détaillé avec commentaire

| Partie0
- Spécification fonctionnel 
| Partie1
- Use case se_garer()
| Partie2
- Use case reprendre_voiture()
| Partie3
- Gestion des statistiques 
| Partie4
- Interface graphique 

""" Nous avions décider de partir d'un code simple. La compréhension du diagramme posais problème vis à vis de la charge de travail. On a donc décider de commencer avec les classes modèle dans _se_garer() 

On a fait pareil pour la partie2 avec reprendre_voiture()
Puis on constater qu'on radote les même lignes. On a donc décider de changer d'architecture depuis la partie3. Pour avoir un code plus structurer et sans radoter les lignes de code dans plusieus fichier. 

Les test jusque là ne sont pas encore interactif depuis le terminale. On a souhaiter le réaliser ainsi au vu du temps imparti pour limiter le casse dans les lignes de code et éviter un maximum d'erreur. 

L'interaction client - serveur et admin - serveur se fera en fin de partie3.

* Pour faciliter les tests et avoir une base simple.
* Ensuite nous allons gérer l'interactions
* Enfin nous pourrons gérer l'interface graphique  """