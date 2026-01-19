class Persona:
    def __init__(self, nombre, edad):
        # Encapsulación: atributos protegidos
        self._nombre = nombre
        self._edad = edad

    def mostrar_info(self):
        return f"Nombre: {self._nombre}, Edad: {self._edad}"


class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        # Herencia
        super().__init__(nombre, edad)
        self.carrera = carrera

    # Polimorfismo
    def mostrar_info(self):
        return f"Nombre: {self._nombre}, Edad: {self._edad}, Carrera: {self.carrera}"


# Crear objetos
persona1 = Persona("Carlos", 40)
estudiante1 = Estudiante("Ana", 20, "Ingeniería")

# Mostrar resultados
print(persona1.mostrar_info())
print(estudiante1.mostrar_info())