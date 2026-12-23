
from database import create_database
from products import ajouter_produit, afficher_produits, modifier_produit, supprimer_produit
from stocks import afficher_stocks, approvisionner_stock
from orders import ajouter_commande, afficher_commandes
from sales import ajouter_vente, afficher_ventes
from reports import afficher_rapports

def afficher_menu():
    print("\n===================================")
    print("          SOCODIS - GESTION")
    print("===================================")
    print("1. Gestion des produits")
    print("2. Gestion des stocks")
    print("3. Gestion des commandes")
    print("4. Gestion des ventes")
    print("5. Consulter les rapports")
    print("0. Quitter")
    print("===================================")


def menu_produits():
    while True:
        print("\n===== GESTION DES PRODUITS =====")
        print("1. Ajouter un produit")
        print("2. Afficher les produits")
        print("3. Modifier un produit")
        print("4. Supprimer un produit")
        print("0. Retour au menu principal")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_produit()
        elif choix == "2":
            afficher_produits()
        elif choix == "3":
            modifier_produit()
        elif choix == "4":
            supprimer_produit()
        elif choix == "0":
            break
        else:
            print("Choix invalide. Réessayez.")


def menu_stocks():
    while True:
        print("\n===== GESTION DES STOCKS =====")
        print("1. Consulter les stocks")
        print("2. Approvisionner un stock")
        print("0. Retour au menu principal")

        choix = input("Votre choix : ")

        if choix == "1":
            afficher_stocks()
        elif choix == "2":
            approvisionner_stock()
        elif choix == "0":
            break
        else:
            print("Choix invalide. Réessayez.")


def menu_commandes():
    while True:
        print("\n===== GESTION DES COMMANDES =====")
        print("1. Enregistrer une commande")
        print("2. Afficher les commandes")
        print("0. Retour au menu principal")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_commande()
        elif choix == "2":
            afficher_commandes()
        elif choix == "0":
            break
        else:
            print("Choix invalide. Réessayez.")


def menu_ventes():
    while True:
        print("\n===== GESTION DES VENTES =====")
        print("1. Enregistrer une vente")
        print("2. Afficher les ventes")
        print("0. Retour au menu principal")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_vente()
        elif choix == "2":
            afficher_ventes()
        elif choix == "0":
            break
        else:
            print("Choix invalide. Réessayez.")


def main():
    create_database()

    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            menu_produits()
        elif choix == "2":
            menu_stocks()
        elif choix == "3":
            menu_commandes()
        elif choix == "4":
            menu_ventes()
        elif choix == "5":
            afficher_rapports()
        elif choix == "0":
            print("Merci d'avoir utilisé SOCODIS !")
            break
        else:
            print("Choix invalide. Réessayez.")


if __name__ == "__main__":
    main()
