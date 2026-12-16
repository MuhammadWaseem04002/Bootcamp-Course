def add_tax(amount,rate=0.18):
    return amount*(1+rate)


def format_pkr(amount):
    return f"Rs {amount:,.0f}"