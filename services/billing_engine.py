FREE_LIMIT_MB = 100
RATE_PER_MB = 0.10


def generate_bill(total_storage):
    chargeable_storage = max(
        0,
        total_storage - FREE_LIMIT_MB
    )

    amount = chargeable_storage * RATE_PER_MB

    return {
        "total_storage": total_storage,
        "chargeable_storage": chargeable_storage,
        "amount": amount
    }