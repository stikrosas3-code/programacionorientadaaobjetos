nombre="jhon"
apellido="smith"
print("ejercicio 1 declarar la variable nombre") 
print(" hola"+nombre+apellido)

print("\n ejercicio 2 operaciones")
a=15
b=4

print("suma:",a+b)
print("producto:",a*b)
print("division:",a/b)

print("\n ejercicio 3 identificar tipo de datos")
x=95.5
y=100
z="hola"
print(type(x))
print(type(y))
print(type(z))

print("\n ejercicio 4 reparto de caramelos")
caramelos=27
amigos=5
caramelos_por_amigos= caramelos//amigos 
sobra=caramelos%amigos
print("cada amigo recibe:",caramelos_por_amigos)
print("sobran:",sobra)

print("\n ejercicio 5 potenciación")
resultado=5**3
print("resultado:",resultado)

print("\n ejercicio 6 cambio de formato")
precio_texto="49.99"
precio_decimal=float(precio_texto)
resultado=precio_decimal+5
print("resultado final:",resultado)

print("\n ejercicio 7 área de un rectángulo")
base=10
altura=5
area=base*altura
print("area:",area)

print("\n ejercicio 8 suma y resta de puntos")
puntos=0
puntos+=10
puntos-=3
print("puntos finales:",puntos)

print("\n ejercicio 9 promedio de notas")
nota1=8
nota2=9
nota3=10
promedio=(nota1+nota2+nota3)/3
print("promedio:",promedio)

print("\n ejercicio 10 par o impar")
numero=7
residuo=numero%2
print("residuo:",residuo)
if residuo==0:
    print("el numero es par")
else:
    print("el numero es impar")

