import utils 
import math

def test_fact():
    assert utils.fact(-8) == None
    assert utils.fact(0) == 1
    assert utils.fact(3) == 6

def test_roots():
    assert utils.roots(1, 2, 1) == (-1,)
    assert utils.roots(2, 1, 1) == ()
    assert utils.roots(1, 4, 3) == (-3, -1)

def test_integrate():
    assert math.isclose(utils.integrate("x**2", 0, 3), 9.0)