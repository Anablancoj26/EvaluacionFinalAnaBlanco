class GestionClientes:
    """Clase pública para almacenar y procesar los datos de los clientes."""

    PRECIOS = {
        "Menú ejecutivo": 35000,
        "Menú vegetariano": 28000,
        "Menú degustación": 75000,
        "Menú infantil": 20000,
        "Menú gourmet": 95000,
    }

    def __init__(
        self,
        identificacion,
        nombre,
        genero,
        tipo_menu,
        numero_sesiones,
        fecha_registro,
    ):
        self.identificacion = identificacion
        self.nombre = nombre
        self.genero = genero
        self.tipo_menu = tipo_menu
        self.numero_sesiones = numero_sesiones
        self.fecha_registro = fecha_registro

    @property
    def costo_por_sesion(self):
        return self.PRECIOS.get(self.tipo_menu, 0)

    def calcular_costo_total(self):
        """Retorna el costo total del servicio."""
        return self.numero_sesiones * self.costo_por_sesion
    