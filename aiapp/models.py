from django.db import models
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.db import models

class CheckIn(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    mood = models.CharField(max_length=50)
    note = models.TextField(blank=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.mood}"



class login(models.Model):
    user_name=models.CharField(max_length=40)
    password=models.CharField(max_length=40)


class registration(models.Model):

    email = models.EmailField(unique=True)

    username = models.CharField(max_length=150)

    full_name = models.CharField(max_length=255)

    phone_number = models.CharField(max_length=10)

    gender = models.CharField(max_length=200)

    password = models.CharField(max_length=255)

    USERNAME_FIELD = 'email'

    REQUIRED_FIELDS = ['username', 'full_name']

    def __str__(self):

        return self.username


class PasswordReset(models.Model):

    user = models.ForeignKey(
        registration,
        on_delete=models.CASCADE
    )

    token = models.CharField(
        max_length=200,
        unique=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.user.email

class MeditationMode(models.Model):
    MODE_CHOICES = [
        ('anxity', 'Anxiety Relief'),
        ('stress', 'Stress Relief'),
        ('focus', 'Deep Focus'),
        ('better', 'Better Sleep'),
    ]

    mode_key = models.CharField(max_length=20, choices=MODE_CHOICES, unique=True)
    title = models.CharField(max_length=100)
    description = models.TextField()
    duration_minutes = models.PositiveIntegerField()
    audio_file = models.FileField(upload_to='audio/')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


