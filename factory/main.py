from factory import FabricaNotificador

mi_notificador = FabricaNotificador().crearNotificador("email")

mi_notificador.Notificar("Esta es una notificacion")