from tkiteasy import *
import random
import math

N = 25 #nombre de cases dans une ligne/colonne
NBV = 10
ECHELLE = 25

class PVC:
    def __init__(self):
        self.creer_plateau()
        self.g = ouvrirFenetre(N * ECHELLE, N * ECHELLE)
        self.menu()

    #on initialise nos villes
    def creer_plateau(self):
        self.plateau = {}
        for i in range(NBV):
            vx, vy = random.randint(1, N - 2), random.randint(1, N - 2)
            while (vx, vy) in self.plateau:
                vx, vy = random.randint(1, N - 2), random.randint(1, N - 2)
            self.plateau[(vx, vy)] = 1
        #notre ville de depart est aléatoirement choisie parmi nos villes
        self.depart = random.choice(list(self.plateau.keys()))

    #on peut afficher notre plan de ville
    def afficher_tableau(self):
        self.tableau = [[0 for _ in range(N)] for _ in range(N)]
        for i in range(N):
            for j in range(N):
                if (i, j) in self.plateau:
                    self.tableau[i][j] = 1
        for i in range(N):
            print(self.tableau[i])

    #on lance le menu
    def menu(self):
        self.bg = self.g.afficherImage(0,0,"./bg.png",N * ECHELLE, N * ECHELLE)
        clic = self.g.attendreClic()

        #il faut cliquer jusqu'à ce qu'on choisisse qqch
        while not((N*ECHELLE//3.5 < clic.x < N*2*ECHELLE//2.8 and
               N*2*ECHELLE//8 < clic.y < N*6.5*ECHELLE//8) or
                  (0.55*(N *ECHELLE) <= clic.x <= 0.69*(N *ECHELLE)
            and 0.88*(N *ECHELLE) <= clic.y <= 0.91*(N *ECHELLE))
                  or
                  (0.31 * (N * ECHELLE) <= clic.x <= 0.5 * (N * ECHELLE)
                   and 0.88 * (N * ECHELLE) <= clic.y <= 0.91 * (N * ECHELLE))
        ):
            clic = self.g.attendreClic()

        #on verifie les coordonnés cliquées
        if N*ECHELLE//3.5 < clic.x < N*2*ECHELLE//2.8:
            if N*2*ECHELLE//8 < clic.y < N*3*ECHELLE//8:
                self.menu_coop()
            elif N*3*ECHELLE//8 < clic.y < N*4.15*ECHELLE//8:
                self.init_graphique()
                self.glouton()
                self.finish()
            elif N*4.15*ECHELLE//8 < clic.y < N*5.3*ECHELLE//8:
                if NBV > 10:
                    self.g.afficherTexte("Le nombre de villes maximal pour ce mode de jeu est 10",
                        (N * ECHELLE) // 2, (N * ECHELLE) // 2, "white")
                    self.g.attendreClic()
                    self.menu()
                else:
                    self.init_graphique()
                    self.optimale()
                    self.finish()
            elif N*5.3*ECHELLE//8 < clic.y < N*6.5*ECHELLE//8:
                self.menu_2opt()
            elif (0.55*(N *ECHELLE) <= clic.x <= 0.69*(N *ECHELLE)
                  and 0.88*(N *ECHELLE) <= clic.y <= 0.91*(N *ECHELLE)):
                self.g.fermerFenetre()
            elif (0.31*(N *ECHELLE) <= clic.x <= 0.5*(N *ECHELLE)
                  and 0.88*(N *ECHELLE) <= clic.y <= 0.91*(N *ECHELLE)):
                self.options()

    #on initialise le jeu choisi
    def init_graphique(self):
        self.g.supprimer(self.bg)
        self.bg_jeu = self.g.afficherImage(0,0,"./bg_jeu.png",N *ECHELLE,N *ECHELLE)

        for (i, j) in self.plateau:
            if (i, j) == self.depart:
                self.g.afficherImage(i * ECHELLE - ECHELLE*4/5,j * ECHELLE - ECHELLE*4/5 ,"./boule_rouge.png",ECHELLE)
            else:
                self.g.afficherImage(i * ECHELLE - ECHELLE*4/5 ,j * ECHELLE - ECHELLE*4/5,"./boule_vert.png",ECHELLE)

    #a la fin de chaque jeu on demande au joueur s'il veut rejouer
    def finish(self):
        self.g.afficherImage(0,0,"finish.jpg",N *ECHELLE,N *ECHELLE)
        click = self.g.attendreClic()
        while not(0.31*(N *ECHELLE) <= click.x <= 0.48*(N *ECHELLE) and 0.6*(N *ECHELLE) <= click.y <= 0.66*(N *ECHELLE) or 0.54*(N *ECHELLE) <= click.x <= 0.7*(N *ECHELLE) and 0.6*(N *ECHELLE) <= click.y <= 0.66*(N *ECHELLE)):
            click = self.g.attendreClic()
        if 0.31*(N *ECHELLE) <= click.x <= 0.48*(N *ECHELLE) and 0.6*(N *ECHELLE) <= click.y <= 0.66*(N *ECHELLE):
            self.menu()
        elif 0.54*(N *ECHELLE) <= click.x <= 0.7*(N *ECHELLE) and 0.6*(N *ECHELLE) <= click.y <= 0.66*(N *ECHELLE):
            self.g.fermerFenetre()

    #si le joueur veut jouer en coop il doit choisir le nombre de joueurs(2-4)
    def menu_coop(self):
        self.g.afficherImage(0,0,"coop.png",N *ECHELLE,N *ECHELLE)
        clic = self.g.attendreClic()
        # il faut cliquer jusqu'à ce qu'on choisisse qqch
        while not((N*ECHELLE//3.5 < clic.x < N*2*ECHELLE//2.8 and
                   N*2*ECHELLE//8 < clic.y < N*6.5*ECHELLE//8) or
                  (0.55*(N *ECHELLE) <= clic.x <= 0.69*(N *ECHELLE)
                   and 0.88*(N *ECHELLE) <= clic.y <= 0.91*(N *ECHELLE)
                  or (0.31*(N *ECHELLE) <= clic.x <= 0.5*(N *ECHELLE)
                  and 0.88*(N *ECHELLE) <= clic.y <= 0.91*(N *ECHELLE)))
        ):
            clic = self.g.attendreClic()

        #on verifie les coordonnés cliquées
        if N*ECHELLE//3.5 < clic.x < N*2*ECHELLE//2.8:
            if N*2*ECHELLE//8 < clic.y < N*3*ECHELLE//8:
                self.init_graphique()
                self.jouer(2)
                self.finish()
            elif N*3*ECHELLE//8 < clic.y < N*4.15*ECHELLE//8:
                self.init_graphique()
                self.jouer(3)
                self.finish()
            elif N*4.15*ECHELLE//8 < clic.y < N*5.3*ECHELLE//8:
                self.init_graphique()
                self.jouer(4)
                self.finish()
            elif N*5.3*ECHELLE//8 < clic.y < N*6.5*ECHELLE//8:
                self.menu()
            elif (0.55*(N *ECHELLE) <= clic.x <= 0.69*(N *ECHELLE)
                  and 0.88*(N *ECHELLE) <= clic.y <= 0.91*(N *ECHELLE)):
                self.g.fermerFenetre()
            elif (0.31*(N *ECHELLE) <= clic.x <= 0.5*(N *ECHELLE)
                  and 0.88*(N *ECHELLE) <= clic.y <= 0.91*(N *ECHELLE)):
                self.options()

    # quand on clique sur '2opt' on choisit entre 2-opt simple et Recuit Simule
    def menu_2opt(self):
        self.g.afficherImage(0, 0, "menu_2opt.png", N * ECHELLE, N * ECHELLE)
        clic = self.g.attendreClic()
        # il faut cliquer jusqu'à ce qu'on choisisse qqch
        while not ((N * ECHELLE // 3.5 < clic.x < N * 2 * ECHELLE // 2.8 and
                    N * 2 * ECHELLE // 8 < clic.y < N * 6.5 * ECHELLE // 8) or
                   (0.55 * (N * ECHELLE) <= clic.x <= 0.69 * (N * ECHELLE)
                    and 0.88 * (N * ECHELLE) <= clic.y <= 0.91 * (N * ECHELLE)
                    or (0.31 * (N * ECHELLE) <= clic.x <= 0.5 * (N * ECHELLE)
                        and 0.88 * (N * ECHELLE) <= clic.y <= 0.91 * (N * ECHELLE)))
        ):
            clic = self.g.attendreClic()

        # on verifie les coordonnés cliquées
        if N * ECHELLE // 3.5 < clic.x < N * 2 * ECHELLE // 2.8:
            if N * 2 * ECHELLE // 8 < clic.y < N * 3.5 * ECHELLE // 8:
                self.init_graphique()
                self.opt2()
                self.finish()
            elif N * 3.5 * ECHELLE // 8 < clic.y < N * 5.3 * ECHELLE // 8:
                self.init_graphique()
                self.recuit_simule()
                self.finish()
            elif N * 5.3 * ECHELLE // 8 < clic.y < N * 6.5 * ECHELLE // 8:
                self.menu()
            elif (0.55 * (N * ECHELLE) <= clic.x <= 0.69 * (N * ECHELLE)
                  and 0.88 * (N * ECHELLE) <= clic.y <= 0.91 * (N * ECHELLE)):
                self.g.fermerFenetre()
            elif (0.31 * (N * ECHELLE) <= clic.x <= 0.5 * (N * ECHELLE)
                  and 0.88 * (N * ECHELLE) <= clic.y <= 0.91 * (N * ECHELLE)):
                self.options()


    #on peut choisir le nombre de ville
    def options(self):
        global NBV
        self.g.afficherImage(0, 0, "options.png", N * ECHELLE, N * ECHELLE)
        self.g.afficherTexte(str(NBV),0.495 * (N * ECHELLE),0.495 * (N * ECHELLE),'white',2*ECHELLE)
        clic = self.g.attendreClic()
        # il faut cliquer jusqu'à ce qu'on choisisse qqch
        while not (0.55 * (N * ECHELLE) <= clic.x <= 0.69 * (N * ECHELLE)
                    and 0.88 * (N * ECHELLE) <= clic.y <= 0.91 * (N * ECHELLE)
                        or 0.31 * (N * ECHELLE) <= clic.x <= 0.69 * (N * ECHELLE) and 0.68 * (N * ECHELLE) <= clic.y <= 0.8 * (N * ECHELLE)
            or 0.6 * (N * ECHELLE) <= clic.x <= 0.69 * (N * ECHELLE)
              and 0.44 * (N * ECHELLE) <= clic.y <= 0.55 * (
                    N * ECHELLE)
            or 0.31 * (N * ECHELLE) <= clic.x <= 0.41 * (N * ECHELLE)
              and 0.44 * (N * ECHELLE) <= clic.y <= 0.55 * (
                    N * ECHELLE)
        ):
            clic = self.g.attendreClic()
        #on regarde et on fait ce qu'on a choisi
        if 0.55 * (N * ECHELLE) <= clic.x <= 0.69 * (N * ECHELLE) and 0.88 * (N * ECHELLE) <= clic.y <= 0.91 * (N * ECHELLE):
            self.g.fermerFenetre()
        elif 0.31 * (N * ECHELLE) <= clic.x <= 0.69 * (N * ECHELLE) and 0.68 * (N * ECHELLE) <= clic.y <= 0.8 * (N * ECHELLE):
            self.creer_plateau()
            self.menu()
        elif (0.6 * (N * ECHELLE) <= clic.x <= 0.69 * (N * ECHELLE)
              and 0.44 * (N * ECHELLE) <= clic.y <= 0.55 * (
                    N * ECHELLE)):
            if NBV < 100:
                NBV += 1
            self.options()      #on reinitialise pour rafraîchir l'écran et changer encore le nb de villes
        elif (0.31 * (N * ECHELLE) <= clic.x <= 0.41 * (N * ECHELLE)
              and 0.44 * (N * ECHELLE) <= clic.y <= 0.55 * (
                    N * ECHELLE)):
            if NBV > 5:
                NBV -= 1
            self.options()

    #on fait le mode coop
    def jouer(self, n):
        dists = []
        self.txtscore = []
        for i in range(n):  # on a 'n' joueurs qui jouent
            if i == 0:
                color = "#00FFFF"
            elif i == 1:
                color = "#ADFF2F"
            elif i == 2:
                color = "#54FF9F"
            else:
                color = "#FFFF00"
            distance = 0
            self.curseur = (self.depart[0] * ECHELLE - ECHELLE*2//3, self.depart[1] * ECHELLE - ECHELLE*2//3) #le centre de la ville de depart(pour dessiner les lignes)
            cercle1 = self.g.recupererObjet(self.depart[0] * ECHELLE , self.depart[1] * ECHELLE)  #la ville de depart
            objetpasse = [cercle1, self.bg_jeu] #la liste de villes deja choisies, on mets bg_jeu dedans pour pouvoir appliquer le 'while objet in objetpasse'
            cutligne = []

            for j in range(NBV):
                clic = self.g.attendreClic()
                objet = self.g.recupererObjet(clic.x, clic.y)
                while (objet == None) or (objet in objetpasse) or (objet in self.txtscore): #il faut cliquer jusqu'à ce qu'on choisisse une ville
                    clic = self.g.attendreClic()
                    objet = self.g.recupererObjet(clic.x, clic.y)

                objetpasse.append(objet)
                ligne = self.g.dessinerLigne(self.curseur[0] + ECHELLE*4//5, self.curseur[1] + ECHELLE*4//5,
                                             objet.x + ECHELLE*4//5, objet.y + ECHELLE*4//5, color, 5) #on trace la ligne de la ville precedente(curseur) à la nouvelle
                self.g.actualiser()
                self.anciencurseur = self.curseur #centre de l'anc ville
                self.curseur = (objet.x, objet.y) #centre de la nouv ville
                objetpasse.append(ligne)
                cutligne.append(ligne)

                if j == NBV-2:
                    objetpasse.remove(cercle1) #a la fin on peut(doit) choisir notre ville de depart

                distance += ((self.curseur[0]//ECHELLE - self.anciencurseur[0]//ECHELLE)**2 + (self.curseur[1]//ECHELLE - self.anciencurseur[1]//ECHELLE)**2)**0.5
            for ligne in cutligne:
                self.g.supprimer(ligne)
            txt = self.g.afficherTexte(f"La distance est de {int(distance)} pour le joueur {i  + 1}", (N * ECHELLE) // 2, 20, "white")
            self.g.attendreClic()
            self.g.changerTexte(txt, "")
            dists.append(int(distance))
            self.txtscore.append(self.g.afficherTexte(f"Joueur {i + 1} : {int(distance)}", N * ECHELLE - 100, 30 + (i * 30), color))
            if i == n-1: #qd on fini on compare les distances
                scoremin = min(dists)
                gagnants = []
                txt = ""
                for index, score in enumerate(dists):
                    if score == scoremin:
                        gagnants.append(int(index)+1)
                        txt += f"{int(index)+1}, "
                if len(gagnants) > 1:
                    self.g.afficherTexte(f"Égalité ! Joueurs " + txt + f"gagnent avec {int(scoremin)}"
                                         , (N * ECHELLE) // 2, (N * ECHELLE)//2, "white")
                else:
                    self.g.afficherTexte(f"Le Joueur {gagnants[0]} a gagné avec {int(scoremin)}"
                                         , (N * ECHELLE) // 2, (N * ECHELLE)//2, "white")
                self.g.attendreClic()

    #fonction qui dispose d'un itineraire (une suite de coordonnées de ville) et qui calcule et renvoie la distance parcourue
    def calculdistance(self, l):
        distance = 0
        for i in range(len(l)-1):
            pointA = l[i]
            pointB = l[i+1]
            distance += ((pointA[0] - pointB[0]) ** 2 + (pointA[1] - pointB[1]) ** 2) ** 0.5
        return distance

    #fonction qui obtient un trajet (une suite de coordonnées de villes) et une couleur. Elle dessine le trajet
    def tracertrajet(self, trajet, couleur):
        for i in range(len(trajet) - 1):
            pointA = trajet[i]
            pointB = trajet[i + 1]
            xA,yA = pointA[0] * ECHELLE, pointA[1] * ECHELLE
            xB,yB = pointB[0] * ECHELLE, pointB[1] * ECHELLE
            self.g.dessinerLigne(xA, yA, xB, yB, couleur, 5)
        self.g.attendreClic()

    #Un mode de jeu qui va d'une ville à une autre, celle la plus proche,
    #si draw == True alors on dessine les lignes, le score, etc
    #si draw == False alors on n'affiche rien mais on calcule le trajet pour apres l'utiliser en 2-opt
    def glouton(self,draw = True):
        if draw == True:
            self.g.attendreClic()
        self.suite = self.depart
        self.trajetglouton = [self.suite]

        for a in range(NBV):  #on parcourt chaque ville
            self.dmin = float('inf')  #on initialise le min pour apres pouvoir trouver la distance minimale
            prochain_point = None

            #on compare les distances pour chaque ville pour trouver la minimale
            for (i, j) in self.plateau:
                if (i, j) not in self.trajetglouton:
                    distanceij = ((self.suite[0] - i)**2 + (self.suite[1] - j)**2)**0.5
                    if distanceij < self.dmin:
                        self.dmin = distanceij
                        prochain_point = (i, j)

            if prochain_point:
                self.suite = prochain_point
                self.trajetglouton.append(self.suite)
            else:   #si on n'a trouvé aucune ville on retourne a la ville de départ
                self.suite = self.depart
                self.trajetglouton.append(self.suite)
        if draw == True:
            distancetotale = self.calculdistance(self.trajetglouton)
            self.tracertrajet(self.trajetglouton, "gold")
            self.g.afficherTexte(f"Glouton : {int(distancetotale)}", N * ECHELLE - 100, 30, "white")
            self.g.attendreClic()

    #un mode de jeu ou on compare tous les trajets possibles et on choisit le meilleur (pas efficace au dessus de 10)
    def optimale(self):
        self.g.attendreClic()
        trajetparametre = [self.depart]  #on initialise la liste de notre trajet
        self.distancemin = float('inf')
        self.best_trajet = None

        #fonction qui cherche recursivement le meilleur chemin et le renvoie
        def trajet_optimal(depart, trajet, distance = 0):
            if distance > self.distancemin: #si on voit que notre distance est sup a la meilleure on s'arrete
                return
            if len(trajet) == NBV: #quand on a fait un parcours on compare notre distance avec la distance minimale
                trajet.append(self.depart)
                distance += ((depart[0] - self.depart[0])**2 + (depart[1] - self.depart[1])**2)**0.5  #on ajoute la distance vers la ville de depart
                if distance < self.distancemin:
                    self.distancemin = distance
                    self.best_trajet = list(trajet)
                trajet.pop(-1)
            else:
                #recursivite
                for (i, j) in self.plateau:
                    if (i, j) not in trajet:
                        distance += ((depart[0] - i) ** 2 + (depart[1] - j) ** 2) ** 0.5
                        trajet.append((i, j))
                        new_depart = (i,j)
                        trajet_optimal(new_depart, trajet, distance) #on continue(on prend une ville suivante)
                        trajet.pop(-1) #on teste une autre ville
                        distance -= ((depart[0] - i) ** 2 + (depart[1] - j) ** 2) ** 0.5
            return self.best_trajet

        trajet = trajet_optimal(self.depart, trajetparametre)
        self.tracertrajet(trajet, "green")
        self.g.afficherTexte(f"Optimal : {int(self.distancemin)}", N * ECHELLE - 100, 30, "white")
        self.g.attendreClic()

    #un mode de jeu ou on améliore notre glouton
    def opt2(self):
        self.g.attendreClic()
        self.glouton(False)
        meilleur_trajet = list(self.trajetglouton)
        meilleure_distance = self.calculdistance(self.trajetglouton) #on reprend la distance du glouton
        amelioration = True
        while amelioration:
            amelioration = False # si on n'arrive pas a ameliorer le trajet on s'arrete
            for i in range(1, len(meilleur_trajet) - 2):
                for j in range(i + 1, len(meilleur_trajet) - 1):
                    # on permute notre trajet(on change l'ordre de villes en inversant deux arêtes)
                    nouveau_trajet = meilleur_trajet[:i] + meilleur_trajet[i:j + 1][::-1] + meilleur_trajet[j + 1:]
                    nouvelle_distance = self.calculdistance(nouveau_trajet)
                    #on regarde si on a ameliorer la distance ou pas
                    if nouvelle_distance < meilleure_distance:
                        meilleur_trajet = nouveau_trajet
                        meilleure_distance = nouvelle_distance
                        amelioration = True
                        break #on recommence si on a ameliorer la distance
                if amelioration:
                    break
        self.tracertrajet(meilleur_trajet,"cyan")
        self.g.afficherTexte(f"2-Opt : {int(meilleure_distance)}", N * ECHELLE - 100, 30, "white")
        self.g.attendreClic()

    # mode de jeu Recuit simulé
    def recuit_simule(self):
        self.g.attendreClic()
        self.glouton(False)
        trajet = list(self.trajetglouton)
        distance = self.calculdistance(trajet)
        meilleur_trajet = list(trajet)
        meilleure_distance = distance
        T = 1000.0  #temp initiale
        T_min = 0.01  #temp d'arrêt
        y = 0.99  #coeff de refroidissement
        while T > T_min:
            for _ in range(NBV*2+20):
                # on choisit deux points de coupe au hasard
                i = random.randint(1, len(trajet) - 3)# 1 à 8
                j = random.randint(i + 1, len(trajet) - 2)# 2 à 9
                # on inverse (retourne) le segment entre i et j
                nouv_trajet = trajet[:i] + trajet[i:j + 1][::-1] + trajet[j + 1:]
                nouv_distance = self.calculdistance(nouv_trajet)
                delta = nouv_distance - distance
                # trajet plus court (delta < 0) -> on accepte
                # trajet plus long -> on l'accepte parfois selon la température
                # pour T grand et delta>0 mais petit -> exp proche de 1 (proba++)
                if delta < 0 or random.random() < math.exp(-delta / T): #formule du Recuit-simulé #proba aléatoire de 0 à 1
                    trajet = nouv_trajet
                    distance = nouv_distance
                    # MAJ de la meilleure distance
                    if distance < meilleure_distance:
                        meilleure_distance = distance
                        meilleur_trajet = list(trajet)
            # On diminue le niveau d'acceptation de l'erreur (refroidissement)
            T = T * y
        self.tracertrajet(meilleur_trajet, "orange")
        self.g.afficherTexte(f"Recuit Simulé : {int(meilleure_distance)}", N * ECHELLE - 150, 30, "white")
        self.g.attendreClic()


jeu = PVC()