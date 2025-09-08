from django.db import models

# Create your models here.
class task(models.Model):
    title = models.CharField(max_length=200)
    is_complete = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title