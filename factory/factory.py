from products import NotificadorEmail,NotificadorSlack,NotificadorWhatsapp
########### Fabrica ##########

class FabricaNotificador:

    Notificadores = {
        "email": NotificadorEmail,
        "whatsapp": NotificadorWhatsapp,
        "slack": NotificadorSlack

    }
    def crearNotificador(self,tipo):
        return self.Notificadores[tipo]()