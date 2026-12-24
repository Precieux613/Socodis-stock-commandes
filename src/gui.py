
import customtkinter as ctk
from tkinter import messagebox
from database import get_connection

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class SocodisApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SOCODIS - Gestion commerciale")
        self.geometry("1250x780")
        self.minsize(1050, 650)
        self.configure(fg_color="#101522")

        self.sidebar = ctk.CTkFrame(
            self, width=240, corner_radius=0,
            fg_color="#171F30"
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        ctk.CTkLabel(
            self.sidebar, text="SOCODIS",
            font=("Arial", 30, "bold"),
            text_color="#3998FF"
        ).pack(pady=(35, 5))

        ctk.CTkLabel(
            self.sidebar, text="GESTION COMMERCIALE",
            font=("Arial", 11),
            text_color="#AAB4C8"
        ).pack(pady=(0, 35))

        menus = [
            "Tableau de bord", "Produits", "Stocks",
            "Commandes", "Ventes", "Rapports", "Paramètres"
        ]

        for menu in menus:
            ctk.CTkButton(
                self.sidebar,
                text=menu,
                height=45,
                anchor="w",
                fg_color="transparent",
                hover_color="#263B5C",
                text_color="white",
                font=("Arial", 14),
                command=lambda page=menu: self.show_page(page)
            ).pack(fill="x", padx=15, pady=5)

        ctk.CTkLabel(
            self.sidebar,
            text="SOCODIS | Version 1.1 en développement",
            font=("Arial", 10),
            text_color="#71809B",
            wraplength=200
        ).pack(side="bottom", pady=25)

        self.main_area = ctk.CTkFrame(
            self, corner_radius=0, fg_color="#101522"
        )
        self.main_area.pack(
            side="right", fill="both", expand=True,
            padx=25, pady=25
        )

        self.show_page("Tableau de bord")

    def show_page(self, page):

        for widget in self.main_area.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            self.main_area,
            text=page,
            font=("Arial", 30, "bold"),
            text_color="white"
        ).pack(anchor="w", pady=(15, 10))

        descriptions = {
            "Tableau de bord": "Bienvenue dans votre espace de gestion SOCODIS.",
            "Produits": "Gestion du catalogue des produits.",
            "Stocks": "Suivi des stocks dans les trois magasins.",
            "Commandes": "Gestion des commandes des magasins.",
            "Ventes": "Enregistrement et suivi des ventes.",
            "Rapports": "Consultation des rapports commerciaux.",
            "Paramètres": "Configuration de l'application SOCODIS."
        }

        ctk.CTkLabel(
            self.main_area,
            text=descriptions[page],
            font=("Arial", 14),
            text_color="#AAB4C8"
        ).pack(anchor="w", pady=(0, 20))

        if page == "Tableau de bord":
            self.show_dashboard()

        elif page == "Produits":
            self.show_products()

        else:
            ctk.CTkLabel(
                self.main_area,
                text="Cette rubrique sera bientôt disponible.",
                font=("Arial", 18),
                text_color="#3998FF"
            ).pack(pady=80)

    # ---------------- PRODUITS ----------------

    def show_products(self):

        actions = ctk.CTkFrame(
            self.main_area, fg_color="transparent"
        )
        actions.pack(fill="x", pady=10)

        ctk.CTkButton(
            actions, text="+ Ajouter",
            command=self.add_product,
            fg_color="#168B55",
            hover_color="#116B40"
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            actions, text="Modifier sélection",
            command=self.edit_product,
            fg_color="#2466B5",
            hover_color="#194D8C"
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            actions, text="Supprimer sélection",
            command=self.delete_product,
            fg_color="#B83232",
            hover_color="#8E2525"
        ).pack(side="left", padx=5)

        self.product_table = ctk.CTkScrollableFrame(
            self.main_area,
            fg_color="#1B2940",
            corner_radius=12
        )
        self.product_table.pack(fill="both", expand=True, pady=15)

        self.refresh_products()

    def refresh_products(self):

        for widget in self.product_table.winfo_children():
            widget.destroy()

        try:
            with get_connection() as connection:
                produits = connection.execute("""
                    SELECT reference, nom, description,
                           prix, seuil_minimum
                    FROM produits
                    ORDER BY nom
                """).fetchall()

        except Exception as erreur:
            messagebox.showerror(
                "Erreur", f"Impossible de charger les produits :\n{erreur}"
            )
            return

        headers = [
            "Référence", "Nom", "Description",
            "Prix (FCFA)", "Seuil minimum"
        ]

        for col, titre in enumerate(headers):
            ctk.CTkLabel(
                self.product_table,
                text=titre,
                font=("Arial", 13, "bold"),
                text_color="#3998FF"
            ).grid(row=0, column=col, padx=12, pady=15, sticky="w")

        self.selected_reference = None
        self.product_rows = {}

        if not produits:
            ctk.CTkLabel(
                self.product_table,
                text="Aucun produit enregistré.",
                text_color="#AAB4C8"
            ).grid(row=1, column=0, padx=15, pady=20)
            return

        for ligne, produit in enumerate(produits, start=1):

            reference, nom, description, prix, seuil = produit
            valeurs = [
                reference, nom, description or "",
                f"{prix:,.0f}", seuil
            ]

            row_widgets = []

            for col, valeur in enumerate(valeurs):

                label = ctk.CTkLabel(
                    self.product_table,
                    text=str(valeur),
                    font=("Arial", 12),
                    text_color="white",
                    anchor="w"
                )
                label.grid(
                    row=ligne, column=col,
                    padx=12, pady=12, sticky="w"
                )

                label.bind(
                    "<Button-1>",
                    lambda event, ref=reference:
                    self.select_product(ref)
                )

                row_widgets.append(label)

            self.product_rows[reference] = row_widgets

    def select_product(self, reference):

        self.selected_reference = reference

        for ref, widgets in self.product_rows.items():
            color = "#3998FF" if ref == reference else "white"

            for widget in widgets:
                widget.configure(text_color=color)

    def add_product(self):

        self.product_form("Ajouter un produit")

    def edit_product(self):

        reference = getattr(self, "selected_reference", None)

        if not reference:
            messagebox.showwarning(
                "Sélection",
                "Sélectionnez d'abord un produit dans le tableau."
            )
            return

        try:
            with get_connection() as connection:
                produit = connection.execute("""
                    SELECT reference, nom, description,
                           prix, seuil_minimum
                    FROM produits
                    WHERE reference = ?
                """, (reference,)).fetchone()

        except Exception as erreur:
            messagebox.showerror("Erreur", str(erreur))
            return

        if produit:
            self.product_form("Modifier un produit", produit)

    def product_form(self, titre, produit=None):

        fenetre = ctk.CTkToplevel(self)
        fenetre.title(titre)
        fenetre.geometry("480x540")
        fenetre.resizable(False, False)
        fenetre.configure(fg_color="#171F30")
        fenetre.transient(self)
        fenetre.grab_set()

        ctk.CTkLabel(
            fenetre, text=titre,
            font=("Arial", 23, "bold"),
            text_color="#3998FF"
        ).pack(pady=20)

        champs = {}

        definitions = [
            ("reference", "Référence"),
            ("nom", "Nom du produit"),
            ("description", "Description"),
            ("prix", "Prix (FCFA)"),
            ("seuil", "Seuil minimum")
        ]

        valeurs = {
            "reference": produit[0] if produit else "",
            "nom": produit[1] if produit else "",
            "description": produit[2] if produit else "",
            "prix": produit[3] if produit else "",
            "seuil": produit[4] if produit else ""
        }

        for cle, label in definitions:

            ctk.CTkLabel(
                fenetre, text=label,
                font=("Arial", 13),
                text_color="#AAB4C8"
            ).pack(anchor="w", padx=40, pady=(8, 2))

            champ = ctk.CTkEntry(
                fenetre, width=390, height=38,
                placeholder_text=label
            )
            champ.pack(padx=40)

            if valeurs[cle] is not None:
                champ.insert(0, str(valeurs[cle]))

            if cle == "reference" and produit:
                champ.configure(state="disabled")

            champs[cle] = champ

        def enregistrer():

            reference = champs["reference"].get().strip()
            nom = champs["nom"].get().strip()
            description = champs["description"].get().strip()

            try:
                prix = float(champs["prix"].get())
                seuil = int(champs["seuil"].get())

                if not reference or not nom:
                    raise ValueError(
                        "La référence et le nom sont obligatoires."
                    )

                if prix < 0 or seuil < 0:
                    raise ValueError(
                        "Le prix et le seuil doivent être positifs."
                    )

                with get_connection() as connection:

                    if produit is None:

                        connection.execute("""
                            INSERT INTO produits
                            (reference, nom, description,
                             prix, seuil_minimum)
                            VALUES (?, ?, ?, ?, ?)
                        """, (
                            reference, nom, description, prix, seuil
                        ))

                        produit_id = connection.execute(
                            "SELECT id FROM produits WHERE reference = ?",
                            (reference,)
                        ).fetchone()[0]

                        magasins = connection.execute(
                            "SELECT id FROM magasins"
                        ).fetchall()

                        for magasin in magasins:
                            connection.execute("""
                                INSERT INTO stocks
                                (produit_id, magasin_id, quantite)
                                VALUES (?, ?, 0)
                            """, (produit_id, magasin[0]))

                    else:

                        connection.execute("""
                            UPDATE produits
                            SET nom = ?, description = ?,
                                prix = ?, seuil_minimum = ?
                            WHERE reference = ?
                        """, (
                            nom, description, prix, seuil, reference
                        ))

                messagebox.showinfo(
                    "SOCODIS",
                    "Produit enregistré avec succès."
                )
                fenetre.destroy()
                self.refresh_products()

            except ValueError as erreur:
                messagebox.showwarning("Vérification", str(erreur))

            except Exception as erreur:
                messagebox.showerror(
                    "Erreur",
                    f"Opération impossible :\n{erreur}"
                )

        ctk.CTkButton(
            fenetre,
            text="Enregistrer",
            height=42,
            width=390,
            fg_color="#168B55",
            hover_color="#116B40",
            command=enregistrer
        ).pack(pady=25)

    def delete_product(self):

        reference = getattr(self, "selected_reference", None)

        if not reference:
            messagebox.showwarning(
                "Sélection",
                "Sélectionnez d'abord un produit dans le tableau."
            )
            return

        if not messagebox.askyesno(
            "Confirmation",
            f"Voulez-vous vraiment supprimer le produit {reference} ?"
        ):
            return

        try:
            with get_connection() as connection:

                produit = connection.execute("""
                    SELECT id FROM produits WHERE reference = ?
                """, (reference,)).fetchone()

                if not produit:
                    messagebox.showwarning(
                        "Information", "Produit introuvable."
                    )
                    return

                produit_id = produit[0]

                ventes = connection.execute("""
                    SELECT COUNT(*) FROM details_ventes
                    WHERE produit_id = ?
                """, (produit_id,)).fetchone()[0]

                if ventes > 0:
                    messagebox.showwarning(
                        "Suppression impossible",
                        "Ce produit possède un historique de ventes."
                    )
                    return

                connection.execute(
                    "DELETE FROM stocks WHERE produit_id = ?",
                    (produit_id,)
                )

                connection.execute(
                    "DELETE FROM produits WHERE id = ?",
                    (produit_id,)
                )

            self.selected_reference = None
            self.refresh_products()

            messagebox.showinfo(
                "SOCODIS", "Produit supprimé avec succès."
            )

        except Exception as erreur:
            messagebox.showerror(
                "Erreur", f"Suppression impossible :\n{erreur}"
            )

    # ---------------- TABLEAU DE BORD ----------------

    def show_dashboard(self):

        cards = [
            ("PRODUITS", "Catalogue"),
            ("STOCKS", "Trois magasins"),
            ("COMMANDES", "Suivi des commandes"),
            ("VENTES", "Suivi commercial")
        ]

        cards_frame = ctk.CTkFrame(
            self.main_area, fg_color="transparent"
        )
        cards_frame.pack(fill="x", pady=10)

        for title, description in cards:

            card = ctk.CTkFrame(
                cards_frame,
                fg_color="#1B2940",
                corner_radius=15,
                width=210,
                height=140
            )
            card.pack(side="left", padx=8)
            card.pack_propagate(False)

            ctk.CTkLabel(
                card, text=title,
                font=("Arial", 18, "bold"),
                text_color="#3998FF"
            ).pack(pady=(30, 10))

            ctk.CTkLabel(
                card, text=description,
                font=("Arial", 13),
                text_color="#D0D8E8"
            ).pack()


if __name__ == "__main__":
    app = SocodisApp()
    app.mainloop()
