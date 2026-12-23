
from database import get_connection
from datetime import datetime


def rapport_produits():
    print("\n===== NOMBRE DE PRODUITS =====")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM produits")
    total = cursor.fetchone()[0]

    print("Nombre total de produits :", total)

    connection.close()


def rapport_stocks():
    print("\n===== ÉTAT DES STOCKS =====")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT magasins.nom, produits.nom,
               stocks.quantite, produits.seuil_minimum
        FROM stocks
        INNER JOIN magasins ON stocks.magasin_id = magasins.id
        INNER JOIN produits ON stocks.produit_id = produits.id
        ORDER BY magasins.nom, produits.nom
    """)

    stocks = cursor.fetchall()

    if not stocks:
        print("Aucun stock enregistré.")
    else:
        for stock in stocks:
            print("-----------------------------------")
            print("Magasin :", stock[0])
            print("Produit :", stock[1])
            print("Quantité :", stock[2])
            print("Seuil minimum :", stock[3])

            if stock[2] <= stock[3]:
                print("ALERTE : stock faible !")

    connection.close()


def rapport_ventes():
    print("\n===== RAPPORT DES VENTES =====")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*), COALESCE(SUM(montant_total), 0)
        FROM ventes
    """)

    resultat = cursor.fetchone()

    print("Nombre total de ventes :", resultat[0])
    print("Chiffre d'affaires total :", resultat[1], "FCFA")

    connection.close()


def rapport_ventes_journalieres():
    print("\n===== CHIFFRE D'AFFAIRES DU JOUR =====")

    connection = get_connection()
    cursor = connection.cursor()

    date_du_jour = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
        SELECT COUNT(*), COALESCE(SUM(montant_total), 0)
        FROM ventes
        WHERE date_vente LIKE ?
    """, (date_du_jour + "%",))

    resultat = cursor.fetchone()

    print("Date :", date_du_jour)
    print("Nombre de ventes :", resultat[0])
    print("Chiffre d'affaires du jour :", resultat[1], "FCFA")

    connection.close()


def afficher_rapports():
    while True:
        print("\n===== RAPPORTS SOCODIS =====")
        print("1. Nombre de produits")
        print("2. État des stocks")
        print("3. Rapport des ventes")
        print("4. Chiffre d'affaires journalier")
        print("0. Retour au menu principal")

        choix = input("Votre choix : ")

        if choix == "1":
            rapport_produits()
        elif choix == "2":
            rapport_stocks()
        elif choix == "3":
            rapport_ventes()
        elif choix == "4":
            rapport_ventes_journalieres()
        elif choix == "0":
            break
        else:
            print("Choix invalide. Réessayez.")
