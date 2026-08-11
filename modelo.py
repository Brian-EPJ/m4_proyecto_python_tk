import re
from excepciones import EmailInvalidoError, TelefonoInvalidoError, DireccionInvalidaError, RutInvalidoError

class Cliente:
    """
    Clase base que representa a un cliente genérico en el sistema.
    Aplica encapsulación en atributos sensibles para garantizar la integridad de los datos.
    """
    
    def __init__(self, identificador, nombre, email, telefono, direccion):
        """Inicializa los atributos del cliente pasando por las validaciones de los setters."""
        self.identificador = identificador
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self.direccion = direccion

    # --- Encapsulación: Propiedades (Getters y Setters) ---

    @property
    def email(self):
        """Obtiene el email del cliente."""
        return self._email

    @email.setter
    def email(self, valor):
        """Valida que el email tenga un formato correcto usando expresiones regulares."""
        patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(patron, valor):
            raise EmailInvalidoError(f"El email '{valor}' no es válido.")
        self._email = valor

    @property
    def telefono(self):
        """Obtiene el teléfono del cliente."""
        return self._telefono

    @telefono.setter
    def telefono(self, valor):
        """Valida que el teléfono contenga solo números y longitud mínima."""
        if not valor.isdigit() or len(valor) < 8:
            raise TelefonoInvalidoError("El teléfono debe contener solo números y tener al menos 8 dígitos.")
        self._telefono = valor

    @property
    def direccion(self):
        """Obtiene la dirección del cliente."""
        return self._direccion

    @direccion.setter
    def direccion(self, valor):
        """Valida que la dirección no esté en blanco o sea demasiado corta."""
        if len(valor.strip()) < 5:
            raise DireccionInvalidaError("La dirección es demasiado corta.")
        self._direccion = valor

    # --- Métodos Especiales (Magic Methods) ---

    def __str__(self):
        """Representación en cadena de texto del objeto Cliente."""
        return f"[{self.identificador}] {self.nombre} - {self.email}"

    def __eq__(self, otro):
        """Define la lógica de igualdad: dos clientes son iguales si tienen el mismo ID."""
        if isinstance(otro, Cliente):
            return self.identificador == otro.identificador
        return False

    # --- Métodos de Instancia (Polimorfismo) ---

    def obtener_beneficios(self):
        """
        Método base para obtener beneficios. 
        Diseñado para ser sobrescrito (Override) por las subclases.
        """
        return "Sin beneficios especiales."

    def a_texto(self):
        """
        Convierte los atributos del objeto a una cadena separada por comas 
        para facilitar su persistencia en el archivo de texto.
        """
        tipo = self.__class__.__name__
        return f"{self.identificador},{tipo},{self.nombre},{self.email},{self.telefono},{self.direccion}"


# --- Herencia ---

class ClienteRegular(Cliente):
    """Subclase para clientes estándar sin requisitos adicionales."""
    
    def __init__(self, identificador, nombre, email, telefono, direccion):
        super().__init__(identificador, nombre, email, telefono, direccion)

    def obtener_beneficios(self):
        # Polimorfismo: Sobrescritura de método
        return "Acumula 1 punto por cada $1000 de compra."
        
    def a_texto(self):
        # Se agrega 'Ninguno' para mantener la estructura de 7 columnas en el txt
        return f"{super().a_texto()},Ninguno"


class ClientePremium(Cliente):
    """Subclase para clientes con membresía, incluye un atributo extra: nivel_vip."""
    
    def __init__(self, identificador, nombre, email, telefono, direccion, nivel_vip="Oro"):
        super().__init__(identificador, nombre, email, telefono, direccion)
        self.nivel_vip = nivel_vip

    def obtener_beneficios(self):
        # Polimorfismo: Sobrescritura de método
        return f"Descuento del 20% en todas las compras (Nivel {self.nivel_vip})."
        
    def a_texto(self):
        # Se adjunta el nivel VIP al final de la cadena de persistencia
        return f"{super().a_texto()},{self.nivel_vip}"


class ClienteCorporativo(Cliente):
    """Subclase para clientes de tipo empresa, incluye validación estricta de RUT."""
    
    def __init__(self, identificador, nombre, email, telefono, direccion, rut_empresa=""):
        super().__init__(identificador, nombre, email, telefono, direccion)
        self.rut_empresa = rut_empresa 

    @property
    def rut_empresa(self):
        return self._rut_empresa

    @rut_empresa.setter
    def rut_empresa(self, valor):
        """Implementa el algoritmo matemático Módulo 11 para validar el RUT chileno."""
        rut = valor.replace(".", "").replace("-", "").upper()
        if not rut or len(rut) < 2:
            raise RutInvalidoError("El RUT ingresado está vacío o es muy corto.")
        
        cuerpo = rut[:-1]
        dv_ingresado = rut[-1]
        
        try:
            # Lógica matemática 
            suma = 0
            multiplo = 2
            for c in reversed(cuerpo):
                suma += int(c) * multiplo
                multiplo += 1
                if multiplo == 8:
                    multiplo = 2
            
            resto = suma % 11
            dv_calculado = 11 - resto
            
            # Ajuste de casos especiales 
            if dv_calculado == 11:
                dv_calculado = "0"
            elif dv_calculado == 10:
                dv_calculado = "K"
            else:
                dv_calculado = str(dv_calculado)
                
            if dv_ingresado != dv_calculado:
                raise RutInvalidoError("RUT inválido. El dígito verificador no coincide matemáticamente.")
        except ValueError:
            raise RutInvalidoError("Formato de RUT incorrecto.")
            
        self._rut_empresa = valor

    def obtener_beneficios(self):
        # Polimorfismo: Sobrescritura de método
        return "Facturación a 30 días y atención ejecutiva personalizada."

    def a_texto(self):
        # Se adjunta el RUT al final de la cadena de persistencia
        return f"{super().a_texto()},{self.rut_empresa}"