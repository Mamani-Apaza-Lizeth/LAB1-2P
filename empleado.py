class Empleado:
    def __init__(self, nombre, edad, salario_base, años_experiencia=0):
        self.nombre=nombre
        self.edad=edad
        self._salario_base=salario_base          # protegido
        self._años_experiencia=años_experiencia  # protegido
    def calcular_salario(self):
        bono_experiencia=self._años_experiencia * 100
        return self._salario_base + bono_experiencia
    def mostrar_info(self):
        return (f"Empleado: {self.nombre}, Edad: {self.edad}, "
                f"Experiencia: {self._años_experiencia} años, "
                f"Salario: ${self.calcular_salario():.2f}")

    def aumentar_salario(self, porcentaje):
        if porcentaje > 0:
            incremento=self._salario_base * (porcentaje / 100)
            self._salario_base += incremento
            return True
        return False

class Gerente(Empleado):
    def __init__(self, nombre, edad, salario_base, bono, departamento, años_experiencia=0):
        super().__init__(nombre, edad, salario_base, años_experiencia)
        self.bono=bono
        self.departamento=departamento
    def calcular_salario(self):
        return super().calcular_salario() + self.bono
    def mostrar_info(self):
        return (f"Gerente: {self.nombre}, Edad: {self.edad}, "
                f"Experiencia: {self._años_experiencia} años, "
                f"Departamento: {self.departamento}, "
                f"Salario: ${self.calcular_salario():.2f} "
                f"(Base: ${self._salario_base:.2f} + Bono: ${self.bono:.2f})")
class Desarrollador(Empleado):
    def __init__(self, nombre, edad, salario_base, lenguaje, horas_extra=0, pago_hora=50, años_experiencia=0):
        super().__init__(nombre, edad, salario_base, años_experiencia)
        self.lenguaje=lenguaje
        self.horas_extra=horas_extra
        self.pago_hora=pago_hora
    def calcular_salario(self):
        extra=self.horas_extra * self.pago_hora
        return super().calcular_salario() + extra
    def mostrar_info(self):
        extra=self.horas_extra * self.pago_hora
        return (f"Desarrollador: {self.nombre}, Edad: {self.edad}, "
                f"Experiencia: {self._años_experiencia} años, "
                f"Lenguaje: {self.lenguaje}, "
                f"Salario: ${self.calcular_salario():.2f} "
                f"(Base: ${self._salario_base:.2f} + HE: {self.horas_extra} x ${self.pago_hora:.2f}=${extra:.2f})")
class Practicante(Empleado):
    def __init__(self, nombre, edad, salario_base, años_experiencia=0):
        super().__init__(nombre, edad, salario_base, años_experiencia)
    def calcular_salario(self):
        bono_experiencia=self._años_experiencia * 100
        return (self._salario_base * 0.7) + bono_experiencia
    def mostrar_info(self):
        return (f"Practicante: {self.nombre}, Edad: {self.edad}, "
                f"Experiencia: {self._años_experiencia} años, "
                f"Salario: ${self.calcular_salario():.2f} "
                f"(70% de ${self._salario_base:.2f})")

def mostrar_menu():
    print("\n" + "="*50)
    print("SISTEMA DE GESTIÓN DE EMPLEADOS")
    print("="*50)
    print("1. Agregar empleado regular")
    print("2. Agregar gerente")
    print("3. Agregar desarrollador")
    print("4. Agregar practicante")
    print("5. Ver todos los empleados")
    print("6. Calcular salario de un empleado")
    print("7. Ver total de nómina")
    print("8. Aumentar salario a un empleado")
    print("9. Salir")
    print("-"*50)

def agregar_empleado(empleados):
    print("\n--- NUEVO EMPLEADO REGULAR ---")
    nombre=input("Nombre: ")
    edad=int(input("Edad: "))
    salario=float(input("Salario base: $"))
    exp=int(input("Años de experiencia: "))
    nuevo=Empleado(nombre, edad, salario, exp)
    empleados.append(nuevo)
    print(f"✓ Empleado {nombre} agregado exitosamente")
    return empleados

def agregar_gerente(empleados):
    """Agrega un gerente"""
    print("\n--- NUEVO GERENTE ---")
    nombre=input("Nombre: ")
    edad=int(input("Edad: "))
    salario=float(input("Salario base: $"))
    bono=float(input("Bono: $"))
    depto=input("Departamento: ")
    exp=int(input("Años de experiencia: "))
    nuevo=Gerente(nombre, edad, salario, bono, depto, exp)
    empleados.append(nuevo)
    print(f"✓ Gerente {nombre} agregado exitosamente")
    return empleados
