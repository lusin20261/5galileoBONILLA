
print("=============================")
print(" BIENVENIDO A MI CALCULADORA ")
print("=============================")

while True:
    print("")
    print("¿QUE OPERACIÓN DESEAS REALIZAR?")
    print("1.Suma")
    print("2.Resta")
    print("3.Multiplicación")
    print("4.División")
    print("5.potencia")
    print("6.radicación")
    print("7.salir")
    print("------------------")

    opción = input("Elige una opción")

    if opción == "1":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la suma es :",num1+num2)

    elif opción == "2":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la resta es :",num1-num2)

    elif opción == "3":
            num1 = input("Ingresa el primer número")
            num1 = int(num1)
            num2 = input("Ingresa el segundo número")
            num2 = int(num2)
            print("El resultado de la multiplicación es :",num1*num2)

    elif opción == "4":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la divisisión es :",num1/num2)

    elif opción == "5":
        num1 = input("Ingresa el primer número")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número")
        num2 = int(num2)
        print("El resultado de la potencia es :",num1**num2)

    elif opción == "6":
         num1 = input("Ingresa el primer número")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número")
         num2 = int(num2) 
         print("El resultado de la radicación es :",num1**(1/num2))

    elif opción == "7":
         print("!Gracias por usar la calculadora¡")
         break

    else:
         print("Opción incorrecta.Intenta nuevamente.")


         print("=======================================")
         print("           !HASTA PRONTO¡              ")
         print("=======================================")