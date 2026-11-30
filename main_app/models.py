from django.db import models

# ALL FIELDS BY DEFAULT ARE REQUIRED

class Car(models.Model):
    make = models.CharField(max_length=80)
    model = models.CharField(max_length=80)
    year = models.IntegerField()
    is_electric = models.BooleanField(default=False)

    class Meta:
        db_table='cars'
        ordering=['make']
