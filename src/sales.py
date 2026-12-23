
from database import get_connection
from datetime import datetime


def ajouter_vente():
    print("\n===== ENREGISTRER UNE VENTE =====")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Choisir le magasin
        cursor.execute("SELECT id, nom FROM magasins ORDER BY nom")
        magasins = cursor.fetchall()

        print("\nMagasins disponibles :")
        for magasin in magasins:
            print(magasin[0], "-", magasin[1])

        magasin_id = int(input("\nIdentifiant du magasin : "))

        cursor.execute(
            "SELECT id FROM magasins WHERE id = ?",
            (magasin_id,)
        )

        if cursor.fetchone() is None:
            print("Magasin invalide.")
            return

        # Choisir le produit
        reference = input("Référence du produit : ").strip()

        cursor.execute("""
            SELECT id, nom, prix
            FROM produits
            WHERE reference = ?
        """, (reference,))

        produit = cursor.fetchone()

        if produit is None:
            print("Produit introuvable.")
            return

        quantite = int(input("Quantité à vendre : "))

        if quantite <= 0:
            print("La quantité doit être supérieure à zéro.")
            return

        # Vérifier le stock disponible
        cursor.execute("""
            SELECT quantite
            FROM stocks
            WHERE produit_id = ? AND magasin_id = ?
        """, (produit[0], magasin_id))

        stock = cursor.fetchone()

        if stock is None or stock[0] < quantite:
            disponible = 0 if stock is None else stock[0]
            print("Vente refusée : stock insuffisant.")
            print("Quantité disponible :", disponible)
            return

        # Calculer le montant
        montant_total = produit[2] * quantite
        date_vente = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Enregistrer la vente
        cursor.execute("""
            INSERT INTO ventes (magasin_id, date_vente, montant_total)
            VALUES (?, ?, ?)
        """, (magasin_id, date_vente, montant_total))

        vente_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO details_ventes
            (vente_id, produit_id, quantite, prix_unitaire)
            VALUES (?, ?, ?, ?)
        """, (vente_id, produit[0], quantite, produit[2]))

        # Déduire la quantité du stock
        cursor.execute("""
            UPDATE stocks
            SET quantite = quantite - ?
            WHERE produit_id = ? AND magasin_id = ?
        """, (quantite, produit[0], magasin_id))

        connection.commit()

        print("\nVente enregistrée avec succès !")
        print("Produit :", produit[1])
        print("Quantité vendue :", quantite)
        print("Montant total :", montant_total, "FCFA")

    except ValueError:
        connection.rollback()
        print("Erreur : saisissez des nombres valides.")

    except Exception as erreur:
        connection.rollback()
        print("Erreur :", erreur)

    finally:
        connection.close()


def afficher_ventes():
    print("\n===== LISTE DES VENTES =====")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT ventes.id, magasins.nom,
               ventes.date_vente, ventes.montant_total
        FROM ventes
        INNER JOIN magasins ON ventes.magasin_id = magasins.id
        ORDER BY ventes.id DESC
    """)

    ventes = cursor.fetchall()
    connection.close()

    if not ventes:
        print("Aucune vente enregistrée.")
        return

    for vente in ventes:
        print("-----------------------------------")
        print("Numéro :", vente[0])
        print("Magasin :", vente[1])
        print("Date :", vente[2])
        print("Montant total :", vente[3], "FCFA")
