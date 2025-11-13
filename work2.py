large = []
medium = []
short = []
movie = int(input("Cuantas peliculas hay: "))
for i in range(movie):
    movie_name = input("Dijite el nombre de la pelicula")
    while True:
        try:
            duration = int(input("Ingrese la duracion de la pelicula: "))
            if duration < 0:
                print("La duracion no puede ser negativo.")
                continue
            break 
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número para la duracion")
    if duration < 100:
        print("La pelicula se clasifica en duracion corta")
        short.append(movie_name)
    elif duration >= 100 and duration <= 150:
        print("La pelicula se clasifica en duracion mediana")
        medium.append(movie_name)
    elif duration > 150:
        print("La pelicula se clasifica en duracion larga")
        large.append(movie_name)

print("Las peliculas de duracion larga son")
print(large)
print("Las peliculas de duracion mediana son")
print(medium)
print("Las peliculas de duracion corta son")
print(short)