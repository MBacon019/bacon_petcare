from django.db import models


class Especie(models.Model):
    nombre = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.nombre


class Mascota(models.Model):
    especie  = models.ForeignKey(
                Especie,
                on_delete=models.PROTECT,
                related_name='mascotas'
                )
    nombre   = models.CharField(max_length=120)
    chip     = models.CharField(max_length=30, unique=True)
    peso_kg  = models.DecimalField(max_digits=8, decimal_places=2)
    edad     = models.IntegerField()
    vacunada = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.chip} — {self.nombre}"