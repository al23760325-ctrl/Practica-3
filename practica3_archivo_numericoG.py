import turtle
import os
import random

#funcion para cargar archivo en la matriz
def crear_archivo_matriz_si_no_existe(nombre_archivo="matriz.txt"):
    if not os.path.exists(nombre_archivo):
        with open(nombre_archivo, "w") as f:
            for _ in range (100):
                linea = "".join(str(random.randint(0, 9)) for _ in range(100))
                f.write(linea + "\n")

#cargar la matriz desde archivo
def carga_matriz(archivo):
    matriz = []
    with open(archivo, "r") as f:
        for line in f:
            matriz.append([int(num) for num in line.strip()])
    return matriz

    #asignar colores a los numeros del 0 a 9
colores = {
    0: "red", #rojo
    1: "blue", #azul
    2: "green", #verde
    3: "yellow", #amarillo
    4: "purple", #morado
    5: "orange", #naranja
    6: "pink", #rosa
    7: "brown", #marron
    8: "cyan", #cian
    9: "magenta", #magenta
}

#inicializacion de la ventana de turtle
screen = turtle.Screen()
screen.bgcolor("white")
screen.setup(width=800, height=800)
screen.tracer(0) #desactivar la actualizacion automatica para acelerar el dibujo

#crear la tortuga
t = turtle.Turtle()
t.hideturtle()
t.speed(0) #maxima velocidad

#funcion para dibujar la matriz
def dibujar_matriz(matriz):
    t.penup()
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            #mover  a la coordenada x,y
            x = j - 50 #para centrar en el canvas
            y = 50 - i# para invertir la direcon y
            t.goto(x * 8, y * 8) #multiplocamos por 10 para escalar los pixeles
            # asignar color segun el vaolr de la matriz
            num = matriz[i][j]
            t.color(colores[num])
            t.dot(6) #dibujar el pixel como un punto

    screen.update()#actualizar la pantalla despues de todo el dibujo

#main
def main():
    #cargar la matriz desde el archivo
    crear_archivo_matriz_si_no_existe()
    matriz = carga_matriz("matriz.txt")
    print(f"matriz cargada con {len(matriz)} filas y {len(matriz[0])} columnas")
    dibujar_matriz(matriz)
    turtle.done()

if __name__ == "__main__":
    main()

        
        
        

