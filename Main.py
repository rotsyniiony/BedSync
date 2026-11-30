from Models.LitModel import *
from Models.PatientModel import *
from Controllers.LitController import *
from Controllers.PatientController import *
from Controllers.ServiceController import *
from Controllers.SejourController import *
from Controllers.MouvementController import *
from Controllers.IndispoController import *
from Models.ServiceModel import *
from Services.StatService import *
from Services.Detecteur import * 
import sys
from PyQt5.QtWidgets import QApplication
from Views.vue_menu_lateral import *


from Views.vue_menu_lateral import Fenetre, STYLE

if __name__ == "__main__":
    app = QApplication(sys.argv)      # une seule application, créée avant tout widget
    app.setStyleSheet(STYLE)          # le style de la vue
    fenetre = Fenetre()
    fenetre.show()
    sys.exit(app.exec_())


#print(StatService.serie_occupation(datetime.today() , datetime.today() + timedelta(days=3)))

#print(type(StatService.duree_moyenne_sejour()))

"""print(PatientController.patient_sans_sejour())
print(LitController.read())
print(SejourModel.read_sejour(20))

ServiceController.create("acac", "ipip", "ok", 12, "ACTIF")


print(StatService.serie_occupation(datetime(2026, 10, 24), datetime(2026, 10, 28)))
t = StatService.serie_occupation(datetime(2026, 10, 24), datetime(2026, 10, 28))
print(t)
print("pppp")
t = StatService.service_seuil_eleve()
print(t)
print(StatService.taux_instantanee())

StatService.periode_depassement(datetime(2026, 10, 28), datetime(2026, 10, 29), 2)

print(StatService.taux_periode(datetime(2026, 10, 28), datetime(2026, 10, 29)))
print(StatService.duree_moyenne_sejour())
print(StatService.service_et_seuil_occupations())
print(StatService.periode_depassement(d1=None, d2=None, id_service=None))
print("Nb lits service")
print(StatService.nb_lits_service())

print("ALERTES")
print(AlerteModel.alerte_active(2, "OCCUPATION_ELEVEE"))
print("EVALUATION DES ALERTES")
Detecteur.evaluation_alerte()"""

##PATIENT

#PatientController.create()
##PatientController.update(9, 13, datetime(2026, 6, 7))
#l = PatientController.read()
#for x in (l):
#    print(x)

##PatientController.delete(4)


##SERVICE

#ServiceController.create("1", "ophtalmologie", "pour les yeux", 20, "ACTIF")
#ServiceController.update(1, "nom", "toto", "desc", 12, "VI")
#l = ServiceController.read()
#for x in (l):
#    print(x)
#ServiceController.delete(1)
#ServiceController.desactiver(2)


#LIT

#LitController.create(id_service=2, desc_lit="description: pour chirurgie ophtalmologie")

#LitController.update(id_lit=1, code_lit=1, id_service=2, desc_lit="description: pour chirurgie ophtalmologie", etat_lit="INDISPONIBLE")
#l = LitController.read()
#for x in (l):
#    print(x)
#LitController.delete(1)
#t = LitController.rechercher_lit(code_lit=2)
#for x in t.items():
#    print(x)
#t = LitController.consulter_lit_etat("DISPONIBLE")

#for x in t:
#    print(x)
#t = LitController.compter_lits_service(2)
#for x in t.items():
#    print(x)

#t = LitController.compter_lits_etablissement()
#for x in t.items():
#    print(x)



#SEJOUR

#SejourController.create(id_lit=2, id_patient=14, id_service=2)

#SejourController.cloturer(id_s=6)
#SejourController.transferer(id_lit=4, id_sejour=9)
#SejourController.update(id_sejour=1, id_lit=1, id_patient=5, id_service=1, date_admission=datetime(2026, 6, 7), date_sortie=datetime(2026, 6, 8))
#l = SejourController.read()
#for x in (l):
#    print(x)
#SejourController.delete(1)

#MOUVEMENTS
#MouvementController.create(id_sejour=2, id_lit=1, type_mouvement="Transfert", date_mouvement=datetime(2026, 10, 22))

#MouvementController.update(id_mouvement=1, id_sejour=2, id_lit=1, type_mouvement="Transfert", date_mouvement=datetime(2026, 10, 22))
#l = MouvementController.read()
#for x in (l):
#    print(x)
#MouvementController.delete(1)


#INDISPO
#IndispoController.create(id_lit=1, motif="rien", date_debut=datetime(2026, 8, 7), date_fin=datetime(2026, 8, 7))

#IndispoController.cloturer(5)

#IndispoController.update(id_indispo=1, id_lit=1, motif="rien tout", date_debut=datetime(2026, 8, 7), date_fin=datetime(2026, 8, 7))
#l = IndispoController.read()
#for x in (l):
#    print(x)
#IndispoController.delete(1)





