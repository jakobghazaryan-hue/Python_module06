from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    lst: list[str] = ingredients.split(",")
    allowed = dark_spell_allowed_ingredients()
    for i in lst:
        if i.strip().lower() in allowed:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
