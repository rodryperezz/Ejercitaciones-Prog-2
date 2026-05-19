from abc import ABC,abstractmethod

###########PRODUCTO ABSTRACTO##########
class Notificador(ABC):
    @abstractmethod
    def Notificador(self,msg):
        pass

###########PRODUCTO CONCRETO##########
class NotificadorWhatsapp(Notificador):
    def __init__(self):
        print("Se ejecutan los mecanismos de ejecucion para whatsapp")
    
    def Notificador(self,msg):
        print("Whatsapp -->{}".format(msg))

class NotificadorEmail(Notificador):
    def __init__(self):
        print("Se ejecutan los mecanismos de ejecucion para email")
    
    def Notificador(self,msg):
        print("Email -->{}".format(msg))

class NotificadorSlack(Notificador):
    def __init__(self):
        print("Se ejecutan los mecanismos de ejecucion para slack")
    
    def Notificador(self,msg):
        print("Slack -->{}".format(msg))