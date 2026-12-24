# fonctions d’ajout, de suppression et de modification.
from data import bookings


def find_booking(booking_id):
    for booking in bookings:
        if booking["booking_id"] == booking_id:
            return booking
    return None
# Recherche une réservation par sa référence ; retourne None si elle n'existe pas


def add_booking(booking):
    if find_booking(booking["booking_id"]) is not None:
        print("Cette référence existe déjà.")
    elif booking["tickets"] <= 0 or booking["ticket_price"] <= 0:
        print("Il faut que les billets et le prix soient strictement positifs.")
    else:
        bookings.append(booking)
        print("Réservation ajoutée.")
# Ajoute une réservation si la référence est unique et les valeurs sont positives


def delete_booking(booking_id):
    booking = find_booking(booking_id)
    if booking is None:
        print("Réservation introuvable.")
    else:
        bookings.remove(booking)
        print("Réservation supprimée.")
# Annule une réservation après avoir vérifié qu'elle existe


def update_tickets(booking_id, new_quantity):
    booking = find_booking(booking_id)
    if booking is None:
        print("Réservation introuvable.")
    elif new_quantity <= 0:
        print("La quantité doit être strictement positive.")
    else:
        booking["tickets"] = new_quantity
        print("Le nombre de billets a été modifié.")
# Modifie le nombre de billets avec une quantité strictement positive
