class Invoice:
    def __init__(self, amount):
        self.amount = amount
class InvoicePrinter:
    def print_invoice(self, inv):
        return f"Hisob: {inv.amount}"
print(InvoicePrinter().print_invoice(Invoice(int(input()))))    
        