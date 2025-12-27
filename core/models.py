from core import models

class SiteInfo(models.Model):
    title = models.CharField(max_length=60)
    description = models.TextField()
    logo = models.ImageField()
    phone_number = models.IntegerField()
    email = models.EmailField(Unique=True)
    address = models.CharField(max_lenght=30)

class Meta:
    verbose_name = "Информация о сайте"
    verbose_name_plural = "Информация о сайте"

