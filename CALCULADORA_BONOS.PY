
#Estos son los bonos por cargo
bono_junior = 80000
bono_senior = 60000
bono_gerente = 50000


def bono_por_cargo(bono_rango):
    if bono_rango.strip().lower() == "junior":
        return bono_junior
    elif bono_rango.strip().lower() == "senior":
        return bono_senior
    elif bono_rango.strip().lower() == "gerente":
        return bono_gerente
    else:
        return 0 #en caso de que no exista rango


empleado = input("Ingrese nombre del empleado: ")
rango_empleado = input("Ingrese el cargo del empleado (Junior, Senior o Gerente): ")
sueldo = int(input("Ingrese el sueldo del trabajador: "))
bono_fin_año = sueldo * 0.1
sueldo_base = sueldo + round(bono_fin_año) + bono_por_cargo(rango_empleado)

print("--- Liquidacion de " + empleado + " ---")
print("Sueldo base:     $" + str(sueldo))
print("Bono fin de año: $" + str(round(bono_fin_año)))
print("Bono por cargo:  $" + str(bono_por_cargo(rango_empleado)))
print("Total a pagar:   $" + str(sueldo_base))