import random
import math
import matplotlib.pyplot as plt

# Parametres
NB_DATA = 20         
NB_NEURONE = 20    
EPSILON = 0.8        
LAMBDA = 0.8         
BETA = 0.1         
NB_ITERATIONS = 6000

class Data:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y



class Neurone:
    def __init__(self, wx=0, wy=0):
        self.wx = wx
        self.wy = wy
        self.pot = 0
        self.act = 0


DataSet = []
NeuronSet = []
#deja_tire[i] = True si la donnee i a deja ete tiree
deja_tire = []  


def InitialiseSet():
    for i in range(NB_DATA):
        x = random.randint(0, 200)
        y = random.randint(0, 200)
        DataSet.append(Data(x, y))
        deja_tire.append(False)


def SortData():
# si toutes les donnees ont ete tirees, on remet tout a False
    if False not in deja_tire:
        for i in range(NB_DATA):
            deja_tire[i] = False

# on tire un indice au hasard jusqu'a tomber sur une donnee pas encore tiree
    i = random.randint(0, NB_DATA - 1)
    while deja_tire[i] == True:
        i = random.randint(0, NB_DATA - 1)

    deja_tire[i] = True
    return DataSet[i]


def InitialiseNeurones():
    for i in range(NB_NEURONE):
        wx = random.randint(0, 200)
        wy = random.randint(0, 200)
        NeuronSet.append(Neurone(wx, wy))


#potentiel=distance entre l'entree et le neurone
def calcul_potentiel(e):
    for i in range(NB_NEURONE):
        dx = e.x - NeuronSet[i].wx
        dy = e.y - NeuronSet[i].wy
        NeuronSet[i].pot = math.sqrt(dx * dx + dy * dy)


# activite = 1 / (1 + potentiel)
def calcul_activite():
    for i in range(NB_NEURONE):
        NeuronSet[i].act = 1 / (1 + NeuronSet[i].pot)


#le gagnant est le neurone avec la plus grande activite
def gagnant():
    return max(range(NB_NEURONE), key=lambda i: NeuronSet[i].act)


#d = distance entre 2 neurones dans la chaine
def phi(d):
    if d == 0:
        return 1
    elif d == 1:
        return LAMBDA
    elif d == 2:
        return -BETA
    else:
        return 0


#W = W + epsilon * (e - W) * phi
def mise_a_jour(e, g, epsilon):
    for i in range(NB_NEURONE):
        d = abs(i - g)
        NeuronSet[i].wx = NeuronSet[i].wx + epsilon * (e.x - NeuronSet[i].wx) * phi(d)
        NeuronSet[i].wy = NeuronSet[i].wy + epsilon * (e.y - NeuronSet[i].wy) * phi(d)


def affichage(iteration):
    plt.clf()

    # les donnees en vert
    x_data = []
    y_data = []
    for i in range(NB_DATA):
        x_data.append(DataSet[i].x)
        y_data.append(DataSet[i].y)
    plt.scatter(x_data, y_data, color="green", label="Donnees")

    # les neurones en violet
    x_neur = []
    y_neur = []
    for i in range(NB_NEURONE):
        x_neur.append(NeuronSet[i].wx)
        y_neur.append(NeuronSet[i].wy)
    plt.plot(x_neur, y_neur, "o-", color="purple", label="Neurones")

    plt.xlim(-50, 260)
    plt.ylim(-50, 260)
    plt.title("Iteration " + str(iteration))
    plt.legend()


def main():
    InitialiseSet()
    InitialiseNeurones()

    affichage(0)
    plt.savefig("exo1_debut.png")

    epsilon = EPSILON
    iteration = 0

    while iteration < NB_ITERATIONS:
        e = SortData()
        calcul_potentiel(e)
        calcul_activite()
        g = gagnant()
        mise_a_jour(e, g, epsilon)
        iteration = iteration + 1
        epsilon = EPSILON * (1 - iteration / NB_ITERATIONS)
        if iteration % 100 == 0:
            affichage(iteration)
            plt.pause(0.01)

    affichage(iteration)
    plt.savefig("exo1_final.png")
    plt.show()


main()
