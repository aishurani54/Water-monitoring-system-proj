from django.db import models
from django.contrib.auth.models import User


class WaterQuality(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    ph = models.FloatField()
    turbidity = models.FloatField()
    tds = models.FloatField()
    temperature = models.FloatField()
    dissolved_oxygen = models.FloatField()

    result = models.CharField(max_length=50)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.result}"

class WaterImage(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    image = models.ImageField(upload_to='water_images/')

    uploaded_at = models.DateTimeField(auto_now_add=True)

    detection_result = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.uploaded_at}"
             