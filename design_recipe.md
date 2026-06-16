## 1 The problem
```text
As a Business Owner
Owning a Coffee Shop
I want my Barista to serve coffee
```
## 2 Class and function signarutes
```python
class Barista:
    # - name, string
    # - skill_level, int (10-100)

    def __init__(self, name, skill_level):
        pass
    # - Parameters
    #   - name, string
    #   - skill_level, int (10-100)
    # - Returns
    #   - none
    # - Side effects
    #   - sets the name to self.name
    #   - sets the skill_level to self.skill level

    def serve_coffee(self, coffee_type):
        pass
    # Parameters
    #   - coffee_type, string
    # Returns
    #   - "Here-s your {coffee}!"
    # Side effects
    #   - None

class CoffeeShop:
    # - baristas, list[]

    def __init__(self):
        pass
    # Parameters:
    #   - None
    # Returns:
    #   - None
    # Side:
    #   - set self.baristas to list[]

    def add_barista(self, barista):
    # Parameters:
    #   - barista, an instance of Barista
    # Returns:
    #   - None
    # Side effects:
    #   - adds the barista to the self.baristas

    def serve_customer(self, order):
    # Parameters:
    #   - order, string, representing eg. a coffee
    # Returns:
    #   - "Here's your {order}!"
    # Side effects:
    #   - None


people = [Person, Person...]

baristas = []

for person in people:
    if person.coffee_making_skill_level >= 30
    barista = Barista(person.name, person.coffee_making_skill_level)

    baristas.append(barista)

for barista in baristas:
    barista.serve_coffee(coffee)
```
## 3 Examples
```python
# Barista
# 1 
barista = Barista("Marie", 80)

assert barista.name == "Marie"
assert barista.skill_level == 80

# 2
barista = Barista("Marie", 80)

assert barista.serve_coffee("Latte") == "Here-s your Latte!"

# Coffee Shop
# 1
coffee_shop = CoffeeShop()

assert coffee_shop.baristas == []

# 2
barista = Barista("Marie", 80)
coffee_shop = CoffeeShop()

coffee_shop.add_barista(barista)

assert coffee_shop.baristas == [barista]
assert coffee_shop.baristas[0].name == "Marie"
assert coffee_shop.baristas[0].skill_level == 80

# 3
barista = Barista("Marie", 80)
coffee_shop = CoffeeShop()
coffee_shop.add_barista(barista)

assert coffee_shop.serve_customer("Americano") == "Here-s your Americano!"

```