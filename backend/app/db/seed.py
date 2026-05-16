import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

from app.db.session import SessionLocal
from app.models.product import Product

products = [
    {
        "name": "Mechanical Keyboard",
        "description": "Tactile switches, compact TKL layout.",
        "price": 129.99,
        "stock": 42,
        "image_url": "https://placehold.co/400x300?text=Keyboard",
    },
    {
        "name": "USB-C Hub",
        "description": "7-in-1 hub with HDMI, SD card, and USB-A ports.",
        "price": 49.99,
        "stock": 100,
        "image_url": "https://placehold.co/400x300?text=USB+Hub",
    },
    {
        "name": "Webcam 4K",
        "description": "Crystal clear video for remote work and streaming.",
        "price": 89.99,
        "stock": 25,
        "image_url": "https://placehold.co/400x300?text=Webcam",
    },
    {
        "name": "Monitor Light Bar",
        "description": "Asymmetric lighting that doesn't cause screen glare.",
        "price": 39.99,
        "stock": 60,
        "image_url": "https://placehold.co/400x300?text=Light+Bar",
    },
    {
        "name": "Laptop Stand",
        "description": "Aluminum, adjustable height, improves posture.",
        "price": 59.99,
        "stock": 80,
        "image_url": "https://placehold.co/400x300?text=Laptop+Stand",
    },
]

def seed():
    db = SessionLocal()
    try:
        existing = db.query(Product).count()
        if existing > 0:
            print(f"Database already has {existing} products. Skipping seed.")
            return

        for p in products:
            db.add(Product(**p))

        db.commit()
        print(f"Seeded {len(products)} products successfully.")
    finally:
        db.close()

if __name__ == "__main__":
    seed()