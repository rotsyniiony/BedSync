from datetime import datetime, timedelta
from random import randint, choice, seed as random_seed
random_seed(42)

# Tables à vider (dans l'ordre inverse des dépendances FK).
TABLES_A_VIDER = [
    "alerte",
    "mouvement",
    "indisponibilite",
    "sejour",
    "patient",
    "lit",
    "service",
]


# ---------------------------------------------------------------------------
#  Accès à la base
# ---------------------------------------------------------------------------

def _get_connexion():
    """Récupère une connexion SQLite utilisée par l'application.

    Adapte ici l'import selon la façon dont ton projet ouvre la base
    (par ex. from data.database import get_connection ou
    from data.db import connexion).
    """
    # Exemple courant dans ce type de projet :
    from Models.Connexion_base import get_connexion  # <-- à adapter
    return get_connexion()


# ---------------------------------------------------------------------------
#  Données de démonstration
# ---------------------------------------------------------------------------

SERVICES = [
    # nom, catégorie, description, seuil_occupation, seuil_indispo, statut
    ("Urgences",        "Aigu",       "Service d'urgence 24h/24",              90, 10, "ACTIF"),
    ("Cardiologie",     "Médecine",   "Soins cardiaques spécialisés",          85, 15, "ACTIF"),
    ("Pédiatrie",       "Médecine",   "Soins pour enfants",                    80, 10, "ACTIF"),
    ("Chirurgie",       "Chirurgie",  "Interventions chirurgicales",           85, 15, "ACTIF"),
    ("Réanimation",     "Critique",   "Soins intensifs",                       95,  5, "ACTIF"),
    ("Maternité",       "Médecine",   "Suivi de grossesse et accouchement",    80, 10, "ACTIF"),
    ("Neurologie",      "Médecine",   "Soins neurologiques",                   80, 15, "INACTIF"),
]

# (code_lit, service, état, description)
LITS = [
    # Urgences
    ("LIT-001", "Urgences", "DISPONIBLE",   "Box 1"),
    ("LIT-002", "Urgences", "DISPONIBLE",   "Box 2"),
    ("LIT-003", "Urgences", "OCCUPE",       "Box 3"),
    ("LIT-004", "Urgences", "OCCUPE",       "Box 4"),
    ("LIT-005", "Urgences", "INDISPONIBLE", "Box 5 - maintenance"),
    # Cardiologie
    ("LIT-001", "Cardiologie", "DISPONIBLE", "Chambre 101"),
    ("LIT-002", "Cardiologie", "OCCUPE",     "Chambre 102"),
    ("LIT-003", "Cardiologie", "OCCUPE",     "Chambre 103"),
    ("LIT-004", "Cardiologie", "DISPONIBLE", "Chambre 104"),
    # Pédiatrie
    ("LIT-001", "Pédiatrie", "DISPONIBLE", "Chambre 201"),
    ("LIT-002", "Pédiatrie", "OCCUPE",     "Chambre 202"),
    ("LIT-003", "Pédiatrie", "DISPONIBLE", "Chambre 203"),
    # Chirurgie
    ("LIT-001", "Chirurgie", "DISPONIBLE", "Bloc 1"),
    ("LIT-002", "Chirurgie", "OCCUPE",     "Bloc 2"),
    ("LIT-003", "Chirurgie", "OCCUPE",     "Bloc 3"),
    ("LIT-004", "Chirurgie", "INDISPONIBLE", "Bloc 4 - désinfection"),
    # Réanimation
    ("LIT-001", "Réanimation", "OCCUPE",     "Box réa 1"),
    ("LIT-002", "Réanimation", "OCCUPE",     "Box réa 2"),
    ("LIT-003", "Réanimation", "DISPONIBLE", "Box réa 3"),
    # Maternité
    ("LIT-001", "Maternité", "DISPONIBLE", "Chambre 301"),
    ("LIT-002", "Maternité", "OCCUPE",     "Chambre 302"),
    ("LIT-003", "Maternité", "DISPONIBLE", "Chambre 303"),
]

# (code_patient, date_fiche)
PATIENTS = [
    ("P-0001", "1985-04-12"),
    ("P-0002", "1972-11-03"),
    ("P-0003", "1990-07-21"),
    ("P-0004", "2001-02-15"),
    ("P-0005", "1965-09-30"),
    ("P-0006", "2010-06-08"),
    ("P-0007", "1998-01-19"),
    ("P-0008", "1978-12-25"),
    ("P-0009", "1995-03-14"),
    ("P-0010", "1958-08-02"),
    ("P-0011", "2003-10-11"),
    ("P-0012", "1988-05-27"),
]

# Motifs d'indisponibilité
MOTIFS_INDISPO = [
    "Maintenance technique",
    "Désinfection",
    "Panne électrique",
    "Lit cassé",
    "Nettoyage approfondi",
]


# ---------------------------------------------------------------------------
#  Fonction principale
# ---------------------------------------------------------------------------

