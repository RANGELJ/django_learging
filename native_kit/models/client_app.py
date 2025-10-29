from django.db import models
from .project import Project

class ClientApp(models.Model):
    is_active = models.BooleanField(null=False)
    name = models.CharField(max_length=50, null=False)
    project = models.ForeignKey(Project, related_name="apps", on_delete=models.PROTECT)