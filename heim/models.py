# heim/models.py

from django.db import models

# heim/models.py

class Hofn(models.Model):
    nafn = models.CharField(max_length=100)
    lysing = models.TextField(blank=True)
    mynd = models.ImageField(upload_to="hofnir/")

    hofn_vikunnar = models.BooleanField(
        default=False,
        verbose_name="Höfn vikunnar"
    )

    def __str__(self):
        return self.nafn

class Announcement(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name="Fyrirsögn"
    )

    image = models.ImageField(
        upload_to="announcements/",
        blank=True,
        null=True,
        verbose_name="Mynd"
    )

    message = models.TextField(
        verbose_name="Tilkynning"
    )

    published = models.BooleanField(
        default=False,
        verbose_name="Birta"
    )

    created = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        verbose_name = "Tilkynning"
        verbose_name_plural = "Tilkynningar"

    def __str__(self):
        return self.title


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