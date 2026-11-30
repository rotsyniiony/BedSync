from Models.LitModel import *   # comme dans StatService : donne accès à Connexion_base


class SimulationModel:
    """Accès à la table simulations (extension 4). Même style que tes autres modèles."""

    def __init__(self, id_simulation, nom, scenario, id_service, nombre, periode,
                 capacite_avant, capacite_apres, taux_avant, taux_apres, alertes):
        self.id_simulation = id_simulation
        self.nom = nom
        self.scenario = scenario
        self.id_service = id_service
        self.nombre = nombre
        self.periode = periode
        self.capacite_avant = capacite_avant
        self.capacite_apres = capacite_apres
        self.taux_avant = taux_avant
        self.taux_apres = taux_apres
        self.alertes = alertes

    def create(self):
        ma_connexion = None
        curseur = None
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(dictionary=True, buffered=True)
            req = """
                INSERT INTO simulations
                (nom, scenario, id_service, nombre, periode,
                 capacite_avant, capacite_apres, taux_avant, taux_apres, alertes)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            valeurs = (self.nom, self.scenario, self.id_service, self.nombre, self.periode,
                       self.capacite_avant, self.capacite_apres, self.taux_avant, self.taux_apres,
                       self.alertes)
            curseur.execute(req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            if ma_connexion:
                ma_connexion.rollback()
            raise ValueError(f"Erreur d'enregistrement de la simulation: {e}")
        finally:
            if curseur:
                curseur.close()
            if ma_connexion:
                ma_connexion.close()

    def read_all(self):
        liste = []
        ma_connexion = None
        curseur = None
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(dictionary=True, buffered=True)
            req = """
                SELECT sim.*, s.nom_service
                FROM simulations sim
                LEFT JOIN services s ON s.id_service = sim.id_service
                ORDER BY sim.date_creation DESC, sim.id_simulation DESC
            """
            curseur.execute(req)
            liste = curseur.fetchall()
            ma_connexion.commit()
        except Exception as e:
            raise ValueError(f"Erreur de lecture des simulations: {e}")
        finally:
            if curseur:
                curseur.close()
            if ma_connexion:
                ma_connexion.close()
        return liste

    def delete(self):
        ma_connexion = None
        curseur = None
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(dictionary=True, buffered=True)
            curseur.execute("DELETE FROM simulations WHERE id_simulation = %s", (self.id_simulation,))
            ma_connexion.commit()
        except Exception as e:
            if ma_connexion:
                ma_connexion.rollback()
            raise ValueError(f"Erreur de suppression de la simulation: {e}")
        finally:
            if curseur:
                curseur.close()
            if ma_connexion:
                ma_connexion.close()
