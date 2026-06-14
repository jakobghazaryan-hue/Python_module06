from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    lst: list[str] = ingredients.split(",")
    allowed = light_spell_allowed_ingredients()
    for i in lst:
        if i.strip().lower() in allowed:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
