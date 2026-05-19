from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
        
    @abstractmethod
    def pay(self, amount):
        pass

class FraudValidator(ABC):

    @abstractmethod
    def validate(self, amount):
        pass
    
class ReceipGenerator(ABC):
    
    @abstractmethod
    def generate(self, amount):
        pass