from django.db import models

class Assessment(models.Model):
    name = models.CharField(max_length=100)
    education = models.CharField(max_length=100)
    interest = models.CharField(max_length=50)
    experience = models.CharField(max_length=50)
    preferred_work = models.CharField(max_length=50)
    result = models.CharField(max_length=100)
    score = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.result}"
