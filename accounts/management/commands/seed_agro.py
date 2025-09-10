
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from products.models import Category, SubCategory

class Command(BaseCommand):
    help = "Seed initial roles, categories, and users"

    def handle(self, *args, **opts):
        User = get_user_model()

        # Roles via custom user; create users
        users = [
            ('farmer1','FARMER','Kanyakumari'),
            ('farmer2','FARMER','Tirunelveli'),
            ('buyerhead','BUYER_HEAD','HQ'),
            ('buyer','BUYER','HQ'),
            ('manager','MANAGER','HQ'),
            ('admin','ADMIN','HQ'),
        ]
        for u, role, region in users:
            obj, created = User.objects.get_or_create(username=u, defaults={'role':role, 'region':region})
            if created:
                obj.set_password('password')
                if role in ['ADMIN']:
                    obj.is_staff = True
                    obj.is_superuser = True
                obj.save()
                self.stdout.write(self.style.SUCCESS(f"Created {u}/{role}"))
            else:
                self.stdout.write(f"User {u} exists")

        veg, _ = Category.objects.get_or_create(name='Vegetables')
        fruit, _ = Category.objects.get_or_create(name='Fruits')
        for name in ['Tomato','Brinjal','Onion','Potato']:
            SubCategory.objects.get_or_create(category=veg, name=name)
        for name in ['Mango','Banana','Apple','Orange']:
            SubCategory.objects.get_or_create(category=fruit, name=name)

        self.stdout.write(self.style.SUCCESS("Seed complete"))
