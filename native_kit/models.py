from django.db import models
from django.conf import settings

class Project(models.Model):
    is_active = models.BooleanField(null=False)
    name = models.CharField(max_length=50, null=False)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='projects',
        on_delete=models.PROTECT
    )

