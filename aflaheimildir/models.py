from django.db import models
from django.utils.text import slugify
import os
from django.core.validators import RegexValidator
from django.urls import reverse

kt_validator = RegexValidator(
    regex=r'^\d{6}-\d{4}$',
    message='Kennitala verður að vera á forminu 141270-4279'
)

simi_validator = RegexValidator(
    regex=r'^\+?[0-9 ]{7,15}$',
    message='Sláðu inn gilt símanúmer'
)

# Create your models here.

def dynamic_upload_path(instance, filename):
    return os.path.join(
        'uploads',
        'aflaheim',
        instance.__class__.__name__.lower(),
        filename
    )

class Tegundsjavaraf(models.Model):
    tegundsjavaraf = models.CharField(max_length=50)

    def __str__(self):
        return self.tegundsjavaraf

class Aflhlutdeild(models.Model):
    AFLAMARK_CHOICES = [
        ('Aflamark', 'Aflamark'),
        ('Krókaaflamark', 'Krókaaflamark'),
    ]
    nyskr_dags= models.DateTimeField(auto_now_add=True, null=True, blank=True)
    birta = models.BooleanField(null=True, blank=True, choices=[(True, 'Já'), (False, 'Nei')], default=False)
    rodun = models.IntegerField(null=True, blank=True)
    uppf_dags = models.DateField(null=True, blank=True)
    teg_hlutd = models.CharField(max_length=20,choices=AFLAMARK_CHOICES,default='Krókaaflamark')
    tegsjavaraf = models.ForeignKey(Tegundsjavaraf, on_delete=models.CASCADE, null=True, blank=True)
    afl_hlutd = models.DecimalField(null=True, blank=True, max_digits=11, decimal_places=9)
    magn_sid_uthl = models.IntegerField(null=True, blank=True)
    aaetl_samt_verd = models.PositiveIntegerField(null=True,blank=True)
    bat_nr = models.PositiveIntegerField(null=True, blank=True)
    lys_bob = models.TextField(null=True, blank=True)
    lys_selj = models.TextField(null=True, blank=True)
    kt_eiganda = models.CharField(max_length=11,validators=[kt_validator],null=True,blank=True)
    tengil_nafn = models.CharField(null=True, blank=True, max_length=100)
    tengil_simi = models.CharField(max_length=20,validators=[simi_validator],null=True,blank=True)
    tengil_tp = models.EmailField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    lmynd = models.ImageField(upload_to=dynamic_upload_path, null=True, blank=True)
    slug = models.SlugField(
    unique=True,
    blank=True,
    db_index=True,
)

    def save(self, *args, **kwargs):

        super().save(*args, **kwargs)

        if not self.slug:

            fisktegund = (
                self.tegsjavaraf.tegundsjavaraf
                if self.tegsjavaraf else ""
            )

            magn = self.magn_sid_uthl or ""

            self.slug = slugify(
                f"aflahlutdeild-{fisktegund}-{magn}-{self.pk}"
            )

            super().save(update_fields=["slug"])


    def __str__(self):
        return f"{self.tegsjavaraf} - {self.afl_hlutd}"

    def get_absolute_url(self):
        return reverse(
        'aflhlutdeildlysing_sida',
        kwargs={'slug': self.slug}
    )

    @property
    def tegund(self):
        return "Aflahlutdeild"

    @property
    def magn(self):
        return self.afl_hlutd

    @property
    def detail_url_name(self):
        return 'aflhlutdeildlysing_sida'

    @property
    def magn_lista(self):
        return self.magn

    @property
    def magn_sid_uthl_birting(self):
        if self.magn_sid_uthl is None:
            return ""

        return f"{self.magn_sid_uthl:,}".replace(",", ".") + " kg"

