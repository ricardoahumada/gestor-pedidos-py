class DatosCliente1:
  def __init__(self, nombre, email, ciudad):
    self.nombre = nombre
    self.email = email
    self.ciudad = ciudad

  def saludo(self):
    return "Hola, soy " + self.nombre + " y vivo en " + self.ciudad + ". Mi correo electronico es " + self.email
