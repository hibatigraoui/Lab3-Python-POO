from document import Document, Livre, Magazine

# Création d'une collection de documents
docs = [
    Livre("1984", 1949, "George Orwell"),
    Magazine("Science & Vie", 2023, 456),
    Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry")
]

# Afficher tous les documents
for d in docs:
    d.afficher()
