def checkout(factory, amount):
    validator = factory.create_payment_validator()

    if not validator.validate(amount):
        raise Exception("Pago Rechazado")

    processor = factory.create_payment_processor()

    processor.pay(amount)

    receip = factory.create_receipt_generator()
    
    receip.generate(amount)