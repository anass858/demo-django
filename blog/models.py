from django.db import models


class Article(models.Model):
    title = models.CharField("Titre", max_length=120)
    author = models.CharField("Auteur", max_length=60)
    content = models.TextField("Contenu")
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return self.title
