# heim/models.py

from django.db import models

from django.db import models


class VefUmsogn(models.Model):
    einkunn = models.PositiveSmallIntegerField()
    athugasemd = models.TextField(blank=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.einkunn} stjörnur"
    

class PageVisit(models.Model):
    url = models.CharField(
        max_length=255,
        unique=True
    )

    visit_count = models.PositiveIntegerField(
        default=0
    )

    ip_addresses = models.TextField(
        blank=True,
        default=""
    )

    def __str__(self):
        return f"{self.url} - {self.visit_count} visits"

    def add_ip_address(self, ip_address):
        if not ip_address:
            return

        ip_list = [
            ip.strip()
            for ip in self.ip_addresses.split(',')
            if ip.strip()
        ]

        if ip_address not in ip_list:
            ip_list.append(ip_address)
            self.ip_addresses = ",".join(ip_list)
            self.visit_count += 1
            self.save()


class Fyrirspurn(models.Model):
    dags = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Dagsetning"
    )

    nafn = models.CharField(
        max_length=100,
        verbose_name="Nafn"
    )

    tp = models.EmailField(
        verbose_name="Netfang"
    )

    titill = models.CharField(
        max_length=100,
        verbose_name="Titill"
    )

    fyrirspurn = models.TextField(
        verbose_name="Fyrirspurn"
    )

    svarad = models.DateField(
    blank=True,
    null=True,
    verbose_name="Svarað"
    )

    class Meta:
        ordering = ['-dags']
        verbose_name = "Fyrirspurn"
        verbose_name_plural = "Fyrirspurnir"

    def skrrev(self):
        return f"{self.dags:%d.%m.%Y} - {self.titill}"

    def __str__(self):
        return self.skrrev()