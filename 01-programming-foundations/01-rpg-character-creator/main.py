def create_character(name, strength, intelligence, charisma):
    full_dot = "●"
    empty_dot = "○"

    # Validate character name
    if not isinstance(name, str):
        return "The character name should be a string"

    if name == "":
        return "The character should have a name"

    if len(name) > 10:
        return "The character name is too long"

    if " " in name:
        return "The character name should not contain spaces"

    # Validate that stats are integers (excluding booleans)
    if (
        not isinstance(strength, int)
        or isinstance(strength, bool)
        or not isinstance(intelligence, int)
        or isinstance(intelligence, bool)
        or not isinstance(charisma, int)
        or isinstance(charisma, bool)
    ):
        return "All stats should be integers"

    # Validate that stats are not less than 1
    if strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"

    # Validate that stats are not greater than 4
    if strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"

    # Validate that stats sum to 7
    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"

    # Build character stat bars
    strength_bar = full_dot * strength + empty_dot * (10 - strength)
    intelligence_bar = full_dot * intelligence + empty_dot * (10 - intelligence)
    charisma_bar = full_dot * charisma + empty_dot * (10 - charisma)

    # Return formatted character sheet
    return (
        name
        + "\n"
        + "STR "
        + strength_bar
        + "\n"
        + "INT "
        + intelligence_bar
        + "\n"
        + "CHA "
        + charisma_bar
    )


if __name__ == "__main__":
    print(create_character("ren", 4, 2, 1))
