def validate(term, definition):
    errors = []
    if not 1 <= len(term.strip()) <= 100:
        errors.append('Термин должен содержать от 1 до 100 символов.')
    if not 1 <= len(definition.strip()) <= 1000:
        errors.append('Определение должно содержать от 1 до 1000 символов.')
    return errors
