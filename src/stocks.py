from database import get_connection

def afficher_stocks():
    print("\n===== ÉTAT DES STOCKS =====")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            magasins.nom,
            produits.reference,
            produits.nom,
            stocks.quantite,
            produits.seuil_minimum
        FROM stocks
        INNER JOIN magasins
            ON stocks.magasin_id = magasins.id
        INNER JOIN produits
            ON stocks.produit_id = produits.id
        ORDER BY magasins.nom, produits.nom
    """)

    stocks = cursor.fetchall()
    connection.close()

    if not stocks:
        print("Aucun produit enregistré dans les stocks.")
        return

    magasin_actuel = ""

    for stock in stocks:
        magasin = stock[0]

        if magasin != magasin_actuel:
            magasin_actuel = magasin
            print("\n--- MAGASIN DE", magasin.upper(), "---")

        print("-----------------------------------")
        print("Référence :", stock[1])
        print("Produit :", stock[2])
        print("Quantité disponible :", stock[3])
        print("Seuil minimum :", stock[4])

        if stock[3] <= stock[4]:
            print("ALERTE : stock faible !")

def approvisionner_stock():
    print("\n===== APPROVISIONNER UN STOCK =====")

    reference = input("Référence du produit : ").strip()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, nom
        FROM produits
        WHERE reference = ?
    """, (reference,))

    produit = cursor.fetchone()

    if produit is None:
        print("Produit introuvable.")
        connection.close()
        return

    print("\nProduit :", produit[1])

    cursor.execute("""
        SELECT id, nom
        FROM magasins
        ORDER BY nom
    """)

    magasins = cursor.fetchall()

    print("\nMagasins disponibles :")

    for magasin in magasins:
        print(magasin[0], "-", magasin[1])

    try:
        magasin_id = int(input("\nIdentifiant du magasin : "))
        quantite = int(input("Quantité à ajouter : "))

        if quantite <= 0:
            print("La quantité doit être supérieure à zéro.")
            connection.close()
            return

        cursor.execute("""
            SELECT id
            FROM stocks
            WHERE produit_id = ? AND magasin_id = ?
        """, (produit[0], magasin_id))

        stock = cursor.fetchone()

        if stock is None:
            print("Magasin invalide.")
            connection.close()
            return

        cursor.execute("""
            UPDATE stocks
            SET quantite = quantite + ?
            WHERE produit_id = ? AND magasin_id = ?
        """, (quantite, produit[0], magasin_id))

        connection.commit()

        print("\nStock approvisionné avec succès !")

    except ValueError:
        print("Erreur : saisissez des nombres valides.")

    except Exception as erreur:
        connection.rollback()
        print("Erreur :", erreur)

    finally:
        connection.close()