def reinitialiser_donnees():
    """Vide la base puis insère les données de démonstration.

    Lève une exception si la base n'est pas accessible. La fenêtre
    principale intercepte et affiche l'erreur via erreur(self, e).
    """
    conn = _get_connexion()
    cur = conn.cursor()

    try:
        cur.execute("PRAGMA foreign_keys = OFF")

        # 1) Vider les tables
        for table in TABLES_A_VIDER:
            cur.execute(f"DELETE FROM {table}")
            # Réinitialise les auto-incréments si la table en a
            cur.execute(f"DELETE FROM sqlite_sequence WHERE name = ?", (table,))

        cur.execute("PRAGMA foreign_keys = ON")

        maintenant = datetime.now()

        # 2) Services -> dictionnaire nom -> id
        id_service = {}
        for nom, categorie, description, seuil_occ, seuil_ind, statut in SERVICES:
            cur.execute(
                """INSERT INTO service
                   (nom_service, categorie_service, desc_service,
                    seuil_occupation, seuil_indispo, statut)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (nom, categorie, description, seuil_occ, seuil_ind, statut),
            )
            id_service[nom] = cur.lastrowid

        # 3) Lits -> dictionnaire code -> id
        id_lit = {}
        for code, service, etat, description in LITS:
            cur.execute(
                """INSERT INTO lit
                   (code_lit, id_service, etat_lit, desc_lit)
                   VALUES (?, ?, ?, ?)""",
                (code, id_service[service], etat, description),
            )
            id_lit[code] = cur.lastrowid

        # 4) Patients -> dictionnaire code -> id
        id_patient = {}
        for code, nom, prenom, naissance, sexe in PATIENTS:
            cur.execute(
                """INSERT INTO patient
                   (code_patient, nom_patient, prenom_patient,
                    date_naissance, sexe_patient)
                   VALUES (?, ?, ?, ?, ?)""",
                (code, nom, prenom, naissance, sexe),
            )
            id_patient[code] = cur.lastrowid

        # 5) Indisponibilités (les lits INDISPONIBLE doivent en avoir une)
        for code, service, etat, description in LITS:
            if etat != "INDISPONIBLE":
                continue
            debut = maintenant - timedelta(days=randint(1, 5), hours=randint(0, 23))
            # Certaines indisponibilités sont déjà terminées
            fin = debut + timedelta(hours=randint(24, 72))
            if fin < maintenant:
                fin = fin  # terminée
            else:
                fin = None  # encore en cours
            cur.execute(
                """INSERT INTO indisponibilite
                   (id_lit, date_debut, date_fin, motif)
                   VALUES (?, ?, ?, ?)""",
                (id_lit[code], debut.strftime("%Y-%m-%d %H:%M:%S"),
                 fin.strftime("%Y-%m-%d %H:%M:%S") if fin else None,
                 choice(MOTIFS_INDISPO)),
            )

        # 6) Séjours + mouvements correspondants
        # On crée un séjour EN_COURS pour chaque lit OCCUPE,
        # et on ajoute quelques séjours TERMINE pour l'historique.
        id_sejour = {}

        for code, service, etat, _desc in LITS:
            if etat != "OCCUPE":
                continue
            patient_code = choice(list(id_patient.keys()))
            date_adm = maintenant - timedelta(days=randint(1, 10),
                                              hours=randint(0, 23))
            cur.execute(
                """INSERT INTO sejour
                   (id_patient, id_service, id_lit, date_admission,
                    date_sortie, statut_sejour)
                   VALUES (?, ?, ?, ?, NULL, 'EN_COURS')""",
                (id_patient[patient_code], id_service[service],
                 id_lit[code], date_adm.strftime("%Y-%m-%d %H:%M:%S")),
            )
            id_sejour[code] = cur.lastrowid

            # Mouvement d'admission associé
            cur.execute(
                """INSERT INTO mouvement
                   (id_lit, id_sejour, type_mouvement, date_mouvement)
                   VALUES (?, ?, 'ADMISSION', ?)""",
                (id_lit[code], cur.lastrowid,
                 date_adm.strftime("%Y-%m-%d %H:%M:%S")),
            )

        # Séjours terminés pour alimenter l'historique / les stats
        for i in range(6):
            code = choice([c for c, _s, e, _d in LITS if e != "INDISPONIBLE"])
            if code in id_sejour:
                continue  # on évite les doublons sur lit occupé
            patient_code = choice(list(id_patient.keys()))
            adm = maintenant - timedelta(days=randint(10, 25))
            sortie = adm + timedelta(days=randint(1, 6),
                                     hours=randint(0, 23))
            cur.execute(
                """INSERT INTO sejour
                   (id_patient, id_service, id_lit, date_admission,
                    date_sortie, statut_sejour)
                   VALUES (?, ?, ?, ?, ?, 'TERMINE')""",
                (id_patient[patient_code], id_service[service],
                 id_lit[code], adm.strftime("%Y-%m-%d %H:%M:%S"),
                 sortie.strftime("%Y-%m-%d %H:%M:%S")),
            )
            sid = cur.lastrowid
            cur.execute(
                """INSERT INTO mouvement
                   (id_lit, id_sejour, type_mouvement, date_mouvement)
                   VALUES (?, ?, 'ADMISSION', ?)""",
                (id_lit[code], sid, adm.strftime("%Y-%m-%d %H:%M:%S")),
            )
            cur.execute(
                """INSERT INTO mouvement
                   (id_lit, id_sejour, type_mouvement, date_mouvement)
                   VALUES (?, ?, 'SORTIE', ?)""",
                (id_lit[code], sid, sortie.strftime("%Y-%m-%d %H:%M:%S")),
            )

        # 7) Alertes de démo (une ou deux pour la page Alertes)
        # Urgences à 80% d'occupation (2 occupés / 5 lits = 40% -> pas d'alerte),
        # on force une alerte fictive pour montrer la page.
        cur.execute(
            """INSERT INTO alerte
               (date_alerte, type_alerte, id_service, description,
                regle, statut_alerte)
               VALUES (?, ?, ?, ?, ?, 'ACTIVE')""",
            (maintenant.strftime("%Y-%m-%d %H:%M:%S"),
             "SEUIL_INDISPO", id_service["Urgences"],
             "Taux d'indisponibilité élevé (démo)",
             "seuil_indispo"),
        )

        conn.commit()

    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()