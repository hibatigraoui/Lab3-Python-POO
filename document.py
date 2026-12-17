# Classe principale Document
class Document:
    def __init__(self, titre, annee):
        self.titre = titre
        self.annee = annee

    # Afficher les informations du document
    def afficher(self):
        print(f"{self.titre} ({self.annee})")


# Classe Livre qui hérite de Document
class Livre(Document):
    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    # Affichage personnalisé du livre
    def afficher(self):
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")


# Classe Magazine qui hérite de Document
class Magazine(Document):
    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    # Affichage personnalisé du magazine
    def afficher(self):
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")
