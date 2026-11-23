
from django.db import models
from AccountApp.models import Doctor, Patient
from django.utils import timezone
from django.core.exceptions import ValidationError


class Appointement(models.Model):

    reason = models.TextField()

    prescription = models.FileField(
        blank=True,
        upload_to='prescription/'
    )

    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        CONFIRMED = "CONFIRMED", "Confirmé"
        CANCELLED = "CANCELLED", "Annulé"

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    duration_minutes = models.PositiveIntegerField(default=30)

    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    appointement_date = models.DateField()

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name="appointements"
    )

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="appontements"
    )

    def clean(self):
        # Vérifier que la date du rendez-vous est future
        if self.appointement_date and self.appointement_date <= timezone.localdate():
            raise ValidationError(
                "La date du rendez-vous doit être postérieure à aujourd'hui."
            )

    class Meta:
        ordering = ["appointement_date"]

        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointement_date"],
                name="unicite_patient_doctor_date",
                violation_error_message="Ce docteur possède déjà un rendez-vous à cette date."
            )
        ]
    def __str__(self):
        return f"le rdv est pour la raison {self.reason}"