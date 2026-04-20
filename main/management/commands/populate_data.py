from django.core.management.base import BaseCommand
from main.models import ProductCategory, Product

class Command(BaseCommand):
    help = 'Populates the database with sample categories and products.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting data population...'))

        # Clear existing data
        Product.objects.all().delete()
        ProductCategory.objects.all().delete()
        self.stdout.write(self.style.WARNING('Cleared existing products and categories.'))

        # --- Categories & Products ---
        self.stdout.write(self.style.MIGRATE_HEADING('Creating Categories and Products...'))
        
        cat_bud, _ = ProductCategory.objects.get_or_create(name="Будматеріали", description="Матеріали для будівництва та ремонту")
        Product.objects.create(category=cat_bud, name="Цемент М500 (25 кг)", description="Високоякісний цемент для всіх видів будівельних робіт.", price="150.00")
        Product.objects.create(category=cat_bud, name="Цегла повнотіла М-100", description="Стандартна червона цегла для зведення стін.", price="8.50")
        Product.objects.create(category=cat_bud, name="Пісок річковий (1 т)", description="Просіяний пісок для будівельних розчинів.", price="500.00")

        cat_san, _ = ProductCategory.objects.get_or_create(name="Сантехніка", description="Сантехнічне обладнання та матеріали")
        Product.objects.create(category=cat_san, name="Змішувач для ванни", description="Хромований змішувач з довгим виливом та душовим комплектом.", price="1200.00")
        Product.objects.create(category=cat_san, name="Унітаз-компакт 'Cersanit'", description="Керамічний унітаз з бачком, системою зливу та сидінням.", price="3500.00")

        cat_zal, _ = ProductCategory.objects.get_or_create(name="Залізні вироби", description="Металеві конструкції та вироби")
        Product.objects.create(category=cat_zal, name="Цвяхи будівельні 100мм (1кг)", description="Сталеві цвяхи для дерев'яних конструкцій.", price="90.00")

        cat_ins, _ = ProductCategory.objects.get_or_create(name="Інструменти", description="Будівельні та ремонтні інструменти")
        Product.objects.create(category=cat_ins, name="Молоток слюсарний 500г", description="Надійний молоток з дерев'яною ручкою для різноманітних робіт.", price="250.00")

        cat_far, _ = ProductCategory.objects.get_or_create(name="Фарби та лаки", description="Фарби, лаки та засоби для фарбування")
        cat_elec, _ = ProductCategory.objects.get_or_create(name="Електрика", description="Електротехнічні матеріали та обладнання")
        cat_krip, _ = ProductCategory.objects.get_or_create(name="Кріплення", description="Кріпильні елементи та фурнітура")
        cat_ozd, _ = ProductCategory.objects.get_or_create(name="Оздоблювальні матеріали", description="Матеріали для внутрішньої та зовнішньої обробки")

        self.stdout.write(self.style.SUCCESS(f'Created {ProductCategory.objects.count()} categories and {Product.objects.count()} products.'))

        self.stdout.write(self.style.SUCCESS('Data population complete!'))
