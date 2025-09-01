class Coche:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def __str__(self):
        return f"Coche(marca='{self.marca}', modelo='{self.modelo}')"