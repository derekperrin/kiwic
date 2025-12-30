from kiwic.expr import Number, Var, Add, Sub, Mul, Div, Pow, Neg
import pytest

def test_create_number():
    n = Number(7)
    assert n.value == 7

def test_create_var():
    x = Var("x")
    assert x.name == "x"

def test_add():
    expr = Add(Number(3), Number(8))
    assert str(expr) == "(3) + (8)"

def test_sub():
    expr = Sub(Number(3), Number(8))
    assert str(expr) == "(3) - (8)"

def test_mul():
    expr = Mul(Number(3), Number(8))
    assert str(expr) == "(3) * (8)"

def test_div():
    expr = Div(Number(3), Number(8))
    assert str(expr) == "(3) / (8)"

def test_pow():
    expr = Pow(Number(3), Number(8))
    assert str(expr) == "(3)^(8)"

# Test equality of expressions. Equality should hold because of the frozen trait.
def test_equal_num():
    assert Number(7) == Number(7)

def test_equal_var():
    assert Var("x") == Var("x")

def test_equal_add():
    e1 = Add(Number(3), Number(8))
    e2 = Add(Number(3), Number(8))
    assert e1 == e2

def test_inequality_num():
    assert Number(3) != Number(4)

def test_inequality_var():
    assert Var("x") != Var("y")

def test_immutability():
    n = Number(3)
    with pytest.raises(AttributeError):
        n.value = 7

def test_hashing_num():
    n = Number(3)
    m = Number(3)
    s = {n, m}
    assert len(s) == 1

def test_hashing_expr():
    e1 = Add(Number(3), Number(8))
    e2 = Add(Number(3), Number(8))
    s = {e1, e2}
    assert len(s) == 1

def test_complex_expr_equality():
    e = Add(Mul(Number(3), Number(2)), Number(7))
    assert str(e) == "((3) * (2)) + (7)"

def test_neg():
    n = Neg(Number(3))
    assert str(n) == "-(3)"