from alchemy.elements import create_air
from ..potions import strength_potion
from elements import create_fire


def lead_to_gold() -> str:
    res = f"Recipe transmuting Lead to Gold: brew '{create_air()}' "
    res += f"and '{strength_potion()}' mixed with '{create_fire()}'"
    return res
