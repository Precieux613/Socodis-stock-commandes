
import sqlite3
from pathlib import Path

# Chemin de la base de données SOCODIS
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "socodis.db"


def get_connection():
    """Créer une connexion à la base de données."""
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_database():
    """Créer les tables de la base de données."""

    connection = get_connection()
    cursor = connection.cursor()

    # Table des magasins
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS magasins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL UNIQUE,
            ville TEXT NOT NULL
        )
    """)

    # Table des produits
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reference TEXT NOT NULL UNIQUE,
            nom TEXT NOT NULL,
            description TEXT,
            prix REAL NOT NULL CHECK (prix >= 0),
            seuil_minimum INTEGER NOT NULL DEFAULT 5
                CHECK (seuil_minimum >= 0)
        )
    """)

    # Table des stocks par magasin
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stocks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            produit_id INTEGER NOT NULL,
            magasin_id INTEGER NOT NULL,
            quantite INTEGER NOT NULL DEFAULT 0 CHECK (quantite >= 0),
            UNIQUE (produit_id, magasin_id),
            FOREIGN KEY (produit_id) REFERENCES produits(id),
            FOREIGN KEY (magasin_id) REFERENCES magasins(id)
        )
    """)

    # Table des commandes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS commandes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            magasin_id INTEGER NOT NULL,
            date_commande TEXT NOT NULL,
            statut TEXT NOT NULL DEFAULT 'En attente',
            FOREIGN KEY (magasin_id) REFERENCES magasins(id)
        )
    """)

    # Table des ventes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ventes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            magasin_id INTEGER NOT NULL,
            date_vente TEXT NOT NULL,
            montant_total REAL NOT NULL CHECK (montant_total >= 0),
            FOREIGN KEY (magasin_id) REFERENCES magasins(id)
        )
    """)

    # Détails des produits vendus
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS details_ventes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vente_id INTEGER NOT NULL,
            produit_id INTEGER NOT NULL,
            quantite INTEGER NOT NULL CHECK (quantite > 0),
            prix_unitaire REAL NOT NULL CHECK (prix_unitaire >= 0),
            FOREIGN KEY (vente_id) REFERENCES ventes(id),
            FOREIGN KEY (produit_id) REFERENCES produits(id)
        )
    """)

    # Ajouter les trois magasins de SOCODIS
    magasins = [
        ("Brazzaville", "Brazzaville"),
        ("Dolisie", "Dolisie"),
        ("Pointe-Noire", "Pointe-Noire")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO magasins (nom, ville)
        VALUES (?, ?)
    """, magasins)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()
    print("La base de données SOCODIS a été créée avec succès !")
