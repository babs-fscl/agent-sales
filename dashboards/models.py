import uuid
from django.db import models
from tenants.models import Tenant

class DatabaseConnection(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE, related_name='database_connections')
    name = models.CharField(max_length=255, help_text="A friendly name for this connection, e.g., 'Production DB'")
    db_type = models.CharField(max_length=50, choices=(
        ('postgresql', 'PostgreSQL'),
        ('mysql', 'MySQL'),
        ('sqlite', 'SQLite'),
    ))
    # In a real production app, this should be encrypted using a library like django-cryptography
    connection_string = models.TextField(help_text="The full connection string/URI")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.db_type})"
