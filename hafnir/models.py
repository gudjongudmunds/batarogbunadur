from django.db import models


class Hofn(models.Model):
    rod = models.PositiveIntegerField(
        unique=True,
        verbose_name="Röð"
    )

    nafn = models.CharField(
        max_length=100,
        verbose_name="Nafn hafnar"
    )

    lysing = models.TextField(
        blank=True,
        verbose_name="Lýsing"
    )

    mynd = models.ImageField(
        upload_to="hofnir/",
        verbose_name="Mynd"
    )

    class Meta:
        verbose_name = "Höfn"
        verbose_name_plural = "Hafnir"
        ordering = ["rod"]

    def __str__(self):
        return f"{self.rod}. {self.nafn}"