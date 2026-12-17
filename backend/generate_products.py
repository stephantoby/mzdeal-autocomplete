import json
from pathlib import Path

product = {
    "id": 1,
    "name": "Wireless Mouse",
    "brand": "Logitech",
    "category": "Informática",
    "price": 29.99,
    "description": "A high precision wireless mouse with long battery life and RGB lighting."
}

categories = ["Informática", "Telemóveis", "Veiculos", "Electrodomésticos", "Livros", "Moda"]

catalog_map= {
    "Informática": {
    "items": [
        ("Apple", "MacBook Pro", 899.0),
        ("Dell", "XPS 13", 799.0),
        ("HP", "Spectre x360", 999.0),
        ("Lenovo", "ThinkPad X1 Carbon", 1099.0),
        ("Asus", "ZenBook 14", 749.0),
        ("Acer", "Swift 3", 649.0),
        ("Microsoft", "Surface Laptop 4", 999.0)
        ],
    "variants": ["13\" 256GB Prata", "14\" 512GB Cinza", "14\" 512GB Preto", "15\" 1TB Prata", "16\" 1TB Cinza",],
    },
    
    "Telemóveis": {
    "items": [
        ("Apple", "iPhone 17", 799.0),
        ("Samsung", "Galaxy S21", 699.0),
        ("Google", "Pixel 6", 599.0),
        ("OnePlus", "9 Pro", 969.0),
        ("Xiaomi", "Mi 11", 749.0),
        ("Oppo", "Find X3 Pro", 1149.0),
        ("Sony", "Xperia 1 III", 1299.0)
        ],
    "variants": ["128GB Prata", "256GB Cinza", "512GB Preto", "1TB Laranja", "1TB Cinza",],
    },
    
    "Veiculos":{
    "items":[
        ("Toyota", "Corolla", 20000.0),
        ("Honda", "Civic", 22000.0),
        ("Ford", "Mustang", 35000.0),
        ("Chevrolet", "Camaro", 40000.0),
        ("BMW", "3 Series", 45000.0),
        ("Mercedes-Benz", "C-Class", 50000.0),
        ("Audi", "A4", 55000.0)
        ],
    "variants": ["Sedan Prata", "SUV Cinza", "Hatchback Preto", "Coupe Laranja", "Convertible Cinza"],
    },
    
    "Electrodomésticos":{
    "items":[
        ("Samsung", "Refrigerador", 800.0),
        ("LG", "Lava-Louça", 600.0),
        ("Whirlpool", "Fogão", 400.0),
        ("Bosch", "Micro-ondas", 300.0),
        ("KitchenAid", "Liquidificador", 200.0),
        ("Dyson", "Aspirador", 500.0),
        ("Philips", "Cafeteira", 150.0)
        ],
    "variants": ["Branco", "Preto", "Cinza", "Prata", "Vermelho"],
    },
    
    "Livros": {
        "items": [
            ("O'Reilly", "Python Fluente", 45.0),
            ("Pearson", "Introdução aos Algoritmos", 55.0),
            ("Penguin", "História de Portugal", 24.0),
            ("Porto Editora", "Gramática Essencial", 18.0),
            ("McGraw Hill", "Engenharia de Software", 49.0),
            ("Manning", "Sistemas Distribuídos", 52.0),
            ("Leya", "Contos Clássicos", 16.0),
        ],
        "variants": ["Capa Mole PT", "Capa Dura PT", "Edição Bolso PT", "Capa Mole EN", "Edição Universitária"],
    },
    
    "Moda":{
    "items":[
        ("Nike", "Tênis Air Max", 120.0),
        ("Adidas", "Jaqueta Windbreaker", 80.0),
        ("Zara", "Vestido Floral", 60.0),
        ("H&M", "Camiseta Básica", 20.0),
        ("Levi's", "Calça Jeans", 70.0),
        ("Gucci", "Bolsa de Couro", 1500.0),
        ("Prada", "Óculos de Sol", 400.0)
        ],
    "variants": ["P", "M", "G", "GG", "XG"],
    }
}

products = []
product_id = 1

for category, details in catalog_map.items():
    for variant in (details["variants"]):
        for brand, base_name, base_price in details["items"]:
            product = {
                "id": product_id,
                "name": f"{base_name} {variant}",
                "brand": brand,
                "category": category,
                "price": base_price,
                "description": f"{brand} {base_name} {variant} em {category}.",
            }
            product_id += 1
            products.append(product)
            
print(len(products))  
print(catalog_map.items())

output_path = Path("data/products.json")
output_path.parent.mkdir(parents=True, exist_ok=True)
with open(output_path, "w", encoding="utf-8") as file:
    json.dump(products, file, indent=4, ensure_ascii=False )
    
print(f"Generated {len(products)} products and saved to {output_path}")