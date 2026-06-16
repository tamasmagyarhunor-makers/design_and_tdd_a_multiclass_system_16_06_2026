from lib.barista import Barista

def test_barista_instantiates():
    # 1 
    barista = Barista("Marie", 80)

    assert barista.name == "Marie"
    assert barista.skill_level == 80

def test_barista_serves_coffee():
    # 2
    barista = Barista("Marie", 80)

    assert barista.serve_coffee("Latte") == "Here-s your amazing Latte!"