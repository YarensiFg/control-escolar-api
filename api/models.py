from django.db import models

# Create your models here.
class Maestro(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    second_last_name = models.CharField(max_length=50)
    birthday = models.DateField()
    major = models.CharField(max_length=255)
    matricula = models.CharField(max_length=50, blank=True)
    generacion = models.IntegerField()

    def save(self, *args, **kwargs):
        # creamos la matricula
        # dos primeras letras del apellido paterno
        matricula: str = self.last_name[:2]
        # dos primeras letras del apellido materno
        matricula = matricula + self.second_last_name[:2]
        # dos primera del primer o unico nombre
        matricula = matricula + self.first_name[:2]
        # año + mes + dia
        anio: int = self.birthday.year
        mes: int = self.birthday.month
        dia: int = self.birthday.day
        matricula = matricula + f"{str(anio)[2:]}{self.add_zero(mes)}{self.add_zero(dia)}"
        # generacion
        matricula = matricula + str(self.generacion)[2:]
        self.matricula = matricula.upper()
        return super().save(*args, **kwargs)

    def add_zero(self, num: int) -> str:
        if num < 10:
            return f"0{num}"
        else:
            return str(num)

    def __str__(self):
        return self.matricula