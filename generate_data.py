import os
import django
import random
from decimal import Decimal
from django.utils.text import slugify

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from shop.models import Category, Product

def generate_data():
    categories = ['Laptops', 'Smartphones', 'Audio', 'Accessories', 'Monitors']
    
    # Create categories if they don't exist
    category_objs = []
    for cat_name in categories:
        cat, created = Category.objects.get_or_create(name=cat_name, slug=slugify(cat_name))
        category_objs.append(cat)
        
    adjectives = ['Pro', 'Ultra', 'Max', 'Lite', 'X', 'Plus', 'Gaming', 'Business', 'Slim', 'Air']
    nouns = ['Device', 'Gadget', 'System', 'Machine', 'Station', 'Gear', 'Unit', 'Core', 'Forge', 'Nexus']
    
    products_to_create = 100
    created_count = 0
    
    for i in range(products_to_create):
        # Generate random name
        brand = random.choice(['TechStar', 'Quantum', 'Nexus', 'Aero', 'Nova'])
        adj = random.choice(adjectives)
        noun = random.choice(nouns)
        name = f"{brand} {noun} {adj} {i+1}"
        
        category = random.choice(category_objs)
        price = Decimal(random.uniform(49.99, 2999.99)).quantize(Decimal('0.01'))
        
        # 10% discount for summer offer
        discount = Decimal('10.00')
        
        description = f"Experience the power of the {name}. Equipped with top-tier technology, it is designed to meet all your {category.name.lower()} needs. Built for performance and reliability."

        slug = slugify(name)
        
        try:
            Product.objects.create(
                category=category,
                name=name,
                slug=slug,
                description=description,
                price=price,
                discount_percentage=discount,
                available=True
            )
            created_count += 1
        except Exception as e:
            print(f"Error creating {name}: {e}")
            
    print(f"Successfully generated {created_count} products across {len(categories)} categories.")

if __name__ == '__main__':
    print("Purging existing products...")
    Product.objects.all().delete()
    print("Generating new product data...")
    generate_data()
