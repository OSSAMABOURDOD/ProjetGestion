import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from database import create_connection

class CoursUI:
    def __init__(self, master):
        self.window = tk.Toplevel(master)
        self.window.title("Gestion des Cours")
        self.window.geometry("500x400")

        tk.Label(self.window, text="Nom du cours:").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(self.window, text="Enseignant:").grid(row=1, column=0, padx=5, pady=5)

        self.nom_entry = tk.Entry(self.window)
        self.nom_entry.grid(row=0, column=1)
        self.enseignant_entry = tk.Entry(self.window)
        self.enseignant_entry.grid(row=1, column=1)

        tk.Button(self.window, text="Ajouter", command=self.ajouter_cours).grid(row=2, column=0, columnspan=2, pady=5)
        tk.Button(self.window, text="Supprimer", command=self.supprimer_cours).grid(row=3, column=0, columnspan=2, pady=5)

        self.tree = ttk.Treeview(self.window, columns=("ID", "Nom", "Enseignant"), show="headings")
        for col in ("ID", "Nom", "Enseignant"):
            self.tree.heading(col, text=col)
        self.tree.grid(row=4, column=0, columnspan=2, padx=5, pady=5)
        self.afficher_cours()

    def ajouter_cours(self):
        nom = self.nom_entry.get()
        enseignant = self.enseignant_entry.get()
        if nom:
            conn = sqlite3.connect("gestion_ecole.db")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO Cours (nom, enseignant) VALUES (?, ?)", (nom, enseignant))
            conn.commit()
            conn.close()
            self.afficher_cours()
            self.nom_entry.delete(0, tk.END)
            self.enseignant_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Erreur", "Le nom du cours est obligatoire")

    def supprimer_cours(self):
        selected = self.tree.selection()
        if selected:
            id_cours = self.tree.item(selected[0])["values"][0]
            conn = sqlite3.connect("gestion_ecole.db")
            cursor = conn.cursor()
            cursor.execute("DELETE FROM Cours WHERE id=?", (id_cours,))
            conn.commit()
            conn.close()
            self.afficher_cours()
        else:
            messagebox.showwarning("Attention", "Sélectionnez un cours")

    def afficher_cours(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        conn = sqlite3.connect("gestion_ecole.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Cours")
        for cours in cursor.fetchall():
            self.tree.insert("", tk.END, values=cours)
        conn.close()
