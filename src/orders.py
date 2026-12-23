
from database import get_connection
from datetime import datetime


def ajouter_commande():
    print("\n===== ENREGISTRER UNE COMMANDE =====")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT id, nom FROM magasins ORDER BY nom")
    magasins = cursor.fetchall()

    print("\nMagasins disponibles :")
    for magasin in magasins:
        print(magasin[0], "-", magasin[1])

    try:
        magasin_id = int(input("\nIdentifiant du magasin : "))

        cursor.execute(
            "SELECT id FROM magasins WHERE id = ?",
            (magasin_id,)
        )

        if cursor.fetchone() is None:
            print("Magasin invalide.")
            return

        date_commande = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute("""
            INSERT INTO commandes (magasin_id, date_commande, statut)
            VALUES (?, ?, ?)
        """, (magasin_id, date_commande, "En attente"))

        connection.commit()
        print("\nCommande enregistrée avec succès !")

    except ValueError:
        print("Erreur : saisissez un identifiant valide.")

    except Exception as erreur:
        connection.rollback()
        print("Erreur :", erreur)

    finally:
        connection.close()


def afficher_commandes():
    print("\n===== LISTE DES COMMANDES =====")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT commandes.id, magasins.nom,
               commandes.date_commande, commandes.statut
        FROM commandes
        INNER JOIN magasins ON commandes.magasin_id = magasins.id
        ORDER BY commandes.id DESC
    """)

    commandes = cursor.fetchall()
    connection.close()

    if not commandes:
        print("Aucune commande enregistrée.")
        return

    for commande in commandes:
        print("-----------------------------------")
        print("Numéro :", commande[0])
        print("Magasin :", commande[1])
        print("Date :", commande[2])
        print("Statut :", commande[3])
