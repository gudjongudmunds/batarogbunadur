from django.db import models

# Create your models here.
from django.db import models

class OrdSkyring(models.Model):
    ord = models.CharField(max_length=100, unique=True)
    skyring = models.TextField()

    class Meta:
        verbose_name = "Orðskýring"
        verbose_name_plural = "Orðskýringar"

    def __str__(self):
        return self.ord