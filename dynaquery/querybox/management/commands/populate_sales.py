from django.core.management.base import BaseCommand
from faker import Faker
from querybox.models import SalesRecord  # change 'app' to your app name
import random


class Command(BaseCommand):
    help = "Populate SalesRecord with Faker data"

    def add_arguments(self, parser):
        parser.add_argument(
            "--rows",
            type=int,
            default=10000,
            help="Number of rows to create (default: 10,000)",
        )

    def handle(self, *args, **options):
        fake = Faker()

        categories = ["Electronics", "Mobile", "Laptop", "Audio", "Home"]
        payment_methods = ["UPI", "Cash", "Credit Card", "Debit Card"]
        cities = ["Delhi", "Mumbai", "Bangalore", "Hyderabad", "Kolkata"]

        rows = options["rows"]
        batch_size = 2000

        self.stdout.write(self.style.WARNING(f"Creating {rows} fake rows..."))

        objects = []

        for i in range(rows):
            price = random.uniform(500, 80000)
            quantity = random.randint(1, 5)
            discount = random.uniform(0, 2000)

            objects.append(
                SalesRecord(
                    product_name=fake.word().title(),
                    category=random.choice(categories),
                    price=price,
                    quantity=quantity,
                    discount=discount,
                    total_amount=price * quantity - discount,
                    order_date=fake.date_between(start_date="-1y", end_date="today"),
                    customer_city=random.choice(cities),
                    is_returned=random.choice([True, False]),
                    payment_method=random.choice(payment_methods),
                    rating=round(random.uniform(1.0, 5.0), 1),
                )
            )

            if len(objects) >= batch_size:
                SalesRecord.objects.bulk_create(objects)
                objects = []

        # Insert remaining objects
        if objects:
            SalesRecord.objects.bulk_create(objects)

        self.stdout.write(self.style.SUCCESS("✔ Dataset populated successfully!"))
