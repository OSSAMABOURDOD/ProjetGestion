import tkinter as tk
from tkinter import ttk, messagebox
from database import verifier_utilisateur, creer_utilisateur, email_existe

class AuthWindow:
    def __init__(self, root, on_login_success):
        self.root = root
        self.root.title("Gestion Ecole Authentification")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg='#f0f0f0')
        
        self.on_login_success = on_login_success
        
        # Centrer la fenêtre
        self.center_window()
        
        self.creer_interface()
    
    def center_window(self):
        """Centrer la fenêtre sur l'écran"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry('{}x{}+{}+{}'.format(width, height, x, y))
    
    def creer_interface(self):
        """Crée l'interface d'authentification"""
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=30, pady=30)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Titre
        title_label = tk.Label(main_frame, text="Gestion Ecole Authentification", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0', fg='#333333')
        title_label.pack(pady=(0, 30))
        
        # Champ Email
        email_frame = tk.Frame(main_frame, bg='#f0f0f0')
        email_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(email_frame, text="Email:", font=('Arial', 10), 
                bg='#f0f0f0', fg='#333333').pack(anchor='w')
        
        self.email_entry = tk.Entry(email_frame, font=('Arial', 12), 
                                   relief='solid', bd=1, highlightthickness=1)
        self.email_entry.pack(fill=tk.X, pady=(5, 0))
        self.email_entry.insert(0, "admin@gmail.com")
        self.email_entry.configure(highlightbackground='#cccccc', highlightcolor='#0078d4')
        
        # Champ Mot de passe
        password_frame = tk.Frame(main_frame, bg='#f0f0f0')
        password_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(password_frame, text="Mot de passe:", font=('Arial', 10), 
                bg='#f0f0f0', fg='#333333').pack(anchor='w')
        
        self.password_entry = tk.Entry(password_frame, font=('Arial', 12), 
                                      show="•", relief='solid', bd=1, highlightthickness=1)
        self.password_entry.pack(fill=tk.X, pady=(5, 0))
        self.password_entry.insert(0, "admin")
        self.password_entry.configure(highlightbackground='#cccccc', highlightcolor='#0078d4')
        
        # Bouton Créer un compte
        create_account_btn = tk.Button(main_frame, text="Créer un compte", 
                                      font=('Arial', 10, 'bold'),
                                      bg='#28a745', fg='white',
                                      relief='flat', padx=20, pady=8,
                                      cursor='hand2',
                                      command=self.afficher_inscription)
        create_account_btn.pack(fill=tk.X, pady=(0, 10))
        create_account_btn.bind("<Enter>", lambda e: create_account_btn.configure(bg='#218838'))
        create_account_btn.bind("<Leave>", lambda e: create_account_btn.configure(bg='#28a745'))
        
        # Bouton Login
        login_btn = tk.Button(main_frame, text="Login", 
                             font=('Arial', 12, 'bold'),
                             bg='#0078d4', fg='white',
                             relief='flat', padx=20, pady=10,
                             cursor='hand2',
                             command=self.se_connecter)
        login_btn.pack(fill=tk.X, pady=(0, 20))
        login_btn.bind("<Enter>", lambda e: login_btn.configure(bg='#0063b1'))
        login_btn.bind("<Leave>", lambda e: login_btn.configure(bg='#0078d4'))
        
        # Lien mot de passe oublié
        forgot_pwd_label = tk.Label(main_frame, text="Mot de passe oublié?", 
                                   font=('Arial', 9), bg='#f0f0f0', fg='#0078d4',
                                   cursor='hand2')
        forgot_pwd_label.pack()
        forgot_pwd_label.bind("<Button-1>", lambda e: self.mot_de_passe_oublie())
        
        # Lier la touche Entrée au bouton de connexion
        self.root.bind('<Return>', lambda event: self.se_connecter())
        
        # Focus sur le champ email
        self.email_entry.focus()
    
    def afficher_inscription(self):
        """Affiche le formulaire d'inscription dans une nouvelle fenêtre"""
        inscription_window = tk.Toplevel(self.root)
        inscription_window.title("Créer un compte")
        inscription_window.geometry("400x500")
        inscription_window.resizable(False, False)
        inscription_window.configure(bg='#f0f0f0')
        inscription_window.transient(self.root)
        inscription_window.grab_set()
        
        # Centrer la fenêtre
        inscription_window.update_idletasks()
        width = inscription_window.winfo_width()
        height = inscription_window.winfo_height()
        x = (inscription_window.winfo_screenwidth() // 2) - (width // 2)
        y = (inscription_window.winfo_screenheight() // 2) - (height // 2)
        inscription_window.geometry('{}x{}+{}+{}'.format(width, height, x, y))
        
        # Frame principal
        main_frame = tk.Frame(inscription_window, bg='#f0f0f0', padx=30, pady=30)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Titre
        title_label = tk.Label(main_frame, text="Créer un compte", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0', fg='#333333')
        title_label.pack(pady=(0, 30))
        
        # Champ Nom complet
        nom_frame = tk.Frame(main_frame, bg='#f0f0f0')
        nom_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(nom_frame, text="Nom complet:", font=('Arial', 10), 
                bg='#f0f0f0', fg='#333333').pack(anchor='w')
        
        nom_entry = tk.Entry(nom_frame, font=('Arial', 12), 
                            relief='solid', bd=1, highlightthickness=1)
        nom_entry.pack(fill=tk.X, pady=(5, 0))
        nom_entry.configure(highlightbackground='#cccccc', highlightcolor='#0078d4')
        
        # Champ Email
        email_frame = tk.Frame(main_frame, bg='#f0f0f0')
        email_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(email_frame, text="Email:", font=('Arial', 10), 
                bg='#f0f0f0', fg='#333333').pack(anchor='w')
        
        email_insc_entry = tk.Entry(email_frame, font=('Arial', 12), 
                                   relief='solid', bd=1, highlightthickness=1)
        email_insc_entry.pack(fill=tk.X, pady=(5, 0))
        email_insc_entry.configure(highlightbackground='#cccccc', highlightcolor='#0078d4')
        
        # Champ Mot de passe
        password_frame = tk.Frame(main_frame, bg='#f0f0f0')
        password_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(password_frame, text="Mot de passe:", font=('Arial', 10), 
                bg='#f0f0f0', fg='#333333').pack(anchor='w')
        
        password_insc_entry = tk.Entry(password_frame, font=('Arial', 12), 
                                      show="•", relief='solid', bd=1, highlightthickness=1)
        password_insc_entry.pack(fill=tk.X, pady=(5, 0))
        password_insc_entry.configure(highlightbackground='#cccccc', highlightcolor='#0078d4')
        
        # Champ Confirmation mot de passe
        confirm_frame = tk.Frame(main_frame, bg='#f0f0f0')
        confirm_frame.pack(fill=tk.X, pady=(0, 25))
        
        tk.Label(confirm_frame, text="Confirmer le mot de passe:", font=('Arial', 10), 
                bg='#f0f0f0', fg='#333333').pack(anchor='w')
        
        confirm_entry = tk.Entry(confirm_frame, font=('Arial', 12), 
                               show="•", relief='solid', bd=1, highlightthickness=1)
        confirm_entry.pack(fill=tk.X, pady=(5, 0))
        confirm_entry.configure(highlightbackground='#cccccc', highlightcolor='#0078d4')
        
        # Bouton Créer le compte
        def creer_compte():
            nom = nom_entry.get()
            email = email_insc_entry.get()
            password = password_insc_entry.get()
            confirm = confirm_entry.get()
            
            # Validation
            if not nom or not email or not password or not confirm:
                messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
                return
            
            if password != confirm:
                messagebox.showerror("Erreur", "Les mots de passe ne correspondent pas")
                return
            
            if len(password) < 4:
                messagebox.showerror("Erreur", "Le mot de passe doit contenir au moins 4 caractères")
                return
            
            if email_existe(email):
                messagebox.showerror("Erreur", "Cet email est déjà utilisé")
                return
            
            # Créer le compte
            if creer_utilisateur(nom, email, password):
                messagebox.showinfo("Succès", "Compte créé avec succès! Vous pouvez maintenant vous connecter.")
                inscription_window.destroy()
            else:
                messagebox.showerror("Erreur", "Erreur lors de la création du compte")
        
        create_btn = tk.Button(main_frame, text="Créer le compte", 
                              font=('Arial', 12, 'bold'),
                              bg='#28a745', fg='white',
                              relief='flat', padx=20, pady=10,
                              cursor='hand2',
                              command=creer_compte)
        create_btn.pack(fill=tk.X, pady=(0, 15))
        create_btn.bind("<Enter>", lambda e: create_btn.configure(bg='#218838'))
        create_btn.bind("<Leave>", lambda e: create_btn.configure(bg='#28a745'))
        
        # Bouton Retour
        back_btn = tk.Button(main_frame, text="Retour", 
                            font=('Arial', 10),
                            bg='#6c757d', fg='white',
                            relief='flat', padx=20, pady=8,
                            cursor='hand2',
                            command=inscription_window.destroy)
        back_btn.pack(fill=tk.X)
        back_btn.bind("<Enter>", lambda e: back_btn.configure(bg='#5a6268'))
        back_btn.bind("<Leave>", lambda e: back_btn.configure(bg='#6c757d'))
        
        # Focus sur le champ nom
        nom_entry.focus()
    
    def se_connecter(self):
        """Gère la connexion de l'utilisateur"""
        email = self.email_entry.get()
        password = self.password_entry.get()
        
        if not email or not password:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")
            return
        
        utilisateur = verifier_utilisateur(email, password)
        
        if utilisateur:
            messagebox.showinfo("Succès", f"Bienvenue {utilisateur['nom']}!")
            self.root.destroy()
            self.on_login_success(utilisateur)
        else:
            messagebox.showerror("Erreur", "Email ou mot de passe incorrect")
    
    def mot_de_passe_oublie(self):
        """Gère la réinitialisation du mot de passe"""
        messagebox.showinfo("Information", "Veuillez contacter l'administrateur pour réinitialiser votre mot de passe.")