from django.db import models

class ImageModel(models.Model):
    image = models.ImageField(upload_to='images/')
    address = models.CharField(max_length=255)
    weapon_class = models.CharField(max_length=50, default='Unknown')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Image {self.pk} - {self.weapon_class}"