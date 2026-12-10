from django.db import models
from django.contrib.auth.models import User


class Mantra(models.Model):
    mantra_name = models.CharField(max_length=100)
    mantra_text = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.mantra_name


class JapHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mantra = models.ForeignKey(Mantra, on_delete=models.CASCADE)

    jap_count = models.IntegerField(default=0)
    completed_malas = models.IntegerField(default=0)
    jap_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.mantra.mantra_name}"