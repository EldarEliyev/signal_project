from django.db.models.signals import post_save
from django.contrib.auth.models import User 
from django.dispatch import receiver
from.models import Book

@receiver(post_save,  sender=User)
def create_book(sender, instance, created, **kwargs):
    if created:
        Book.objects.create(author=instance, title="Default Book", price=0.00, description="")
        print(f"SIQNAL:  {instance.username} ucun avtomatik kitab yaradildi.")

