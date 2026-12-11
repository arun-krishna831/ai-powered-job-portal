from django.db import models
from django.conf import settings


class Company(models.Model):

    employer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='companies'
    )

    name = models.CharField(max_length=200)

    description = models.TextField()

    location = models.CharField(max_length=200)

    website = models.URLField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name