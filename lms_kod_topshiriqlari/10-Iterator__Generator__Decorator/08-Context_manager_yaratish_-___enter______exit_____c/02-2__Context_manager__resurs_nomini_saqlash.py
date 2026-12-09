class Resurs:
    def __init__(self, nom):
        self.nom = nom
    def __enter__(self):
        print("ochildi:", self.nom)
        return self
    def __exit__(self, *args):
        print("yopildi:", self.nom)
with Resurs(input()):
    pass
