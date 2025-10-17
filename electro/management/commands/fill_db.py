from django.core.management.base import BaseCommand
from electro.models import Product, NetworkNode
from datetime import date

class Command(BaseCommand):
    help = 'Fills the database with initial data'

    def handle(self, *args, **options):
        self.stdout.write("Clearing old data...")
        Product.objects.all().delete()
        NetworkNode.objects.all().delete()

        self.stdout.write("Creating new data...")

        # Создаем продукты
        product1 = Product.objects.create(name="Смартфон", model="Galaxy S25", release_date=date(2025, 3, 15))
        product2 = Product.objects.create(name="Ноутбук", model="ZenBook 14", release_date=date(2024, 9, 1))
        product3 = Product.objects.create(name="Наушники", model="WH-1000XM5", release_date=date(2022, 5, 20))

        # Создаем Завод (уровень 0)
        factory = NetworkNode.objects.create(
            name="Завод 'Электроника-Плюс'",
            level=0,
            email="factory@example.com",
            country="Россия",
            city="Москва",
            street="Промышленная",
            house_number="1",
            debt=0.00
        )
        factory.products.add(product1, product2, product3)

        # Создаем Розничную сеть (уровень 1), поставщик - Завод
        retail_network = NetworkNode.objects.create(
            name="Сеть 'ТехноМир'",
            level=1,
            email="retail@example.com",
            country="Россия",
            city="Санкт-Петербург",
            street="Невский проспект",
            house_number="10",
            supplier=factory,
            debt=50000.75
        )
        retail_network.products.add(product1, product2)

        # Создаем ИП (уровень 2), поставщик - Розничная сеть
        entrepreneur = NetworkNode.objects.create(
            name="ИП Иванов",
            level=2,
            email="ip_ivanov@example.com",
            country="Россия",
            city="Санкт-Петербург",
            street="Садовая",
            house_number="5",
            supplier=retail_network,
            debt=2500.00
        )
        entrepreneur.products.add(product1)

        self.stdout.write(self.style.SUCCESS('Successfully filled the database with initial data.'))
