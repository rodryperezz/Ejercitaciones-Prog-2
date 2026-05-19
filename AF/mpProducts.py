from products import FraudValidator, PaymentProcessor, ReceipGenerator

class MpCardPaymentProcessor(PaymentProcessor):

    def pay(self, amount):
        print("Procesando el pago con MarcadoPago:${}".format(amount))

class MpCardFraudValidator(FraudValidator):

    def validate(self, amount):
        print("Validando el pago con MarcadoPago")
        return True
    
class MpCardReceipGenerator(ReceipGenerator):

    def generate(self, amount):
        print("Recibo de MarcadoPago Generador por${}".format(amount))