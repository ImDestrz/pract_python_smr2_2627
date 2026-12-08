notas = {
    "Ana": 7,
    "Luis": 4,
    "Marta": 9,
    "Pedro": 3,
    "Sofia": 6
}

suma = 0
mejor_nota = 0
mejor_alumno = ""

suspendidos = []

for alumno in notas:
    nota = notas[alumno]

    suma = suma + nota

    if nota > mejor_nota:
        mejor_nota = nota
        mejor_alumno = alumno

    if nota < 5:
        suspendidos.append(alumno)

media = suma / len(notas)

print("Media de notas:", media)
print("Alumno con mejor nota:", mejor_alumno, "con un", mejor_nota)
print("Alumnos suspendidos:", suspendidos)