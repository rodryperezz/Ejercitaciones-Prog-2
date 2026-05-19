from products import FraudValidator, PaymentProcessor, ReceipGenerator

class CardPaymentProcssor(PaymentProcessor):

    def pay(self, amount):
        print("Procesando el pago con tarjeta:${}".format(amount))

class CardFraudValidator(FraudValidator):

    def validate(self, amount):
        print("Validando el pago con tarjeta")
        return True
    
class CardReceipGenerator(ReceipGenerator):

    def generate(self, amount):
        print("Recibo de Tarjeta Generador por${}".format(amount))