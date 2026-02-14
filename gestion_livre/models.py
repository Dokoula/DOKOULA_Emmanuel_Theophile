from django.db import models
from django.utils import timezone

class Livre(models.Model):
    titre   = models.CharField(max_length=200)
    auteur  = models.CharField(max_length=150)
    isbn    = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.titre} – {self.auteur}"

    @property
    def est_disponible(self):
        return not self.emprunts.filter(date_retour__isnull=True).exists()


class Emprunt(models.Model):
    livre = models.ForeignKey(Livre,on_delete=models.CASCADE,related_name='emprunts')
    date_emprunt = models.DateField(default=timezone.now)
    date_retour  = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Emprunt de {self.livre} le {self.date_emprunt}"

    class Meta:
        verbose_name = "Emprunt"
        verbose_name_plural = "Emprunts"