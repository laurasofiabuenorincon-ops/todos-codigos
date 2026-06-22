from Cliente import Cliente
from Cuenta import Cuenta
from Usuario import Usuario
from Transaccion import Transaccion
from Reporte import Reporte
from Deposito import Deposito
from Retiro import Retiro
from Analizador import Analizador
from SerializadorCliente import SerializadorCliente
from SerializadorCuenta import SerializadorCuenta
from SerializadorTransaccion import SerializadorTransaccion


class Corresponsal(Usuario):

  def __init__(self, nombre, apellido, cedula, telefono, correo,
               nombre_corresponsal, direccion):
    super().__init__(nombre, apellido, cedula, telefono, correo)
    self.nombre_corresponsal = nombre_corresponsal
    self.nombre_corresponsal = Corresponsal
    self.serializadorCliente = SerializadorCliente()
    self.serializadorCuenta = SerializadorCuenta()
    self.serializadorTransaccion = SerializadorTransaccion()
    self.direccion = direccion
    self.listaClientes = []
    self.listaCuentas = []
    self.listaTransaccion = []

  def getnombre_corresponsal(self):
    return self.nombre_corresponsal

  def getDireccion(self):
    return self.Direccion

  def setnombre_corresponsal(self, nombre_corresponsal):
    self.nombre_corresponsal = nombre_corresponsal

  def setDireccion(self, Direccion):
    self.Direccion = Direccion

  def crear_cliente(self):
    nombre = input("Ingrese el nombre del cliente: ")
    apellido = input("Ingrese el apellido del cliente: ")
    cedula = input("Ingrese la cedula del cliente: ")
    telefono = input("Ingrese el telefono del cliente: ")
    correo = input("Ingrese el correo del cliente: ")
    cliente = Cliente(nombre, apellido, cedula, telefono, correo)
    self.listaClientes.append(cliente)

    self.serializadorCliente.escribirArchivo(nombre + "\n")
    self.serializadorCliente.escribirArchivo(apellido + "\n")
    self.serializadorCliente.escribirArchivo(cedula + "\n")
    self.serializadorCliente.escribirArchivo(telefono + "\n")
    self.serializadorCliente.escribirArchivo(correo + "\n")
    print("Cliente agregado con Éxito!")  # str(nota)+"\n"

  def eliminar_cliente(self):
    cedula_cliente = input("Ingrese la cedula del cliente: ")
    encontrado = False
    for cliente in self.listaClientes:
      if (cliente.getCedula() == cedula_cliente):
        encontrado = True
        self.listaClientes.remove(cliente)
        print("Cliente eliminado con exito")
    if (encontrado == False):
      print("Cliente no encontrado")

    else:
      texto = ""
      for cliente in self.listaClientes:
        texto = texto + cliente.getNombre() + "\n"
        texto = texto + cliente.getApellido() + "\n"
        texto = texto + cliente.getCedula() + "\n"
        texto = texto + cliente.getTelefono() + "\n"
        texto = texto + cliente.getCorreo() + "\n"
      self.serializadorCliente.sobreEscribirArchivo(texto)

  def crear_cuenta(self):
    numero_cuenta = input("Ingrese el numero que quiere para su cuenta: ")
    cedula_cliente = input("Ingresa la cedula del cliente: ")
    saldo = 0
    encontrado = False
    for i in self.listaClientes:
      if (i.getCedula() == cedula_cliente):
        encontrado = True
        cuenta = Cuenta(numero_cuenta, cedula_cliente, saldo)
        self.listaCuentas.append(cuenta)
        print("Cuenta creada con exito")

    self.serializadorCuenta.escribirArchivo(numero_cuenta + "\n")
    self.serializadorCuenta.escribirArchivo(cedula_cliente + "\n")
    self.serializadorCuenta.escribirArchivo(str(saldo) + "\n")
    print("Cuenta agregada con Éxito!")

  def eliminar_cuenta(self):
    numero_cuenta = input("Ingrese el numero de la cuenta: ")
    encontrado = False
    for cuenta in self.listaCuentas:
      if (cuenta.getNumero_cuenta() == numero_cuenta):
        encontrado = True
        self.listaCuentas.remove(cuenta)
        print("Cuenta eliminada con exito")
    if (encontrado == False):
      print("Cuenta no encontrada, intente de nuevo...")

    else:
      texto = ""
      for cuenta in self.listaCuentas:
        texto = texto + cuenta.getNumero_cuenta() + "\n"
        texto = texto + cuenta.getReferencia_usuario() + "\n"
        texto = texto + str(cuenta.getSaldo()) + "\n"
      self.serializadorCuenta.sobreEscribirArchivo(texto)

  def realizarDeposito(self):
    numero_cuenta = input("Ingrese el numero de la cuenta: ")
    monto = float(input("Ingrese el monto a depositar: "))
    encontrado = False
    for cuenta in self.listaCuentas:
      if (cuenta.getNumero_cuenta() == numero_cuenta):
        encontrado = True
        miDeposito = Deposito(monto, cuenta)
        miDeposito.realizarDeposito(monto, cuenta)
        self.serializadorTransaccion.escribirArchivo(str(monto) + "\n")
        self.serializadorTransaccion.escribirArchivo(numero_cuenta + "\n")
        self.serializadorTransaccion.escribirArchivo(
            str(miDeposito.getnumero_transaccion()) + "\n")
    if (encontrado == False):
      print("Cuenta no encontrada, intente de nuevo...")

    # else:
    #     texto = ""
    #     for transaccion in self.listaTransaccion:
    #       texto = texto + transaccion.getNumero_cuenta() + "\n"
    #       texto = texto + str(transaccion.getmonto()) + "\n"
    #       texto = texto + transaccion.getNumero_transaccion() + "\n"
    #     self.serializadorTransaccion.sobreEscribirArchivo(texto)

  def realizarRetiro(self):
    numero_cuenta = input("Ingrese el numero de la cuenta: ")
    monto = float(input("Ingrese el monto a retirar: "))
    encontrado = False
    for cuenta in self.listaCuentas:
      if (cuenta.getNumero_cuenta() == numero_cuenta):
        encontrado = True
        miRetiro = Retiro(monto, cuenta)
        miRetiro.realizarRetiro(monto, cuenta)
        self.serializadorTransaccion.escribirArchivo(str(monto) + "\n")
        self.serializadorTransaccion.escribirArchivo(numero_cuenta + "\n")
        self.serializadorTransaccion.escribirArchivo(
            str(miRetiro.getnumero_transaccion()) + "\n")
    if (encontrado == False):
      print("Cuenta no encontrada, intente de nuevo...")

    # else:
    #     texto = ""
    #     for transaccion in self.listaTransaccion:
    #       texto = texto + transaccion.getNumero_cuenta() + "\n"
    #       texto = texto + str(transaccion.getmonto()) + "\n"
    #       texto = texto + transaccion.getNumero_transaccion() + "\n"
    #     self.serializadorTransaccion.sobreEscribirArchivo(texto)

  def generarAnalisis(self):
    miAnalisis = Analizador()
    miAnalisis.promedioCuentas(self.listaCuentas)

  def generarReporte(self):
    miReporte = Reporte()
    miReporte.generarReporte(self.listaCuentas)