from Models.Connexion_base import *
from datetime import *

class MouvementModel():
    def __init__(self, id_mouvement, id_sejour, id_lit, type_mouvement, date_mouvement, date_fin=None):
        self.id_mouvement = id_mouvement
        self.id_sejour = id_sejour
        self.id_lit = id_lit
        self.type_mouvement = type_mouvement
        self.date_mouvement = date_mouvement
        self.date_fin_mouvement = date_fin

    @classmethod
    def read_mouvement (cls, id):
        res = {}
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(dictionary = True, buffered = True)
            chaine_req = "SELECT * Mouvement WHERE id_sejour = %s AND date_fin_mouvement = %s"
            valeurs = (id, datetime.now())
            curseur.execute(chaine_req, valeurs)
            res = curseur.fetchall()
        except Exception as e:
            print(f"Erreur lors de l'ajout de mouvement : {e}")
        finally:
            curseur.close()
            ma_connexion.close()

    @classmethod
    def cloturer(cls, id):
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor()
            req = "UPDATE mouvement SET date_fin_mouvement = %s WHERE id_mouvement = %s"
            valeurs = (datetime.now(), id)
            curseur.execute(req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur de modification: {e}")
        finally:
            curseur.close()
            ma_connexion.close()


    def get_id_mouvement(self):
        return self._id_mouvement
    def set_id_mouvement(self, id):
        self._id_mouvement = id

    def get_id_sejour(self):
        return self._id_sejour
    def set_id_sejour(self, sejour):
        self._id_sejour = sejour

    def get_id_lit(self):
        return self._id_lit
    def set_id_lit(self, lit):
        self._id_lit  = lit

    def get_type_mouvement(self):
        return self._type_mouvement
    def set_type_mouvement(self, type):
        self._type_mouvement = type

    def get_date_mouvement(self):
        return self._date_mouvement
    def set_date_mouvement(self, date):
        self._date_mouvement = date


    id_mouvement = property(get_id_mouvement, set_id_mouvement)
    id_sejour = property(get_id_sejour, set_id_sejour)
    id_lit = property(get_id_lit, set_id_lit)
    type_mouvement = property(get_type_mouvement, set_type_mouvement)
    date_mouvement = property(get_date_mouvement, set_date_mouvement)


    def create(self):
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor()
            chaine_req = "INSERT INTO Mouvement VALUES(NULL, %s,  %s, %s, %s, %s)"
            valeurs = (self.id_sejour, self.id_lit, self.type_mouvement, self.date_mouvement,self.date_fin_mouvement)
            curseur.execute(chaine_req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur lors de l'ajout de mouvement : {e}")
        finally:
            curseur.close()
            ma_connexion.close()


    @classmethod
    def read_mouvement(cls, id_mouvement):
        liste = []
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(dictionary=True, buffered=True)
            req = "SELECT * FROM Mouvement WHERE id_mouvement = %s"
            valeur = (id_mouvement,)
            curseur.execute(req, valeur)
            liste = curseur.fetchall()
        except Exception as e:
            print(f"Erreur de lecture des mouvements: {e}")
        finally:
            curseur.close()
            ma_connexion.close()
        return liste

    @classmethod
    def read_by_sejour(cls, id_sejour):
        liste = []
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(dictionary=True, buffered=True)
            req = "SELECT * FROM Mouvement WHERE id_sejour = %s"
            valeur = (id_sejour,)
            curseur.execute(req, valeur)
            liste = curseur.fetchall()
        except Exception as e:
            print(f"Erreur de lecture des mouvements: {e}")
        finally:
            curseur.close()
            ma_connexion.close()
        return liste

    @classmethod
    def read_by_type(cls, type):
        liste = []
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(dictionary=True, buffered=True)
            req = "SELECT * FROM Mouvement WHERE type_mouvement = %s"
            valeur = (type,)
            curseur.execute(req, valeur)
            liste = curseur.fetchall()
        except Exception as e:
            print(f"Erreur de lecture des mouvements: {e}")
        finally:
            curseur.close()
            ma_connexion.close()
        return liste

    @classmethod
    def read_by_lit(cls, code):
        liste = []
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(dictionary=True, buffered=True)
            req = "SELECT * FROM Mouvement m JOIN lit l ON m.id_lit = l.id_lit WHERE l.code_lit = %s"
            valeur = (code,)
            curseur.execute(req, valeur)
            liste = curseur.fetchall()
        except Exception as e:
            raise ValueError(f"Erreur de lecture des mouvements: {e}")
        finally:
            curseur.close()
            ma_connexion.close()
        return liste

    def read_all(self):
        liste = []
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(buffered=True, dictionary=True)
            req = "SELECT * FROM Mouvement"
            curseur.execute(req)
            liste = curseur.fetchall()
        except Exception as e:
            raise ValueError(f"Erreur de lecture des mouvements: {e}")
        finally:
            curseur.close()
            ma_connexion.close()
        return liste

    @classmethod
    def read_last_mouvement(cls, id_sejour):
        liste = []
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor(buffered=True, dictionary=True)
            req = "SELECT * FROM Mouvement WHERE id_sejour = %s AND date_fin_mouvement IS NULL"
            valeurs = (id_sejour, )
            curseur.execute(req, valeurs)
            liste = curseur.fetchone()
        except Exception as e:
            raise ValueError(f"Erreur de lecture des mouvements: {e}")
        finally:
            curseur.close()
            ma_connexion.close()
        return liste


    
    def update(self):
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor()
            req = "UPDATE Mouvement SET id_sejour = %s, id_lit = %s, date_mouvement = %s WHERE id_mouvement = %s"
            valeurs = (self.id_sejour, self.id_lit, self.date_mouvement, self.id_mouvement)
            curseur.execute(req, valeurs)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur de modification: {e}")
        finally:
            curseur.close()
            ma_connexion.close()
    def delete(self):
        try:
            ma_connexion = Connexion_base.get_connexion()
            curseur = ma_connexion.cursor()
            req = "DELETE FROM Mouvement WHERE id_mouvement = %s"
            valeur = (self.id_mouvement,)
            curseur.execute(req, valeur)
            ma_connexion.commit()
        except Exception as e:
            print(f"Erreur de suppression: {e}")
        finally:
            curseur.close()
            ma_connexion.close()

    


        