def make_pdf(invoice):
    text = f"Invoice {invoice['id']} for {invoice['customer']}: {invoice['total_cents']} cents"
    return b"%PDF-1.4\n" + text.encode()