def agregar_desarrollador(empleados):
    print("\n--- NUEVO DESARROLLADOR ---")
    nombre=input("Nombre: ")
    edad=int(input("Edad: "))
    salario=float(input("Salario base: $"))
    lenguaje=input("Lenguaje principal: ")
    horas=int(input("Horas extra (0 si no tiene): "))
    exp=int(input("Años de experiencia: "))
    nuevo=Desarrollador(nombre, edad, salario, lenguaje, horas, 50, exp)
    empleados.append(nuevo)
    print(f"✓ Desarrollador {nombre} agregado exitosamente")
    return empleados
def agregar_practicante(empleados):
    print("\n--- NUEVO PRACTICANTE ---")
    nombre=input("Nombre: ")
    edad=int(input("Edad: "))
    salario=float(input("Salario base: $"))
    exp=int(input("Años de experiencia: "))
    nuevo=Practicante(nombre, edad, salario, exp)
    empleados.append(nuevo)
    print(f"✓ Practicante {nombre} agregado exitosamente")
    return empleados
def ver_empleados(empleados):
    if not empleados:
        print("\nNo hay empleados registrados")
        return
    print("\n" + "="*60)
    print("LISTA DE EMPLEADOS")
    print("="*60)
    for i, emp in enumerate(empleados, 1):
        print(f"{i}. {emp.mostrar_info()}")
    print("="*60)

def calcular_salario_individual(empleados):
    if not empleados:
        print("\nNo hay empleados registrados")
        return
    print("\n--- SELECCIONE EMPLEADO ---")
    for i, emp in enumerate(empleados, 1):
        print(f"{i}. {emp.nombre} ({type(emp).__name__})")
    try:
        opcion=int(input("\nNúmero del empleado: ")) - 1
        if 0 <= opcion < len(empleados):
            emp=empleados[opcion]
            print("\n" + "- "*40)
            print(emp.mostrar_info())
            print(f"Salario calculado: ${emp.calcular_salario():.2f}")
            print("- "*40)
        else:
            print("Opción inválida")
    except ValueError:
        print("Por favor ingrese un número válido")

def ver_total_nomina(empleados):
    if not empleados:
        print("\nNo hay empleados registrados")
        return
    total=sum(emp.calcular_salario() for emp in empleados)
    print("\n" + "="*50)
    print("RESUMEN DE NÓMINA")
    print("="*50)
    print(f"Total empleados: {len(empleados)}")
    print(f"Total nómina: ${total:.2f}")
    print("="*50)
def aumentar_salario_empleado(empleados):
    if not empleados:
        print("\nNo hay empleados registrados")
        return
    print("\n--- SELECCIONE EMPLEADO PARA AUMENTO ---")
    for i, emp in enumerate(empleados, 1):
        print(f"{i}. {emp.nombre} ({type(emp).__name__}) - Salario actual: ${emp.calcular_salario():.2f}")
    try:
        opcion=int(input("\nNúmero del empleado: ")) - 1
        if 0 <= opcion < len(empleados):
            emp=empleados[opcion]
            porcentaje=float(input("Porcentaje de aumento (ej. 10 para 10%): "))
            if emp.aumentar_salario(porcentaje):
                print(f"✓ Salario de {emp.nombre} aumentado en {porcentaje}%. Nuevo salario: ${emp.calcular_salario():.2f}")
            else:
                print("El porcentaje debe ser positivo.")
        else:
            print("Opción inválida")
    except ValueError:
        print("Por favor ingrese valores numéricos válidos")

if __name__=="__main__":
    empleados=[]
    empleados.append(Empleado("Juan Pérez", 30, 3000, 2))
    empleados.append(Gerente("Ana Gómez", 45, 5000, 2000, "Tecnología", 10))
    empleados.append(Desarrollador("Carlos López", 28, 3500, "Python", 10, 50, 3))
    empleados.append(Practicante("Luis Torres", 22, 1800, 0))
    print("\n*** SISTEMA DE EMPLEADOS CON HERENCIA Y POLIMORFISMO ***")
    print("Empleados de ejemplo cargados")
    while True:
        mostrar_menu()
        opcion=input("Seleccione una opción: ")
        if opcion=="1":
            empleados=agregar_empleado(empleados)
        elif opcion=="2":
            empleados=agregar_gerente(empleados)
        elif opcion=="3":
            empleados=agregar_desarrollador(empleados)
        elif opcion=="4":
            empleados=agregar_practicante(empleados)
        elif opcion=="5":
            ver_empleados(empleados)
        elif opcion=="6":
            calcular_salario_individual(empleados)
        elif opcion=="7":
            ver_total_nomina(empleados)
        elif opcion=="8":
            aumentar_salario_empleado(empleados)
        elif opcion=="9":
            print("\n¡Hasta luego!")
            break
        else:
            print("\nOpción inválida. Intente nuevamente.")