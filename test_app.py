from app import suma, resta

def test_suma():
    """Test para la función suma"""
    assert suma(2, 3) == 5
    assert suma(0, 0) == 0
    assert suma(-1, 1) == 0
    assert suma(10, 5) == 15

def test_resta():
    """Test para la función resta"""
    assert resta(5, 3) == 2
    assert resta(0, 0) == 0
    assert resta(10, 5) == 5
    assert resta(-1, -1) == 0
