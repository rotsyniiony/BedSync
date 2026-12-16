from datetime import datetime, timedelta
from random import randint, choice, seed as random_seed

random_seed(42)


TABLES_A_VIDER = [
    "alertes",
    "simulations",
    "mouvement",
    "indispo",
    "sejour",
    "patient",
    "lit",
    "services",
]



def _get_connexion():
    from Models.Connexion_base import Connexion_base  
    return Connexion_base.get_connexion()



# (nom_service, categorie, description, seuil_occupation, seuil_indispo, statut)
SERVICES = [
    ("Cardiologie",        "Médecine",  "Prise en charge des maladies cardiaques et vasculaires", 85, 15, "ACTIF"),
    ("Urologie",           "Chirurgie", "Pathologies des voies urinaires et de l'appareil génital masculin", 80, 20, "ACTIF"),
    ("Ophtalmologie",      "Chirurgie", "Chirurgie et soins des yeux", 80, 20, "ACTIF"),
    ("Chirurgie générale", "Chirurgie", "Interventions chirurgicales générales et suites opératoires", 80, 10, "ACTIF"),
    ("Psychologie",        "Médecine",  "Prise en charge de la santé mentale", 85, 15, "ACTIF"),
]

# (code_lit, service, etat_lit, description)
LITS = [
    # Cardiologie (8 lits)
    ("LIT-001", "Cardiologie", "DISPONIBLE",   "Lit médicalisé avec monitoring cardiaque"),
    ("LIT-002", "Cardiologie", "DISPONIBLE",   "Lit médicalisé avec monitoring cardiaque"),
    ("LIT-003", "Cardiologie", "OCCUPE",       "Lit médicalisé avec monitoring cardiaque"),
    ("LIT-004", "Cardiologie", "DISPONIBLE",   "Lit médicalisé avec monitoring cardiaque"),
    ("LIT-005", "Cardiologie", "OCCUPE",       "Lit médicalisé standard"),
    ("LIT-006", "Cardiologie", "OCCUPE",       "Lit médicalisé standard"),
    ("LIT-007", "Cardiologie", "OCCUPE",       "Lit médicalisé standard"),
    ("LIT-008", "Cardiologie", "INDISPONIBLE", "Lit médicalisé standard"),
    # Urologie (10 lits)
    ("LIT-009", "Urologie", "DISPONIBLE",   "Lit pour suites opératoires urologiques"),
    ("LIT-010", "Urologie", "OCCUPE",       "Lit pour suites opératoires urologiques"),
    ("LIT-011", "Urologie", "DISPONIBLE",   "Lit pour suites opératoires urologiques"),
    ("LIT-012", "Urologie", "DISPONIBLE",   "Lit médicalisé standard"),
    ("LIT-013", "Urologie", "DISPONIBLE",   "Lit médicalisé standard"),
    ("LIT-014", "Urologie", "OCCUPE",       "Lit médicalisé standard"),
    ("LIT-015", "Urologie", "DISPONIBLE",   "Lit médicalisé standard"),
    ("LIT-016", "Urologie", "DISPONIBLE",   "Lit médicalisé standard"),
    ("LIT-017", "Urologie", "DISPONIBLE",   "Lit médicalisé standard"),
    ("LIT-018", "Urologie", "DISPONIBLE",   "Lit médicalisé standard"),
    # Ophtalmologie (10 lits)
    ("LIT-019", "Ophtalmologie", "OCCUPE",     "Lit pour chirurgie ophtalmologique"),
    ("LIT-020", "Ophtalmologie", "DISPONIBLE", "Lit pour chirurgie ophtalmologique"),
    ("LIT-021", "Ophtalmologie", "DISPONIBLE", "Lit pour chirurgie ophtalmologique"),
    ("LIT-022", "Ophtalmologie", "INDISPONIBLE", "Lit pour chirurgie ophtalmologique"),
    ("LIT-023", "Ophtalmologie", "OCCUPE",     "Lit pour chirurgie ophtalmologique"),
    ("LIT-024", "Ophtalmologie", "OCCUPE",     "Lit pour chirurgie ophtalmologique"),
    ("LIT-025", "Ophtalmologie", "OCCUPE",     "Lit médicalisé standard"),
    ("LIT-026", "Ophtalmologie", "DISPONIBLE", "Lit médicalisé standard"),
    ("LIT-027", "Ophtalmologie", "DISPONIBLE", "Lit médicalisé standard"),
    ("LIT-028", "Ophtalmologie", "DISPONIBLE", "Lit médicalisé standard"),
    # Chirurgie générale (10 lits)
    ("LIT-029", "Chirurgie générale", "OCCUPE",     "Lit post-opératoire"),
    ("LIT-030", "Chirurgie générale", "DISPONIBLE", "Lit post-opératoire"),
    ("LIT-031", "Chirurgie générale", "DISPONIBLE", "Lit post-opératoire"),
    ("LIT-032", "Chirurgie générale", "OCCUPE",     "Lit post-opératoire"),
    ("LIT-033", "Chirurgie générale", "OCCUPE",     "Lit post-opératoire"),
    ("LIT-034", "Chirurgie générale", "OCCUPE",     "Lit médicalisé standard"),
    ("LIT-035", "Chirurgie générale", "INDISPONIBLE", "Lit médicalisé standard"),
    ("LIT-036", "Chirurgie générale", "OCCUPE",     "Lit médicalisé standard"),
    ("LIT-037", "Chirurgie générale", "OCCUPE",     "Lit médicalisé standard"),
    ("LIT-038", "Chirurgie générale", "OCCUPE",     "Lit médicalisé standard"),
    # Psychologie (1 lit de démo)
    ("LIT-039", "Psychologie", "DISPONIBLE", "Lit standard"),
]

