from management import add_booking, delete_booking, update_tickets
from display import (search_booking, display_largest_booking,
                     display_bookings, display_top_movie)


# Affiche le menu principal des options disponibles pour gérer les réservations.
def display_menu():
    print("\n===== Gestion des réservations de cinéma =====")
    print("1. Créer une réservation")
    print("2. Supprimer une réservation")
    print("3. Rechercher une réservation")
    print("4. Afficher la réservation avec le plus de billets")
    print("5. Afficher toutes les réservations")
    print("6. Modifier le nombre de billets")
    print("7. Afficher le film le plus demandé")
    print("0. Quitter")


# Demande à l'utilisateur un nombre entier strictement positif et valide la saisie.
def read_positive_int(message):
    while True:
        try:
            value = int(input(message))
            if value > 0:
                return value
            print("Erreur : veuillez entrer un nombre entier positif.")
        except ValueError:
            print("Erreur : veuillez entrer un nombre entier valide.")


# Demande à l'utilisateur un nombre décimal strictement positif et valide la saisie.
def read_positive_float(message):
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Erreur : veuillez entrer un nombre positif.")
        except ValueError:
            print("Erreur : veuillez entrer un nombre valide.")


# Lance la boucle principale du programme pour lire les choix et exécuter les actions.
def main():
    while True:
        display_menu()
        choice = input("Votre choix : ").strip()

        match choice:
            case "1":
                booking = {
                    "booking_id": input("Référence : ").strip(),
                    "customer_name": input("Nom du client : ").strip(),
                    "movie_title": input("Titre du film : ").strip(),
                    "screen": input("Salle : ").strip(),
                    "tickets": read_positive_int("Nombre de billets : "),
                    "ticket_price": read_positive_float("Prix du billet : "),
                }
                add_booking(booking)
            case "2":
                delete_booking(input("Référence : ").strip())
            case "3":
                search_booking(input("Référence : ").strip())
            case "4":
                display_largest_booking()
            case "5":
                display_bookings()
            case "6":
                booking_id = input("Référence : ").strip()
                new_quantity = read_positive_int("Nouvelle quantité : ")
                update_tickets(booking_id, new_quantity)
            case "7":
                display_top_movie()
            case "0":
                print("Au revoir !")
                break
            case _:
                print("Choix invalide.")


if __name__ == "__main__":
    main()
