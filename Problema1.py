sesion1=["10010",60,5]
sesion2=["10020",25,9]
sesion3=["10030",32,2]
sesion4=["10040",142,10]
sesion5=["10050",230,8]
sesion=[sesion1,sesion2,sesion3,sesion4,sesion5]

for a in range(5):
    if sesion[a][1]>180 and sesion[a][2]>8:
        clasificacion="Alto"
    elif sesion[a][1]<60 or sesion[a][2]<3:
        clasificacion="Bajo"
    else: clasificacion="Medio"

    print("ID del cliente " + str(a+1) + ": " + sesion[a][0])
    print("Clasificación de compromiso: "+ clasificacion + '\n')