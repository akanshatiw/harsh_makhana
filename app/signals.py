from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Product, ProductVariant


@receiver(post_save, sender=Product)
def create_default_variants(sender, instance, created, **kwargs):
    if created:
        default_variants = [
            {"weight": "50g", "multiplier": 1.0, "price": instance.base_price},
            {"weight": "100g", "multiplier": 2.0, "price": instance.base_price * 2},
            {"weight": "250g", "multiplier": 4.0, "price": instance.base_price * 4},
            {"weight": "500g", "multiplier": 8.0, "price": instance.base_price * 8},
        ]

        for variant in default_variants:
            ProductVariant.objects.create(
                product=instance,
                weight=variant["weight"],
                multiplier=variant["multiplier"],
                price=variant["price"],
            )