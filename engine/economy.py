"""Calculs monetaires purs, Geek-It v1.12 p.217-220.
Aucune mutation de campagne; disponibilite et prix final valides par le MJ.
"""
RATES = {"gallion": 493, "mornille": 29, "noise": 1}


def _nonnegative(value):
    if type(value) is not int or value < 0:
        raise ValueError("Montant entier positif ou nul requis")
    return value


def to_noises(*, gallion=0, mornille=0, noise=0):
    return sum(_nonnegative(v) * RATES[k] for k, v in
               dict(gallion=gallion, mornille=mornille, noise=noise).items())


def from_noises(amount):
    gallion, rest = divmod(_nonnegative(amount), 493)
    mornille, noise = divmod(rest, 29)
    return dict(gallion=gallion, mornille=mornille, noise=noise)


def catalogue_price(entry, *, quantity=1, selected_amount=None):
    """Prix indicatif en noises; les fourchettes exigent un choix explicite."""
    if _nonnegative(quantity) == 0:
        raise ValueError("Quantite nulle")
    if "printed_amount_range" in entry:
        lo, hi = entry["printed_amount_range"]
        if selected_amount is None or not lo <= _nonnegative(selected_amount) <= hi:
            raise ValueError("Prix de la fourchette a confirmer")
        amount = selected_amount * RATES[entry["currency"]]
    else:
        if selected_amount is not None:
            raise ValueError("Prix fixe: utiliser un devis distinct pour une negociation")
        if "price_components" in entry:
            amount = to_noises(**entry["price_components"])
        else:
            amount = _nonnegative(entry["printed_amount"]) * RATES[entry["currency"]]
    return amount * quantity


def purchase_balance(balance, confirmed_price):
    """Retourne le solde propose; aucune ecriture ni autorisation implicite."""
    balance = _nonnegative(balance)
    confirmed_price = _nonnegative(confirmed_price)
    if confirmed_price > balance:
        raise ValueError("Fonds insuffisants")
    return balance - confirmed_price
