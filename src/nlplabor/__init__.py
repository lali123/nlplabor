# Az operations modulból importáljuk a függvényeket
from .operation import add, multiply

# Opcionális: Meghatározzuk, mi legyen elérhető 'from calculator import *' esetén
__all__ = ['add', 'multiply']