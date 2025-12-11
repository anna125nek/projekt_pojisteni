def sklonuj_osloveni(jmeno: str) -> str:
    """
    Vrací jméno ve správném oslovení (5. pád / vokativ).
    Podporuje nejčastější česká ženská jména.
    """

    if not jmeno:
        return ""

    j = jmeno.strip()

    
    if j.endswith("a"):
        return j[:-1] + "o"

    
    if j.endswith("ie"):
        return j

    
    if j.endswith("ia"):
        return j[:-2] + "ie"

    
    return j
