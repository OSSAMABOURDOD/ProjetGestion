import sqlite3
import hashlib

def create_connection():
    """Crée une connexion à la base de données SQLite"""
    conn = sqlite3.connect('gestion_ecole.db')
    return conn

def create_tables():
    """Crée les tables nécessaires dans la base de données"""
    conn = create_connection()
    cursor = conn.cursor()
    
    # Table des utilisateurs (pour l'authentification)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Utilisateurs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            mot_de_passe TEXT NOT NULL,
            role TEXT DEFAULT 'utilisateur',
            date_creation DATE DEFAULT CURRENT_DATE
        )
    ''')
    
    # Table des étudiants
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Etudiants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            prenom TEXT NOT NULL,
            email TEXT
        )
    ''')
    
    # Table des cours
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Cours (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            enseignant TEXT
        )
    ''')
    
    # Table des inscriptions
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Inscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_etudiant INTEGER,
            id_cours INTEGER,
            FOREIGN KEY (id_etudiant) REFERENCES Etudiants (id),
            FOREIGN KEY (id_cours) REFERENCES Cours (id)
        )
    ''')
    
    # Créer un utilisateur admin par défaut
    try:
        cursor.execute('''
            INSERT OR IGNORE INTO Utilisateurs (nom, email, mot_de_passe, role)
            VALUES (?, ?, ?, ?)
        ''', ('Administrateur', 'admin@gmail.com', hash_password('admin'), 'admin'))
    except:
        pass
    
    conn.commit()
    conn.close()

def hash_password(password):
    """Hash un mot de passe avec SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verifier_utilisateur(email, mot_de_passe):
    """Vérifie les identifiants de l'utilisateur"""
    conn = create_connection()
    cursor = conn.cursor()
    
    mot_de_passe_hash = hash_password(mot_de_passe)
    cursor.execute('''
        SELECT id, nom, email, role FROM Utilisateurs 
        WHERE email = ? AND mot_de_passe = ?
    ''', (email, mot_de_passe_hash))
    
    utilisateur = cursor.fetchone()
    conn.close()
    
    if utilisateur:
        return {
            'id': utilisateur[0],
            'nom': utilisateur[1],
            'email': utilisateur[2],
            'role': utilisateur[3]
        }
    return None

def creer_utilisateur(nom, email, mot_de_passe, role='utilisateur'):
    """Crée un nouvel utilisateur"""
    conn = create_connection()
    cursor = conn.cursor()
    
    try:
        mot_de_passe_hash = hash_password(mot_de_passe)
        cursor.execute('''
            INSERT INTO Utilisateurs (nom, email, mot_de_passe, role)
            VALUES (?, ?, ?, ?)
        ''', (nom, email, mot_de_passe_hash, role))
        
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        conn.close()
        return False  # Email déjà existant
    except Exception as e:
        print(f"Erreur: {e}")
        conn.close()
        return False

def email_existe(email):
    """Vérifie si un email existe déjà"""
    conn = create_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT id FROM Utilisateurs WHERE email = ?', (email,))
    existe = cursor.fetchone() is not None
    conn.close()
    
    return existe