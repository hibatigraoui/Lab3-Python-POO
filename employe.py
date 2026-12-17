# Classe principale : Employe
class Employe:
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    # Calcul du salaire total
    def salaire_total(self):
        return self.salaire_base

    # Affichage des informations
    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} €"


# Classe Manager qui hérite de Employe
class Manager(Employe):
    def __init__(self, nom, salaire_base, prime):
        super().__init__(nom, salaire_base)
        self.prime = prime

    # Redéfinition de la méthode
    def salaire_total(self):
        return self.salaire_base + self.prime


# Classe Developpeur qui hérite de Employe
class Developpeur(Employe):
    def __init__(self, nom, salaire_base, technologie):
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    # Redéfinition de la méthode
    def salaire_total(self):
        if self.technologie == "Python":
            bonus = 500
        else:
            bonus = 300

        return self.salaire_base + bonus
