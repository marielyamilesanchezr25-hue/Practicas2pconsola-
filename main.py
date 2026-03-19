if __name__ == "__main__":

    from operacionesMatematicas import OperacionesMatematicas
    from holaMundo import HolaMundo 

    print("este es el interfaz principal")
    print("selecciona la opcion que deseas ejecutar")
    print("1. Hola Mundo")
    print("2. Operaciones Matematicas")
    print("3. Persona")
    print("4. Figuras Geometricas")

    opcion = int(input("Ingresa el número de la opción: "))

    if opcion == 1:
        saludo = HolaMundo()
        print(saludo.mostrar())
    elif opcion == 2:
        operaciones = OperacionesMatematicas()
        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))
        print("Suma:", operaciones.sumar(a, b))
        print("Resta:", operaciones.restar(a, b))
        print("Multiplicación:", operaciones.multiplicar(a, b))
        print("División:", operaciones.dividir(a, b))
        print("División por cero:", operaciones.dividir(a, b))
    if opcion == 3:
        from persona import Persona
        nombre = input("Ingresa el nombre: ")
        anio_nacimiento = int(input("Ingresa el año de nacimiento: "))
        anio_actual = int(input("Ingresa el año actual: "))
        persona = Persona(nombre, anio_nacimiento, anio_actual)
        print(f"La edad calculada es: {persona.calcularedad()}")
        persona.mostrar()
    if opcion == 4:
        print("Selecciona la figura geométrica que deseas calcular:")
        print("1. rectangulo")
        print("2. Cuadrado")
        print("3. Triángulo")
        figura_opcion = int(input("Ingresa el número de la figura: "))
        if figura_opcion == 1: 
            from rectangulo import rectangulo
            base = float(input("Ingresa la base del rectángulo: "))
            altura = float(input("Ingresa la altura del rectángulo: "))
            rectangulo_obj = rectangulo(base, altura)
            print(f"Área del rectángulo: {rectangulo_obj.area()}")
            print(f"Perímetro del rectángulo: {rectangulo_obj.perimetro()}")
        elif figura_opcion == 2:
            from cuadrado import Cuadrado
            lado = float(input("Ingresa el lado del cuadrado: "))
            cuadrado_obj = Cuadrado(lado)
            print(f"Área del cuadrado: {cuadrado_obj.area()}")
            print(f"Perímetro del cuadrado: {cuadrado_obj.perimetro()}")
        elif figura_opcion == 3:
            from triangulo import triangulo
            base = float(input("Ingresa la base del triángulo: "))
            altura = float(input("Ingresa la altura del triángulo: "))
            triangulo_obj = triangulo(base, altura)
            print(f"Área del triángulo: {triangulo_obj.area()}")
            print(f"Perímetro del triángulo: {triangulo_obj.perimetro()}")


    