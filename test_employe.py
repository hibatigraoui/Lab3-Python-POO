from employe import Employe, Manager, Developpeur

# Création des employés
e = Employe("Alice", 2000)

m = Manager("Bob", 2500, 800)

d = Developpeur("Charlie", 2200, "Python")

# Affichage des résultats
for personne in [e, m, d]:
    print(personne)
