from django.db import models
from .utils import create_matricula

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
        self.matricula = create_matricula(
            self.last_name,
            self.second_last_name,
            self.first_name,
            self.birthday, 
            self.generacion
        )
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.matricula


class Alumno(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    second_last_name = models.CharField(max_length=50)
    birthday = models.DateField()
    matricula = models.CharField(max_length=50, blank=True)
    generacion = models.IntegerField()

    def save(self, *args, **kwargs):
        self.matricula = create_matricula(
            self.last_name,
            self.second_last_name,
            self.first_name,
            self.birthday, 
            self.generacion
        )
        return super().save(*args, **kwargs)

    def __str__(self):
        return self.matricula


class Clase(models.Model):
    name = models.CharField(max_length=255)
    maestros = models.ManyToManyField(Maestro, related_name="clases")
    alumnos = models.ManyToManyField(Alumno, related_name="clases")

    def __str__(self):
        return self.name