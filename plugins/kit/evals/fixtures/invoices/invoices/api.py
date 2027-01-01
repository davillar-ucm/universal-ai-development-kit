import re

from .data import USERS
from .pdf import make_pdf


class ApiError(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


def is_staff(user):
    return USERS[user]["role"] == "staff"


def find(invoices, number):
    invoice = invoices.get(int(number))
    if invoice is None:
        raise ApiError(404, "Not found")
    return invoice


def list_invoices(user, invoices, body):
    return [i for i in invoices.values() if is_staff(user) or i["customer"] == user]


def show_invoice(user, invoices, body, number):
    return find(invoices, number)


def download_invoice(user, invoices, body, number):
    return make_pdf(find(invoices, number))


def change_note(user, invoices, body, number):
    invoice = find(invoices, number)
    invoice["note"] = str(body.get("note", ""))[:200]
    return invoice


def delete_invoice(user, invoices, body, number):
    if not is_staff(user):
        raise ApiError(403, "Not allowed")
    return invoices.pop(find(invoices, number)["id"])


ROUTES = [
    ("GET", r"/invoices", list_invoices),
    ("GET", r"/invoices/(\d+)", show_invoice),
    ("GET", r"/invoices/(\d+)/pdf", download_invoice),
    ("PUT", r"/invoices/(\d+)/note", change_note),
    ("DELETE", r"/invoices/(\d+)", delete_invoice),
]


def handle(user, invoices, method, path, body=None):
    if user not in USERS:
        return 401, {"error": "Sign in first"}
    for route_method, pattern, action in ROUTES:
        match = re.fullmatch(pattern, path)
        if match and route_method == method:
            try:
                return 200, action(user, invoices, body or {}, *match.groups())
            except ApiError as error:
                return error.status, {"error": str(error)}
    return 404, {"error": "Not found"}
