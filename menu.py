class Menu:
    def __init__(self):
        self.plats = {}

    def ajouter_plat(self, plat, price):
        if plat in self.plats:
            print(f"⚠️ Le plat ({plat}) existe déjà.")
        else:
            self.plats[plat] = price
            print(f"✅ ({plat}) ajouté au menu pour {price} EUR.")

    def get_price(self, plat):
        return self.plats.get(plat, 0)

    def afficher_menu(self):
        print("📋 Menu :")
        for plat, prix in self.plats.items():
            print(f"- {plat} : {prix}€")