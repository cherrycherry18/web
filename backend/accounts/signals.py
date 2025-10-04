from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from .models import User

@receiver(post_save, sender=User)
def generate_membership_id(sender, instance, created, **kwargs):
    if created and not instance.membership_id:
        year = timezone.now().year
        pid = str(instance.id).zfill(5)
        instance.membership_id = f"SOCRP-{year}-{pid}"
        # update without triggering infinite loop (created=False next time)
        instance.save(update_fields=["membership_id"])