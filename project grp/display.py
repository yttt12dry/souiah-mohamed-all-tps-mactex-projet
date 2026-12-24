from data import bookings
from management import find_booking


# Affiche les détails d'une réservation sur une seule ligne.
def show_booking(b):
    print(f"{b['booking_id']} | {b['customer_name']} | {b['movie_title']} | "
          f"Salle {b['screen']} | {b['tickets']} billet(s) | {b['ticket_price']} DH")


# Recherche une réservation par son identifiant et l'affiche si elle existe.
def search_booking(booking_id):
    b = find_booking(booking_id)
    if b is None:
        print("Réservation introuvable.")
    else:
        show_booking(b)


# Affiche la réservation qui contient le plus grand nombre de billets.
def display_largest_booking():
    if not bookings:
        print("Aucune réservation.")
    else:
        show_booking(max(bookings, key=lambda b: b["tickets"]))


# Affiche l'ensemble des réservations enregistrées.
def display_bookings():
    if not bookings:
        print("Aucune réservation.")
    else:
        for b in bookings:
            show_booking(b)


# Calcule et affiche le film ayant le plus grand nombre total de billets réservés.
def display_top_movie():
    if not bookings:
        print("Aucune réservation.")
        return
    totals = {}
    for b in bookings:
        title = b["movie_title"]
        totals[title] = totals.get(title, 0) + b["tickets"]
    best = max(totals, key=totals.get)
    print(f"Film le plus demandé : {best} ({totals[best]} billets)")
