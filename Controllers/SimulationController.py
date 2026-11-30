from Models.SimulationModel import *


class SimulationController:
    """Extension 4 : sauvegarde et comparaison de simulations.
    Ne modifie JAMAIS les données réelles (lits, séjours...) : seule la table simulations est écrite."""

    NB_MAX_COMPARAISON = 6   # au-delà, le tableau et le graphique deviennent illisibles

    @classmethod
    def enregistrer(cls, nom, resultat, scenario, id_service, nombre, periode=30):
        """resultat = dictionnaire renvoyé par SimulationService.simuler()."""
        nom = (nom or "").strip()
        if not nom:
            raise ValueError("Donne un nom à la simulation avant de l'enregistrer")
        if len(nom) > 100:
            raise ValueError("Le nom est trop long (100 caractères maximum)")
        if resultat is None:
            raise ValueError("Lance d'abord une simulation")
        if scenario not in ("A", "B", "C"):
            raise ValueError("Scénario inconnu")

        alertes = ""
        for x in resultat['alertes']:
            alertes += f"{x} |"
        s = SimulationModel(0, nom, scenario, id_service, nombre, periode,
        resultat["lignes"][0][1], resultat["lignes"][1][1],
        resultat["lignes"][2][1], resultat["lignes"][2][2],alertes)
        s.create()

    @classmethod
    def read(cls):
        return SimulationModel(0, "", "", None, 0, 0, 0, 0, None, None, "").read_all()

    @classmethod
    def delete(cls, id_simulation):
        if not id_simulation:
            raise ValueError("Choisis une simulation à supprimer")
        SimulationModel(id_simulation, "", "", None, 0, 0, 0, 0, None, None, "").delete()

    @classmethod
    def comparer(cls, ids):
        """Renvoie les simulations choisies (dans l'ordre de la liste), prêtes à être comparées."""
        ids = list(ids)
        if len(ids) < 2:
            raise ValueError("Sélectionne au moins 2 simulations à comparer")
        if len(ids) > cls.NB_MAX_COMPARAISON:
            raise ValueError(f"Compare {cls.NB_MAX_COMPARAISON} simulations au maximum")
        choisies = [s for s in cls.read() if s["id_simulation"] in ids]
        if len(choisies) != len(ids):
            raise ValueError("Une des simulations n'existe plus")
        return choisies
