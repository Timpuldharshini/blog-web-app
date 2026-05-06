from typing import Any
from blog.models import Category
from django.core.management.base import BaseCommand



class Command(BaseCommand):
        help = "this command inserts category data"

        def handle(self,*args : any, **options : Any):

            # delete existing data
            Category.objects.all().delete()

            categories = ["Sports","Technology","Science","Art","Food"]

            for category_name in categories:
                Category.objects.create(name = category_name)

            self.stdout.write(self.style.SUCCESS("completed inserting data!"))
            
