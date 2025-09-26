from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import *

@receiver(post_save, sender=Student)
def backup_user_data(sender, instance, **kwargs):
    with open('list_users.txt', 'a') as f:
        f.write(f"Пользователи: {instance.full_name}, {instance.email}\n")


@receiver(post_save, sender=Course)
def backup_user_data(sender, instance, **kwargs):
    with open('list_course.txt', 'a') as f:
        f.write(f"Курсы: {instance.name}, {instance.description}\n")
        