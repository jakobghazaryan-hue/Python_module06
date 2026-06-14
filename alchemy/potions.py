from alchemy.elements import create_air, create_earth
from elements import create_fire, create_water


def strength_potion() -> str:
    stg: str = "Strength potion brewed with "
    return f"{stg}'{create_fire()}' and '{create_water()}'"


def healing_potion() -> str:
    hea: str = "Healing potion brewed with "
    return f"{hea}'{create_earth()}' and '{create_air()}'"