# Motifs d'indisponibilité
MOTIFS_INDISPO = [
    "Maintenance préventive",
    "Désinfection approfondie",
    "Réparation du système électrique du lit",
    "Remplacement du matelas",
    "Nettoyage suite à isolement",
]


def _vider_tables(cur):
    """Vide toutes les tables de démo et remet les AUTO_INCREMENT à 1."""
    # Désactivation des FK (MySQL)
    cur.execute("SET FOREIGN_KEY_CHECKS = 0")
    for table in TABLES_A_VIDER:
        cur.execute(f"DELETE FROM {table}")
        cur.execute(f"ALTER TABLE {table} AUTO_INCREMENT = 1")
    cur.execute("SET FOREIGN_KEY_CHECKS = 1")


def reinitialiser_donnees():

    conn = _get_connexion()
    cur = conn.cursor()

    try:
        _vider_tables(cur)

        maintenant = datetime.now()

        # ----- 1) Services -------------------------------------------------
        id_service = {}
        for nom, categorie, description, seuil_occ, seuil_ind, statut in SERVICES:
            cur.execute(
                """INSERT INTO services
                   (nom_service, categorie_service, desc_service,
                    seuil_occupation, seuil_indispo, statut)
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (nom, categorie, description, seuil_occ, seuil_ind, statut),
            )
            id_service[nom] = cur.lastrowid

        # ----- 2) Lits -----------------------------------------------------
        id_lit = {}
        for code, service, etat, description in LITS:
            cur.execute(
                """INSERT INTO lit
                   (id_service, code_lit, etat_lit, desc_lit)
                   VALUES (%s, %s, %s, %s)""",
                (id_service[service], code, etat, description),
            )
            id_lit[code] = cur.lastrowid

        # ----- 3) Patients -------------------------------------------------
        # (code_patient, date_fiche) — la table patient n'a que ces 2 colonnes utiles
        id_patient = {}
        for i in range(1, 41):
            code = f"P-{i:04d}"
            date_fiche = (maintenant - timedelta(days=randint(0, 60))).strftime("%Y-%m-%d")
            cur.execute(
                """INSERT INTO patient (code_patient, date_fiche)
                   VALUES (%s, %s)""",
                (code, date_fiche),
            )
            id_patient[code] = cur.lastrowid

        # ----- 4) Indisponibilités ----------------------------------------
        # Chaque lit INDISPONIBLE a une ligne dans indispo.
        # On en ajoute aussi quelques-unes terminées pour l'historique.
        for code, service, etat, _desc in LITS:
            if etat != "INDISPONIBLE":
                continue
            debut = maintenant - timedelta(days=randint(1, 6))
            fin = debut + timedelta(days=randint(1, 5))
            # Certaines sont encore en cours (date_fin NULL) pour la démo
            fin_val = None if fin > maintenant else fin
            cur.execute(
                """INSERT INTO indispo (id_lit, date_debut, date_fin, motif)
                   VALUES (%s, %s, %s, %s)""",
                (
                    id_lit[code],
                    debut.strftime("%Y-%m-%d"),
                    fin_val.strftime("%Y-%m-%d") if fin_val else None,
                    choice(MOTIFS_INDISPO),
                ),
            )

        # ----- 5) Séjours EN_COURS + mouvement ADMISSION ------------------
        # Pour chaque lit OCCUPE, on crée un séjour en cours et son mouvement.
        sejours_en_cours = {}  # code_lit -> id_sejour
        liste_patients = list(id_patient.keys())

        for code, service, etat, _desc in LITS:
            if etat != "OCCUPE":
                continue
            patient_code = choice(liste_patients)
            date_adm = maintenant - timedelta(days=randint(1, 10))
            cur.execute(
                """INSERT INTO sejour
                   (id_patient, id_service, id_lit, date_admission,
                    date_sortie, statut_sejour)
                   VALUES (%s, %s, %s, %s, NULL, 'EN_COURS')""",
                (
                    id_patient[patient_code],
                    id_service[service],
                    id_lit[code],
                    date_adm.strftime("%Y-%m-%d"),
                ),
            )
            sid = cur.lastrowid
            sejours_en_cours[code] = sid
            cur.execute(
                """INSERT INTO mouvement
                   (id_sejour, id_lit, type_mouvement, date_mouvement,
                    date_fin_mouvement)
                   VALUES (%s, %s, 'ADMISSION', %s, NULL)""",
                (sid, id_lit[code], date_adm.strftime("%Y-%m-%d %H:%M:%S")),
            )


        lits_non_indispos = [c for c, _s, e, _d in LITS if e != "INDISPONIBLE"]
        for _ in range(15):
            code = choice(lits_non_indispos)
            service = next(s for c, s, _e, _d in LITS if c == code)
            patient_code = choice(liste_patients)
            adm = maintenant - timedelta(days=randint(5, 30))
            duree = randint(1, 7)
            sortie = adm + timedelta(days=duree)
            cur.execute(
                """INSERT INTO sejour
                   (id_patient, id_service, id_lit, date_admission,
                    date_sortie, statut_sejour)
                   VALUES (%s, %s, %s, %s, %s, 'TERMINE')""",
                (
                    id_patient[patient_code],
                    id_service[service],
                    id_lit[code],
                    adm.strftime("%Y-%m-%d"),
                    sortie.strftime("%Y-%m-%d"),
                ),
            )
            sid = cur.lastrowid
            cur.execute(
                """INSERT INTO mouvement
                   (id_sejour, id_lit, type_mouvement, date_mouvement)
                   VALUES (%s, %s, 'ADMISSION', %s)""",
                (sid, id_lit[code], adm.strftime("%Y-%m-%d %H:%M:%S")),
            )
            cur.execute(
                """INSERT INTO mouvement
                   (id_sejour, id_lit, type_mouvement, date_mouvement)
                   VALUES (%s, %s, 'SORTIE', %s)""",
                (sid, id_lit[code], sortie.strftime("%Y-%m-%d %H:%M:%S")),
            )

        # ----- 7) Alertes de démonstration --------------------------------
        # Une alerte non résolue pour illustrer la page Alertes.
        cur.execute(
            """INSERT INTO alertes
               (id_service, type_alerte, description, date_alerte,
                date_resolution, regle, statut_alerte)
               VALUES (%s, %s, %s, %s, NULL, %s, 'NON_RESOLUE')""",
            (
                id_service["Ophtalmologie"],
                "OCCUPATION_ELEVEE",
                "Le taux d'occupation dépasse le seuil défini pour le service",
                maintenant.strftime("%Y-%m-%d %H:%M:%S"),
                1,
            ),
        )

        # ----- 8) Simulations (facultatif) --------------------------------
        # Une simulation enregistrée pour illustrer la page Simulation.
        cur.execute(
            """INSERT INTO simulations
               (nom, scenario, id_service, nombre, periode,
                capacite_avant, capacite_apres, taux_avant, taux_apres,
                alertes, date_creation)
               VALUES (%s, %s, NULL, %s, %s, %s, %s, %s, %s, %s, %s)""",
            (
                f"SIMULATION {maintenant.strftime('%Y-%m-%d %H:%M:%S')}",
                "A",
                5,
                30,
                25,
                60,
                70.5,
                110.0,
                "Risque de saturation : la demande dépasse la capacité. |",
                maintenant.strftime("%Y-%m-%d %H:%M:%S"),
            ),
        )

        conn.commit()

    except Exception:
        conn.rollback()
        raise
    finally:
        try:
            conn.close()
        except Exception:
            pass