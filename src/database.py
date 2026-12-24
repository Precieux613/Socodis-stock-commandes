import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "socodis.db"


def get_connection():
    """Créer une connexion à la base de données."""
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_database():
    """Créer les tables et mettre à jour la structure de SOCODIS."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # MAGASINS
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS magasins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL UNIQUE,
                ville TEXT NOT NULL
            )
        """)

        # PRODUITS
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

        # FOURNISSEURS
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS fournisseurs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL UNIQUE
            )
        """)

        # STOCKS
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS stocks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                produit_id INTEGER NOT NULL,
                magasin_id INTEGER NOT NULL,
                quantite INTEGER NOT NULL DEFAULT 0
                    CHECK (quantite >= 0),
                UNIQUE (produit_id, magasin_id),
                FOREIGN KEY (produit_id) REFERENCES produits(id),
                FOREIGN KEY (magasin_id) REFERENCES magasins(id)
            )
        """)

        # COMMANDES
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS commandes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                magasin_id INTEGER NOT NULL,
                date_commande TEXT NOT NULL,
                statut TEXT NOT NULL DEFAULT 'En attente',
                type_commande TEXT NOT NULL DEFAULT 'Interne',
                fournisseur_id INTEGER,
                magasin_source_id INTEGER,
                FOREIGN KEY (magasin_id) REFERENCES magasins(id),
                FOREIGN KEY (fournisseur_id) REFERENCES fournisseurs(id),
                FOREIGN KEY (magasin_source_id) REFERENCES magasins(id)
            )
        """)

        # MIGRATION DES ANCIENNES COMMANDES
        colonnes_commandes = [
            ligne[1]
            for ligne in cursor.execute(
                "PRAGMA table_info(commandes)"
            ).fetchall()
        ]

        if "type_commande" not in colonnes_commandes:
            cursor.execute("""
                ALTER TABLE commandes
                ADD COLUMN type_commande TEXT NOT NULL DEFAULT 'Interne'
            """)

        if "fournisseur_id" not in colonnes_commandes:
            cursor.execute("""
                ALTER TABLE commandes
                ADD COLUMN fournisseur_id INTEGER
                    REFERENCES fournisseurs(id)
            """)

        if "magasin_source_id" not in colonnes_commandes:
            cursor.execute("""
                ALTER TABLE commandes
                ADD COLUMN magasin_source_id INTEGER
                    REFERENCES magasins(id)
            """)

        # DETAILS DES COMMANDES
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS details_commandes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                commande_id INTEGER NOT NULL,
                produit_id INTEGER NOT NULL,
                quantite INTEGER NOT NULL CHECK (quantite > 0),
                prix_unitaire REAL NOT NULL DEFAULT 0
                    CHECK (prix_unitaire >= 0),
                prix_achat REAL NOT NULL DEFAULT 0
                    CHECK (prix_achat >= 0),
                FOREIGN KEY (commande_id) REFERENCES commandes(id),
                FOREIGN KEY (produit_id) REFERENCES produits(id)
            )
        """)

        # MIGRATION DES ANCIENS DETAILS DE COMMANDES
        colonnes_details = [
            ligne[1]
            for ligne in cursor.execute(
                "PRAGMA table_info(details_commandes)"
            ).fetchall()
        ]

        if "prix_achat" not in colonnes_details:
            cursor.execute("""
                ALTER TABLE details_commandes
                ADD COLUMN prix_achat REAL NOT NULL DEFAULT 0
            """)

        # VENTES
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ventes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                magasin_id INTEGER NOT NULL,
                date_vente TEXT NOT NULL,
                montant_total REAL NOT NULL
                    CHECK (montant_total >= 0),
                FOREIGN KEY (magasin_id) REFERENCES magasins(id)
            )
        """)

        # DETAILS DES VENTES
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

        # MAGASINS DE SOCODIS
        magasins = [
            ("Brazzaville", "Brazzaville"),
            ("Dolisie", "Dolisie"),
            ("Pointe-Noire", "Pointe-Noire"),
            ("Depot central", "Brazzaville")
        ]

        cursor.executemany("""
            INSERT OR IGNORE INTO magasins (nom, ville)
            VALUES (?, ?)
        """, magasins)

        # CREATION DES LIGNES DE STOCK MANQUANTES
        cursor.execute("""
            INSERT OR IGNORE INTO stocks
                (produit_id, magasin_id, quantite)
            SELECT produits.id, magasins.id, 0
            FROM produits
            CROSS JOIN magasins
        """)

        connection.commit()
        print("Base de données SOCODIS créée et mise à jour avec succès.")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    create_database()
