class Facture:
    def __init__(self, menu, commande):
        self.menu = menu
        self.commande = commande

    def generer_facture(self, table):
        """Génère la facture totale de la table"""
        commande = self.commande.get_commande(table)
        total = sum(self.menu.get_price(plat) * price for plat, price in commande)
        print(f"Facture totale table {table} → {commande} = {total}€")
        return total