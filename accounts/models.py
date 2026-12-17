from django.db import models
import bcrypt

# Create your models here.
class CustomUser(models.Model):
    class Role(models.TextChoices):
        ADMIN = "ADMIN"
        MAESTRO = "MAESTRO"
    correo = models.EmailField(max_length=255)
    password = models.CharField(max_length=255)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    role = models.CharField(choices=Role.choices)
    def save(self,*args, **kwargs):
        ##convertir en bites la contraseña que viene en texto plano
        pass_bites = self.password.encode()
        ##generar el salt (generar codigo random)
        salt = bcrypt.gensalt()
        ##hasheamos la contraseña
        hash_pass = bcrypt.hashpw(pass_bites,salt)
        ##la contraseña hasheada la convertimos en texto
        ##reemplazamos la contraseña antigua por la nueva
        self.password = hash_pass.decode()
        super(CustomUser,self).save(*args, **kwargs)