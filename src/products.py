
from database import get_connection


def ajouter_produit():
    print("\n===== AJOUTER UN PRODUIT =====")

    reference = input("Référence du produit : ").strip()
    nom = input("Nom du produit : ").strip()
    description = input("Description : ").strip()

    try:
        prix = float(input("Prix du produit (FCFA) : "))
        seuil = int(input("Seuil minimum de stock : "))

        if not reference or not nom:
            print("La référence et le nom sont obligatoires.")
            return

        if prix < 0 or seuil < 0:
            print("Le prix et le seuil doivent être positifs.")
            return

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO produits
            (reference, nom, description, prix, seuil_minimum)
            VALUES (?, ?, ?, ?, ?)
        """, (reference, nom, description, prix, seuil))

        produit_id = cursor.lastrowid

        # Créer un stock initial de zéro dans chaque magasin
        magasins = cursor.execute(
            "SELECT id FROM magasins"
        ).fetchall()

        for magasin in magasins:
            cursor.execute("""
                INSERT INTO stocks (produit_id, magasin_id, quantite)
                VALUES (?, ?, 0)
            """, (produit_id, magasin[0]))

        connection.commit()
        connection.close()

        print("\nProduit ajouté avec succès !")

    except ValueError:
        print("Erreur : saisissez un prix et un seuil valides.")

    except Exception as erreur:
        print("Impossible d'ajouter le produit :", erreur)


def afficher_produits():
    print("\n===== LISTE DES PRODUITS =====")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT reference, nom, description, prix, seuil_minimum
        FROM produits
        ORDER BY nom
    """)

    produits = cursor.fetchall()
    connection.close()

    if not produits:
        print("Aucun produit enregistré.")
        return

    for produit in produits:
        print("-----------------------------------")
        print("Référence :", produit[0])
        print("Nom :", produit[1])
        print("Description :", produit[2])
        print("Prix :", produit[3], "FCFA")
        print("Seuil minimum :", produit[4])

def modifier_produit():
    print("\n===== MODIFIER UN PRODUIT =====")

    reference = input("Référence du produit à modifier : ").strip()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT nom, description, prix, seuil_minimum
        FROM produits
        WHERE reference = ?
    """, (reference,))

    produit = cursor.fetchone()

    if produit is None:
        print("Aucun produit trouvé avec cette référence.")
        connection.close()
        return

    print("\nProduit trouvé :", produit[0])
    print("Laisse vide une information pour la conserver.")

    nom = input("Nouveau nom : ").strip()
    description = input("Nouvelle description : ").strip()
    prix_saisi = input("Nouveau prix : ").strip()
    seuil_saisi = input("Nouveau seuil minimum : ").strip()

    try:
        nouveau_nom = nom if nom else produit[0]
        nouvelle_description = description if description else produit[1]
        nouveau_prix = float(prix_saisi) if prix_saisi else produit[2]
        nouveau_seuil = int(seuil_saisi) if seuil_saisi else produit[3]

        if nouveau_prix < 0 or nouveau_seuil < 0:
            print("Le prix et le seuil doivent être positifs.")
            connection.close()
            return

        if not nouveau_nom:
            print("Le nom du produit est obligatoire.")
            connection.close()
            return

        cursor.execute("""
            UPDATE produits
            SET nom = ?, description = ?, prix = ?, seuil_minimum = ?
            WHERE reference = ?
        """, (
            nouveau_nom,
            nouvelle_description,
            nouveau_prix,
            nouveau_seuil,
            reference
        ))

        connection.commit()
        print("\nProduit modifié avec succès !")

    except ValueError:
        print("Erreur : le prix ou le seuil saisi est invalide.")

    except Exception as erreur:
        print("Erreur lors de la modification :", erreur)

    finally:
        connection.close()

def supprimer_produit():
    print("\n===== SUPPRIMER UN PRODUIT =====")

    reference = input("Référence du produit à supprimer : ").strip()

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, nom FROM produits
        WHERE reference = ?
    """, (reference,))

    produit = cursor.fetchone()

    if produit is None:
        print("Aucun produit trouvé avec cette référence.")
        connection.close()
        return

    produit_id = produit[0]
    nom = produit[1]

    print("\nProduit trouvé :", nom)
    confirmation = input("Confirmer la suppression ? (O/N) : ").strip().upper()

    if confirmation != "O":
        print("Suppression annulée.")
        connection.close()
        return

    cursor.execute("""
        SELECT COUNT(*) FROM details_ventes
        WHERE produit_id = ?
    """, (produit_id,))

    ventes = cursor.fetchone()[0]

    if ventes > 0:
        print("Impossible de supprimer ce produit : il possède un historique de ventes.")
        connection.close()
        return

    try:
        cursor.execute("""
            DELETE FROM stocks
            WHERE produit_id = ?
        """, (produit_id,))

        cursor.execute("""
            DELETE FROM produits
            WHERE id = ?
        """, (produit_id,))

        connection.commit()
        print("Produit supprimé avec succès !")

    except Exception as erreur:
        connection.rollback()
        print("Erreur lors de la suppression :", erreur)

    finally:
        connection.close()
