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



if __name__ == "__main__":
    app = QApplication(sys.argv)     
    app.setStyleSheet(STYLE)         
    fenetre = Fenetre()
    fenetre.show()
    sys.exit(app.exec_())






