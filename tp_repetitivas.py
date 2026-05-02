#EJERCICIO 1 

nombre = ""
while not nombre.isalpha():
    nombre = input("Ingrese el nombre del cliente: ")
    if not nombre.isalpha():
        print("El nombre debe contener solo letras y no estar vacío")

cantidad_str = ""
while True:
    cantidad_str = input("Cantidad de productos a comprar: ")
    if cantidad_str.isdigit():
        cantidad = int(cantidad_str)
        if cantidad > 0:
            break
    print("Ingrese un número mayor a 0")

total_sin_descuento = 0
total_con_descuento = 0.0


for i in range(1, cantidad + 1):
    
    precio_str = ""
    while not precio_str.isdigit():
        precio_str = input(f"Producto {i} - Precio: ")
        if not precio_str.isdigit():
            print("El precio debe ser un número entero")
    
    precio = int(precio_str)
    

    tiene_descuento = ""
    while tiene_descuento not in ["s", "n"]:
        tiene_descuento = input("¿Tiene descuento? (S/N): ").lower()
        if tiene_descuento not in ["s", "n"]:
            print("Ingrese 'S' para sí o 'N' para no")

    total_sin_descuento += precio
    if tiene_descuento == "s":
        precio_final = precio * 0.90  
    else:
        precio_final = precio
    
    total_con_descuento += precio_final


ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print("-" * 30)
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

#EJERCICIO 2

usuario = "alumno"
clave = "python123"

intentos_max = 3
acceso = False

for i in range(1, intentos_max + 1):
    print(f"Intento {i}/{intentos_max}")
    user = input("Usuario: ")
    pass_ = input("Clave: ")
    
    if user == usuario and pass_ == clave:
        print("Acceso concedido")
        acceso = True
        break
    else:
        print("Credenciales inválidas\n")

if not acceso:
    print("Cuenta bloqueada")
else:
    
    opcion = ""
    while opcion != "4":
        print("\n--- MENÚ DE ACCIONES ---")
        print("1) Estado de inscripción")
        print("2) Cambiar clave")
        print("3) Mensaje motivacional")
        print("4) Salir")
        
        opcion = input("Opción: ")

        
        if not opcion.isdigit():
            print("Ingrese un número válido.")
            continue
            
        if not (1 <= int(opcion) <= 4):
            print("Opción fuera de rango.")
            continue
            
        
        if opcion == "1":
            print("Estado: Inscripto")
            
        elif opcion == "2":
            
            nueva_clave = input("Nueva clave (mínimo 6 caracteres): ")
            
            if len(nueva_clave) < 6:
                print("Mínimo 6 caracteres.")
            else:
                confirmacion = input("Confirme su nueva clave: ")
                if nueva_clave == confirmacion:
                    clave = nueva_clave
                    print("Clave cambiada con éxito.")
                else:
                    print("Las claves no coinciden.")
                    
        elif opcion == "3":
            print("Mensaje: Persevera y triunfarás...")
            
    print("Sesión finalizada.")


#EJERCICIO 3


lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""


operador = ""
while not operador.isalpha():
    operador = input("Ingrese nombre del operador: ")


opcion = ""
while opcion != "5":
    print(f"\n--- AGENDA - Operador: {operador} ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Opción: ")
    if not opcion.isdigit() or not ("1" <= opcion <= "5"):
        print("Error: Opción inválida.")
        continue


    if opcion == "1":
        dia = input("Día (1=Lunes, 2=Martes): ")
        if dia == "1":
            paciente = input("Paciente: ")
            if not paciente.isalpha():
                print("El nombre debe contener solo letras")
            elif paciente in (lunes1, lunes2, lunes3, lunes4):
                print("El paciente ya tiene un turno este día")
            
            elif lunes1 == "": lunes1 = paciente; print("Reservado turno 1")
            elif lunes2 == "": lunes2 = paciente; print("Reservado turno 2")
            elif lunes3 == "": lunes3 = paciente; print("Reservado turno 3")
            elif lunes4 == "": lunes4 = paciente; print("Reservado turno 4")
            else: print("Día completo.")
        elif dia == "2":
            paciente = input("Paciente: ")
            if not paciente.isalpha():
                print("El nombre debe contener solo letras")
            elif paciente in (martes1, martes2, martes3):
                print("El paciente ya tiene un turno este día")
            elif martes1 == "": martes1 = paciente; print("Reservado turno 1")
            elif martes2 == "": martes2 = paciente; print("Reservado turno 2")
            elif martes3 == "": martes3 = paciente; print("Reservado turno 3")
            else: print("Día completo")


    elif opcion == "2":
        dia = input("Día (1=Lunes, 2=Martes): ")
        paciente = input("Paciente a cancelar: ")
        encontrado = False
        if dia == "1":
            if lunes1 == paciente: lunes1 = ""; encontrado = True
            elif lunes2 == paciente: lunes2 = ""; encontrado = True
            elif lunes3 == paciente: lunes3 = ""; encontrado = True
            elif lunes4 == paciente: lunes4 = ""; encontrado = True
        elif dia == "2":
            if martes1 == paciente: martes1 = ""; encontrado = True
            elif martes2 == paciente: martes2 = ""; encontrado = True
            elif martes3 == paciente: martes3 = ""; encontrado = True
        
        if encontrado: print("Turno cancelado")
        else: print("Paciente no encontrado")


    elif opcion == "3":
        dia = input("Ver día (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")


    elif opcion == "4":
        
        occ_l = (lunes1!="") + (lunes2!="") + (lunes3!="") + (lunes4!="")
        occ_m = (martes1!="") + (martes2!="") + (martes3!="")
        
        print(f"Lunes: {occ_l} ocupados, {4-occ_l} libres.")
        print(f"Martes: {occ_m} ocupados, {3-occ_m} libres.")
        
        if occ_l > occ_m: print("Día con más turnos: Lunes")
        elif occ_m > occ_l: print("Día con más turnos: Martes")
        else: print("Empate en cantidad de turnos.")

