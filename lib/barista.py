class Barista:
    def __init__(self, name, skill_level):
        self.name = name
        self.skill_level = skill_level
    
    def serve_coffee(self, coffee_type):
        return f"Here-s your amazing {coffee_type}!"