import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from database import create_connection

class EtudiantsUI:
    def __init__(self, master):
        self.window = tk.Toplevel(master)
        self.window.title("Gestion des Étudiants")
        self.window.geometry("500x400")

        tk.Label(self.window, text="Nom:").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(self.window, text="Prénom:").grid(row=1, column=0, padx=5, pady=5)
        tk.Label(self.window, text="Email:").grid(row=2, column=0, padx=5, pady=5)

        self.nom_entry = tk.Entry(self.window)
        self.nom_entry.grid(row=0, column=1)
        self.prenom_entry = tk.Entry(self.window)
        self.prenom_entry.grid(row=1, column=1)
        self.email_entry = tk.Entry(self.window)
        self.email_entry.grid(row=2, column=1)

        tk.Button(self.window, text="Ajouter", command=self.ajouter_etudiant).grid(row=3, column=0, columnspan=2, pady=5)
        tk.Button(self.window, text="Supprimer", command=self.supprimer_etudiant).grid(row=4, column=0, columnspan=2, pady=5)
        tk.Button(self.window, text="Modifier", command=self.mofifier_etudiant).grid(row=5, column=0, columnspan=2, pady=5)
        self.tree = ttk.Treeview(self.window, columns=("ID", "Nom", "Prénom", "Email"), show="headings")
        for col in ("ID", "Nom", "Prénom", "Email"):
            self.tree.heading(col, text=col)
        self.tree.grid(row=5, column=0, columnspan=2, padx=5, pady=5)
        self.afficher_etudiants()

    def ajouter_etudiant(self):
        nom = self.nom_entry.get()
        prenom = self.prenom_entry.get()
        email = self.email_entry.get()
        if nom and prenom:
            conn = sqlite3.connect("gestion_ecole.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO Etudiants (nom, prenom, email) VALUES (?, ?, ?)", (nom, prenom, email))
            conn.commit()
            conn.close()
            self.afficher_etudiants()
            self.nom_entry.delete(0, tk.END)
            self.prenom_entry.delete(0, tk.END)
            self.email_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Erreur", "Nom et prénom obligatoires")

    def supprimer_etudiant(self):
        selected = self.tree.selection()
        if selected:
            id_etudiant = self.tree.item(selected[0])["values"][0]
            conn = sqlite3.connect("gestion_ecole.db")
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Etudiants WHERE id=?", (id_etudiant,))
            conn.commit()
            conn.close()
            self.afficher_etudiants()
        else:
            messagebox.showwarning("Attention", "Sélectionnez un étudiant")
    def mofifier_etudiant(self):
        selected = self.tree.selection()
        if selected:
            id_etudiant = self.tree.item(selected[0])["values"][0]
            nom = self.nom_entry.get()
            prenom = self.prenom_entry.get()
            email = self.email_entry.get()
            if nom and prenom:
                conn = sqlite3.connect("gestion_ecole.db")
                cursor = conn.cursor()
                cursor.execute("UPDATE Etudiants SET nom=?, prenom=?, email=? WHERE id=?", (nom, prenom, email, id_etudiant))
                conn.commit()
                conn.close()
                self.afficher_etudiants()
                self.nom_entry.delete(0, tk.END)
                self.prenom_entry.delete(0, tk.END)
                self.email_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Erreur", "Nom et prénom obligatoires")
        else:
            messagebox.showwarning("Attention", "Sélectionnez un étudiant")
    def afficher_etudiants(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        conn = sqlite3.connect("gestion_ecole.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Etudiants")
        for etudiant in cursor.fetchall():
            self.tree.insert("", tk.END, values=etudiant)
        conn.close()
