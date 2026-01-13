from django.db import models
from django.core import validators
from apps.common.models import TimeStampedModel

from apps.companies.models import Company


class EventType(models.TextChoices):
    CONFERENCE = 'conference', 'Conference'
    WORKSHOP = 'workshop', 'Workshop'
    WEBINAR = 'webinar', 'Webinar'
    MEETUP = 'meetup', 'Meetup'
    TRAINING = 'training', 'Training'
    NETWORKING = 'networking', 'Networking'

class Event(TimeStampedModel):
    name = models.CharField(max_length=255)
    capacity = models.PositiveIntegerField(null=True, blank=True, validators=[validators.MinValueValidator(1)])
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    description = models.TextField()
    type = models.CharField(
        max_length=50,
        choices=EventType.choices,
        default=EventType.CONFERENCE,
    )
    date = models.DateTimeField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
      return f"{self.name} ({self.company})"
    class Meta:
        indexes = [
            models.Index(fields=["company", "created_at"]),
            models.Index(fields=["company", "type"]),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=['name', 'company', 'type', 'date'],
                name="unique_event_per_company"
            )
        ]

