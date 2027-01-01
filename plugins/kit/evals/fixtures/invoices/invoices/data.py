USERS = {
    "ana": {"role": "customer"},
    "ben": {"role": "customer"},
    "eva": {"role": "staff"},
}


def sample_invoices():
    return {
        1: {"id": 1, "customer": "ana", "total_cents": 12000, "note": ""},
        2: {"id": 2, "customer": "ben", "total_cents": 4500, "note": ""},
    }
