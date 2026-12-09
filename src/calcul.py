"""Module de calcul simple : opérations arithmétiques de base."""


def additionner(a, b):
    """Retourne la somme de a et b."""
    return a + b


def soustraire(a, b):
    """Retourne la différence a - b."""
    return a - b


def multiplier(a, b):
    """Retourne le produit de a et b."""
    return a * b


def diviser(a, b):
    """Retourne le quotient a / b.

    Lève une ValueError si b vaut 0.
    """
    if b == 0:
        raise ValueError("Division par zéro impossible")
    return a / b
