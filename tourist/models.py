from django.db import models


class TouristDestination(models.Model):
    name = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    description = models.TextField()
    weather = models.CharField(max_length=50)
    google_map_link = models.URLField(blank=True)

    def __str__(self):
        return self.name

class DestinationImage(models.Model):
    destination = models.ForeignKey(
        TouristDestination,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(upload_to='destination_images/')
    uploaded_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"Image for {self.destination.name}"