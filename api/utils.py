from datetime import date

def add_zero(num: int) -> str:
    if num < 10:
        return f"0{num}"
    else:
        return str(num)

def create_matricula(last_name: str, second_last_name: str, first_name: str, birthday: date, generacion: int):
    # creamos la matricula
    # dos primeras letras del apellido paterno
    matricula: str = last_name[:2]
    # dos primeras letras del apellido materno
    matricula = matricula + second_last_name[:2]
    # dos primera del primer o unico nombre
    matricula = matricula + first_name[:2]
    # año + mes + dia
    anio: int = birthday.year
    mes: int = birthday.month
    dia: int = birthday.day
    matricula = matricula + f"{str(anio)[2:]}{add_zero(mes)}{add_zero(dia)}"
    # generacion
    matricula = matricula + str(generacion)[2:]
    return matricula.upper()