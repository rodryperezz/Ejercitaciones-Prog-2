from AbstractFactory import PaymentFactory

from cardsProducts import (
    CardFraudValidator,
    CardPaymentProcssor,
    CardReceipGenerator
)

from mpProducts import MpCardFraudValidator, MpCardPaymentProcessor, MpCardReceipGenerator


class Cardfactory (PaymentFactory):

    def create_payment_processor(self):
        return CardPaymentProcssor()

    def create_payment_validator(self):
        return CardFraudValidator()

    def create_receipt_generator(self):
        return CardReceipGenerator()


class MPFactory(PaymentFactory):

    def create_payment_processor(self):
        return MpCardPaymentProcessor()

    def create_payment_validator(self):
        return MpCardFraudValidator()

    def create_receipt_generator(self):
        return MpCardReceipGenerator()