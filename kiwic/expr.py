from dataclasses import dataclass
from abc import ABC, abstractmethod

@dataclass(frozen=True)
class Expr(ABC):
    @abstractmethod
    def __str__(self) -> str:
        pass

@dataclass(frozen=True)
class Var(Expr):
    name: str

    def __str__(self) -> str:
        return self.name


@dataclass(frozen=True)
class Number(Expr):
    value: float

    def __str__(self) -> str:
        return str(self.value)

@dataclass(frozen=True)
class Add(Expr):
    left: Expr
    right: Expr

    def __str__(self) -> str:
        return f'({self.left}) + ({self.right})'

@dataclass(frozen=True)
class Sub(Expr):
    left: Expr
    right: Expr

    def __str__(self) -> str:
        return f'({self.left}) - ({self.right})'

@dataclass(frozen=True)
class Mul(Expr):
    left: Expr
    right: Expr

    def __str__(self) -> str:
        return f'({self.left}) * ({self.right})'

@dataclass(frozen=True)
class Div(Expr):
    left: Expr
    right: Expr

    def __str__(self) -> str:
        return f'({self.left}) / ({self.right})'

@dataclass(frozen=True)
class Pow(Expr):
    base: Expr
    exponent: Expr

    def __str__(self) -> str:
        return f'({self.base})^({self.exponent})'

@dataclass(frozen=True)
class Neg(Expr):
    value: Expr

    def __str__(self) -> str:
        return f'-({self.value})'