print("Sistema cerrado.")



#EJERCICIO 4

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidos = 0  


nombre = ""
while not nombre.isalpha():
    nombre = input("Ingrese nombre del agente (solo letras): ")

print(f"\nBienvenido, Agente {nombre}. La bóveda te espera.")


while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    if alarma and tiempo <= 3:
        print("\n¡SISTEMA BLOQUEADO! La alarma selló la bóveda.")
        break

    
    print(f"\n--- ESTADO: E:{energia} | T:{tiempo} | Cerraduras:{cerraduras_abiertas}/3 ---")
    if alarma: print("¡ALERTA: ALARMA ACTIVADA!")
    
    print("1. Forzar cerradura (-20 E, -2 T)")
    print("2. Hackear panel (-10 E, -3 T)")
    print("3. Descansar (+15 E, -1 T)")
    
    opcion = ""
    while not opcion.isdigit():
        opcion = input("Seleccione acción: ")
    
    
    
    if opcion == "1":
        
        energia -= 20
        tiempo -= 2
        forzar_seguidos += 1
        
        
        if forzar_seguidos >= 3:
            alarma = True
            print("¡CRÍTICO! La cerradura se trabó por insistencia. Alarma activada.")
        else:
            
            activar_riesgo = False
            if energia < 40:
                print("Riesgo de alarma detectado (Energía baja).")
                n_riesgo = ""
                while not n_riesgo.isdigit() or not ("1" <= n_riesgo <= "3"):
                    n_riesgo = input("Elija un número de seguridad (1-3): ")
                if n_riesgo == "3":
                    activar_riesgo = True
            
            if activar_riesgo:
                alarma = True
                print("¡Mala suerte! El esfuerzo activó los sensores.")
            else:
                cerraduras_abiertas += 1
                print("¡Cerradura abierta con éxito!")

    elif opcion == "2":
        forzar_seguidos = 0 
        energia -= 10
        tiempo -= 3
        
        print("Hackeando panel...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(f"Progreso: [{'#' * paso}{'.' * (4-paso)}] - Código: {codigo_parcial}")
            
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("¡Inyección de código exitosa! Una cerradura se liberó.")
            codigo_parcial = "" 

    elif opcion == "3":
        forzar_seguidos = 0 
        tiempo -= 1
        recuperacion = 15
        if alarma:
            recuperacion -= 10
            print("El ruido de la alarma dificulta el descanso...")
            
        energia += recuperacion
        if energia > 100: energia = 100
        print(f"Has descansado. Energía actual: {energia}")

    else:
        print("Opción no válida. Pierdes tiempo por indecisión.")
        tiempo -= 1


print("\n==============================")
if cerraduras_abiertas >= 3:
    print(f"¡VICTORIA! El Agente {nombre} ha abierto la bóveda.")
elif energia <= 0:
    print("DERROTA: Te has quedado sin energía.")
elif tiempo <= 0:
    print("DERROTA: Se terminó el tiempo.")
else:
    print("MISION FALLIDA: La seguridad te ha superado.")
print("==============================")


#EJERCICIO 5

nombre = ""
while not nombre.isalpha():
    nombre = input("Nombre del Gladiador: ")
    if not nombre.isalpha():
        print("Error: Solo se permiten letras.")

hp_gladiador = 100
hp_enemigo = 100
pociones = 3
ataque_pesado_base = 15
ataque_enemigo = 12
juego_activo = True  

print("\n=== INICIO DEL COMBATE ===")

while hp_gladiador > 0 and hp_enemigo > 0:
    print(f"\n{nombre} (HP: {hp_gladiador}) vs Enemigo (HP: {hp_enemigo}) | Pociones: {pociones}")
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    opcion = ""
    valido = False
    while not valido:
        opcion = input("Opción: ")
        if not opcion.isdigit():
            print("Error: Ingrese un número válido.")
        elif opcion not in ("1", "2", "3"):
            print("Error: Opción fuera de rango (1-3).")
        else:
            valido = True


    if opcion == "1":
        dano_final = float(ataque_pesado_base)
        
        if hp_enemigo < 20:
            dano_final = dano_final * 1.5
            print("¡GOLPE CRÍTICO!")
        
        hp_enemigo -= int(dano_final)
        print(f"¡Atacaste al enemigo por {dano_final} puntos de daño!")

    elif opcion == "2":
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            hp_enemigo -= 5
            print(" > Golpe conectado por 5 de daño")

    elif opcion == "3":
        if pociones > 0:
            hp_gladiador += 30
            if hp_gladiador > 100: hp_gladiador = 100 
            pociones -= 1
            print(f"¡Te has curado! HP actual: {hp_gladiador}")
        else:
            print("¡No quedan pociones! Pierdes el turno intentando buscar una.")

    
    if hp_enemigo > 0:
        hp_gladiador -= ataque_enemigo
        print(f">> ¡El enemigo te atacó por {ataque_enemigo} puntos de daño!")
    else:
        print(">> El enemigo está demasiado débil para contraatacar.")


print("\n==============================")
if hp_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
print("==============================")

