class CoffeeShop:
    def __init__(self):
        self.baristas = []

    def add_barista(self, barista):
        self.baristas.append(barista)
    
    def serve_customer(self, order):
        # coffee shop: DONE
        # barista: DONE
        # barista added: DONE
        # can coffee shop make coffee?: NO
        # does the coffee shop have ANYTHING that can make coffee?: YES
        # can the coffee shop ask that thing to make a coffee?: YES
        return self.baristas[0].serve_coffee(order)