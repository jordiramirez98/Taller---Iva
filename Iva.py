# Funciones

def funcion_sin_parametros():
    print("Esta es una función sin parámetros ni retorno.")

def funcion_con_parametros(a, b):
    print(f"Suma: {a+b}")

def calcular_iva(valor):
    return valor * 0.19

def programa_calcular_iva():
    subtotal=float(input("Ingrese subtotal: "))
    iva = calcular_iva(subtotal)
    print(f"IVA: {iva}")
    return iva

def calcular_total(subtotal, iva):
    return subtotal + iva

def suma_tres(a,b,c):
    return a+b+c

def suma_tres_usuario():
    a=float(input("Num1: "))
    b=float(input("Num2: "))
    c=float(input("Num3: "))
    return a+b+c

def gastos_pasajes(l1,l2,l3,l4,l5,l6):
    return l1+l2+l3+l4+l5+l6

def total_venta(precio,cantidad):
    return precio*cantidad

def ganancia(costo,venta):
    return venta - costo

def nomina(valor_hora,horas,desc1,desc2,activo=True):
    if not activo:
        return 0
    bruto = valor_hora*horas
    return bruto - desc1 - desc2

def descuento(precio,porcentaje):
    return precio*(1-porcentaje/100)

def inventario(saldo_inicial, compradas, vendidas, baja):
    return saldo_inicial + compradas - vendidas - baja
