# Az operations modulból importáljuk a függvényeket
from .operation import add, multiply, get_user_data

# Opcionális: Meghatározzuk, mi legyen elérhető 'from calculator import *' esetén
__all__ = ['add', 'multiply']