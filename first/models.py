from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    views = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Стаття"
        verbose_name_plural = "Статті"

# models.py
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    tags = models.CharField(max_length=100)
    is_published = models.BooleanField(default=True)


class Author(models.Model):
    name = models.CharField(max_length=100)
    

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    rating = models.FloatField()
    pages = models.IntegerField()



from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    # Add your custom fields here if any

    bio = models.TextField(
        max_length=500,
        blank=True,
        verbose_name="Коротка біографія"
    )


    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name=('groups'),
        blank=True,
        help_text=(
            'The groups this user belongs to. A user will get all permissions '
            'granted to each of their groups.'
        ),
        related_name="customuser_set", # Unique reverse accessor name
        related_query_name="customuser",
    )
    
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name=('user permissions'),
        blank=True,
        help_text=('Specific permissions for this user.'),
        related_name="customuser_set", # Unique reverse accessor name
        related_query_name="customuser",
    )

    

class Profile(models.Model):
    """Профіль користувача з аватаром"""


    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        verbose_name="Користувач"
    )

    skills = models.TextField(
        blank=True,
        help_text="Напр. Python, Django, JS",
        verbose_name="Навички"
    )

    class Meta:
        verbose_name = "Профіль"
        verbose_name_plural = "Профілі"


    def __str__(self):
        return f"Профіль {self.user.username}"


from django.db.models.signals import post_save
from django.dispatch import receiver


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Створюємо профіль при створенні користувача"""
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Зберігаємо профіль разом з користувачем"""
    if hasattr(instance, 'profile'):
        instance.profile.save()

