from django.db import models
from news.helpers import *
from news.define import *
from django.urls import reverse

# Create your models here.
class Feed(models.Model):
    name = models.CharField(unique=True, max_length=100)
    slug = models.SlugField(unique=True, max_length=100)
    status = models.CharField(max_length=10, choices=APP_VALUE_STATUS_CHOICES, default=APP_VALUE_STATUS_DEFAULT)
    ordering = models.IntegerField(default=0)
    link = models.CharField( max_length=250)

    class Meta:
        verbose_name_plural = TABLE_FEED_SHOW

    def get_absolute_url(self):
        return reverse("feed", kwargs={"feed_slug": self.slug})

    def __str__(self):
        return self.name    