class Aflamark(models.Model):
    AFLAMARK_CHOICES = [
            ('Aflamark', 'Aflamark'),
            ('Krókaaflamark', 'Krókaaflamark'),
        ]
    nyskr_dags= models.DateTimeField(auto_now_add=True, null=True, blank=True)
    birta = models.BooleanField(null=True, blank=True, choices=[(True, 'Já'), (False, 'Nei')], default=False)
    rodun = models.IntegerField(null=True, blank=True)
    uppf_dags = models.DateField(null=True, blank=True)
    teg_amark = models.CharField(max_length=20,choices=AFLAMARK_CHOICES,default='Krókaaflamark')
    tegsjavaraf = models.ForeignKey(Tegundsjavaraf, on_delete=models.CASCADE, null=True, blank=True)
    magn_aflmark = models.IntegerField(null=True, blank=True)
    aaetl_samt_verd = models.PositiveIntegerField(null=True,blank=True)
    bat_nr = models.PositiveIntegerField(null=True, blank=True)
    lys_bob = models.TextField(null=True, blank=True)
    lys_selj = models.TextField(null=True, blank=True)
    kt_eiganda = models.CharField(max_length=11,validators=[kt_validator],null=True,blank=True)
    tengil_nafn = models.CharField(null=True, blank=True, max_length=100)
    tengil_simi = models.CharField(max_length=20,validators=[simi_validator],null=True,blank=True)
    tengil_tp = models.EmailField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    lmynd = models.ImageField(upload_to=dynamic_upload_path, null=True, blank=True)
    slug = models.SlugField(
    unique=True,
    blank=True,
    db_index=True,
)

    def save(self, *args, **kwargs):

        super().save(*args, **kwargs)

        if not self.slug:

            fisktegund = (
                self.tegsjavaraf.tegundsjavaraf
                if self.tegsjavaraf else ""
            )

            magn = self.magn_aflmark or ""

            self.slug = slugify(
                f"aflamark-{fisktegund}-{magn}kg-{self.pk}"
            )

            super().save(update_fields=["slug"])

    def __str__(self):
        return f"{self.tegsjavaraf} - {self.magn_aflmark}"

    def get_absolute_url(self):
        return reverse(
        'aflamarklysing_sida',
        kwargs={'slug': self.slug}
    )

    @property
    def tegund(self):
        return "Aflamark"

    @property
    def magn(self):
        return self.magn_aflmark

    @property
    def detail_url_name(self):
        return 'aflamarklysing_sida'

    @property
    def magn_lista(self):
        return self.magn

    @property
    def magn_birting(self):
        if self.magn_aflmark is None:
            return ""

        return f"{self.magn_aflmark:,}".replace(",", ".") + " kg"


class Grasleyfi(models.Model):
    nyskr_dags= models.DateTimeField(auto_now_add=True, null=True, blank=True)
    birta = models.BooleanField(null=True, blank=True, choices=[(True, 'Já'), (False, 'Nei')], default=False)
    rodun = models.IntegerField(null=True, blank=True)
    uppf_dags = models.DateField(null=True, blank=True)
    tegsjavaraf = models.ForeignKey(Tegundsjavaraf, on_delete=models.CASCADE, null=True, blank=True)
    grslbrt = models.DecimalField(null=True, blank=True, max_digits=10,decimal_places=1)
    grslnr = models.CharField(max_length=10,blank=True, null=True)
    aaetl_samt_verd = models.PositiveIntegerField(null=True,blank=True  )
    bat_nr = models.PositiveIntegerField(null=True, blank=True)
    lys_bob = models.TextField(null=True, blank=True)
    lys_selj = models.TextField(null=True, blank=True)
    kt_eiganda = models.CharField(max_length=11,validators=[kt_validator],null=True,blank=True)
    tengil_nafn = models.CharField(null=True, blank=True, max_length=100)
    tengil_simi = models.CharField(max_length=20,validators=[simi_validator],null=True,blank=True)
    tengil_tp = models.EmailField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    lmynd = models.ImageField(upload_to=dynamic_upload_path, null=True, blank=True)
    slug = models.SlugField(
    unique=True,
    blank=True,
    db_index=True,
)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if not self.slug:

            bruttotonn = self.grslbrt or ""

            self.slug = slugify(
                f"grasleyfi-{bruttotonn}bt-{self.pk}"
            )

            super().save(update_fields=['slug'])

    def __str__(self):
        return f"Grásleppuleyfi {self.grslnr}"

    def get_absolute_url(self):
        return reverse(
        'grasleyfilysing_sida',
        kwargs={'slug': self.slug}
    )

    @property
    def tegund(self):
        return "Grásleppuleyfi"

    @property
    def magn(self):
        return self.grslnr

    @property
    def detail_url_name(self):
        return 'grasleyfilysing_sida'

    @property
    def magn_lista(self):
        return self.grslbrt

    @property
    def magn_birting(self):
        if self.grslbrt is None:
            return ""

        return str(self.grslbrt).replace(".", ",") + " bt."

    
class AflaheimFyrirspurn(models.Model):

    skrdags = models.DateTimeField(
        auto_now_add=True,
        null=True,
        blank=True
    )

    tegund = models.CharField(
        max_length=30,
        null=True,
        blank=True
    )

    slug = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    tengil_nafn = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    tengil_tp = models.EmailField(
        null=True,
        blank=True
    )

    tengil_simi = models.CharField(
        max_length=20,
        validators=[simi_validator],
        null=True,
        blank=True
    )

    fyrirspurn = models.TextField(
        blank=True,
        null=True
    )

    svarad = models.DateField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Fyrirspurn #{self.pk}"