from django.db import models
from apps.common.models import TimeStampedModel
from django.contrib.auth.models import User

from apps.events.models import Event


class RegistrationStatus(models.TextChoices):
    PENDING = 'pending', 'Pending'
    CONFIRMED = 'confirmed', 'Confirmed'
    CANCELLED = 'cancelled', 'Cancelled'

class Registration(TimeStampedModel):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=20,
        choices=RegistrationStatus.choices,
        default=RegistrationStatus.PENDING
    )
    
    class Meta:
        indexes = [
            models.Index(fields=["event", "created_at"]),
            models.Index(fields=["user", "created_at"]),
            models.Index(fields=["status", "created_at"]),
        ]

        constraints = [
            models.UniqueConstraint(
                fields=["user", "event"],
                name="unique_registration_per_user_per_event"
            )
        ]

    def __str__(self):
        return f"{self.user} → {self.event} ({self.status})"