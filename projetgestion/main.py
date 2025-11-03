import tkinter as tk
from tkinter import ttk
from etudiants import EtudiantsUI
from cours import CoursUI
from auth import AuthWindow
import database

class Application:
    def __init__(self, root, utilisateur):
        self.root = root
        self.utilisateur = utilisateur
        self.root.title(f"Système de Gestion d'École - Connecté en tant que {utilisateur['nom']}")
        self.root.geometry("400x400")
        self.root.resizable(True, True)
        
        # Style
        self.style = ttk.Style()
        self.style.configure('TButton', font=('Arial', 12), padding=10)
        
        # Frame principal
        main_frame = ttk.Frame(root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # En-tête avec informations utilisateur
        header_frame = ttk.Frame(main_frame)
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(header_frame, text=f"Connecté: {utilisateur['nom']}", 
                 font=('Arial', 10)).pack(side=tk.LEFT)
        
        ttk.Label(header_frame, text=f"Rôle: {utilisateur['role']}", 
                 font=('Arial', 10)).pack(side=tk.RIGHT)
        
        # Titre
        title_label = ttk.Label(main_frame, text="Système de Gestion d'École", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=20)
        
        # Boutons de navigation
        ttk.Button(main_frame, text="Gérer les Étudiants", 
                  command=self.gerer_etudiants).pack(fill=tk.X, pady=10)
        
        ttk.Button(main_frame, text="Gérer les Cours", 
                  command=self.gerer_cours).pack(fill=tk.X, pady=10)
        
        ttk.Button(main_frame, text="Gérer les Inscriptions", 
                  command=self.gerer_inscriptions).pack(fill=tk.X, pady=10)
        
        # Bouton déconnexion
        ttk.Button(main_frame, text="Déconnexion", 
                  command=self.deconnexion).pack(fill=tk.X, pady=20)
    
    def gerer_etudiants(self):
        EtudiantsUI(self.root)
    
    def gerer_cours(self):
        CoursUI(self.root)
    
    def deconnexion(self):
        """Retourne à l'écran de connexion"""
        self.root.destroy()
        demarrer_application()

def demarrer_application_principale(utilisateur):
    """Démarre l'application principale après connexion"""
    root = tk.Tk()
    app = Application(root, utilisateur)
    root.mainloop()

def demarrer_application():
    """Point d'entrée de l'application"""
    # Créer les tables de la base de données
    database.create_tables()
    
    # Lancer l'authentification
    root = tk.Tk()
    auth_window = AuthWindow(root, demarrer_application_principale)
    root.mainloop()

if __name__ == "__main__":
    demarrer_application()