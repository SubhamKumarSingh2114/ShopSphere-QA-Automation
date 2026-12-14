import uuid
from decimal import Decimal
from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.models.cart import Cart
from app.models.order import Order, OrderItem, OrderStatus, Payment, PaymentStatus
from app.models.product import Category, Product
from app.models.user import User, UserRole


def seed_database(db: Session) -> None:
    if db.query(User).count() > 0:
        return

    # 1. Users (1 Admin + 3 Customers) - Dev-only credentials
    admin = User(
        email="admin@shopsphere.com",
        full_name="ShopSphere Admin",
        hashed_password=get_password_hash("Admin@12345"),
        role=UserRole.ADMIN,
    )
    customers = [
        User(
            email="alice@shopsphere.com",
            full_name="Alice Johnson",
            hashed_password=get_password_hash("Customer@123"),
            role=UserRole.CUSTOMER,
        ),
        User(
            email="bob@shopsphere.com",
            full_name="Bob Smith",
            hashed_password=get_password_hash("Customer@123"),
            role=UserRole.CUSTOMER,
        ),
        User(
            email="charlie@shopsphere.com",
            full_name="Charlie Brown",
            hashed_password=get_password_hash("Customer@123"),
            role=UserRole.CUSTOMER,
        ),
    ]
    db.add(admin)
    db.add_all(customers)
    db.flush()

    for user in [admin, *customers]:
        db.add(Cart(user_id=user.id))

    # 2. Categories
    categories_data = [
        ("Electronics", "Laptops, headphones, smartwatches, and accessories"),
        ("Home & Office", "Ergonomic furniture, lighting, and desk essentials"),
        ("Fashion", "Apparel, footwear, and everyday bags"),
        ("Sports & Fitness", "Training gear, yoga mats, and hydration"),
        ("Books & Media", "Technical books, e-readers, and productivity journals"),
    ]
    categories = {}
    for name, desc in categories_data:
        cat = Category(name=name, description=desc)
        db.add(cat)
        categories[name] = cat
    db.flush()

    # 3. 20 Realistic Products
    products_data = [
        ("ProBook 15 Laptop", "15.6-inch developer workstation, 16GB RAM, 512GB SSD", Decimal("1199.99"), 15, "ELEC-001", "Electronics"),
        ("NoiseCancel Wireless Headphones", "Active noise cancellation, 35h battery life", Decimal("249.50"), 25, "ELEC-002", "Electronics"),
        ("4K UltraSharp Monitor 27\"", "IPS panel with USB-C 90W power delivery", Decimal("479.00"), 8, "ELEC-003", "Electronics"),
        ("Mechanical Tactile Keyboard", "Hot-swappable switches, RGB backlight", Decimal("129.99"), 3, "ELEC-004", "Electronics"),
        ("Ergonomic Wireless Mouse", "Precision sensor, multi-device Bluetooth", Decimal("59.99"), 40, "ELEC-005", "Electronics"),
        ("SmartWatch Series X", "AMOLED display, heart rate and GPS tracking", Decimal("299.00"), 0, "ELEC-006", "Electronics"),
        ("USB-C 10-in-1 Hub", "HDMI 4K, Ethernet, SD card, 100W PD", Decimal("49.99"), 30, "ELEC-007", "Electronics"),
        ("Standing Desk Converter", "Dual-tier height adjustable workstation", Decimal("189.00"), 12, "HOME-001", "Home & Office"),
        ("Ergonomic Mesh Office Chair", "Lumbar support and adjustable armrests", Decimal("349.00"), 4, "HOME-002", "Home & Office"),
        ("LED Desk Lamp Pro", "Dimmable eye-care task lamp with wireless charger", Decimal("44.99"), 22, "HOME-003", "Home & Office"),
        ("Ceramic Pour-Over Coffee Set", "Minimalist matte black brewer and carafe", Decimal("38.50"), 18, "HOME-004", "Home & Office"),
        ("Waterproof Commuter Backpack", "Fits 16-inch laptop, anti-theft pocket", Decimal("79.99"), 20, "FASH-001", "Fashion"),
        ("Classic Leather Belt", "Full-grain leather with brushed buckle", Decimal("34.99"), 35, "FASH-002", "Fashion"),
        ("Running Sneakers Aero", "Lightweight breathable mesh running shoes", Decimal("114.99"), 2, "FASH-003", "Fashion"),
        ("Merino Wool Crewneck", "Soft temperature-regulating everyday sweater", Decimal("89.00"), 14, "FASH-004", "Fashion"),
        ("Pro Grip Yoga Mat", "6mm eco-friendly non-slip exercise mat", Decimal("42.00"), 28, "SPRT-001", "Sports & Fitness"),
        ("Insulated Stainless Bottle 1L", "Keeps drinks cold 24h, leak-proof cap", Decimal("29.99"), 50, "SPRT-002", "Sports & Fitness"),
        ("Adjustable Dumbbell Set", "5-25 lbs quick-lock home fitness weights", Decimal("199.99"), 5, "SPRT-003", "Sports & Fitness"),
        ("Clean Architecture & QA Handbook", "Enterprise software engineering & testing guide", Decimal("45.00"), 60, "BOOK-001", "Books & Media"),
        ("Hardcover Dot-Grid Journal", "120gsm fountain-pen friendly paper, 200 pages", Decimal("19.99"), 0, "BOOK-002", "Books & Media"),
    ]

    products = []
    for name, desc, price, stock, sku, cat_name in products_data:
        p = Product(
            name=name,
            description=desc,
            price=price,
            stock_quantity=stock,
            sku=sku,
            category_id=categories[cat_name].id,
            image_url=f"https://picsum.photos/seed/{sku}/400/300",
            is_active=True,
        )
        db.add(p)
        products.append(p)
    db.flush()

    # 4. Sample Orders
    order1 = Order(
        order_number=f"ORD-{uuid.uuid4().hex[:10].upper()}",
        user_id=customers[0].id,
        status=OrderStatus.DELIVERED,
        total_amount=Decimal("249.50"),
        shipping_address="123 Market St, San Francisco, CA 94105",
        is_paid=1,
    )
    db.add(order1)
    db.flush()
    db.add(
        OrderItem(
            order_id=order1.id,
            product_id=products[1].id,
            product_name=products[1].name,
            quantity=1,
            unit_price=products[1].price,
        )
    )
    db.add(
        Payment(
            order_id=order1.id,
            user_id=customers[0].id,
            amount=order1.total_amount,
            status=PaymentStatus.SUCCESS,
            transaction_reference=f"TEST-TXN-{uuid.uuid4().hex[:12].upper()}",
            payment_method="TEST_CARD",
            is_test_payment=1,
        )
    )

    order2 = Order(
        order_number=f"ORD-{uuid.uuid4().hex[:10].upper()}",
        user_id=customers[1].id,
        status=OrderStatus.PENDING,
        total_amount=Decimal("79.99"),
        shipping_address="456 Elm Ave, Austin, TX 78701",
        is_paid=0,
    )
    db.add(order2)
    db.flush()
    db.add(
        OrderItem(
            order_id=order2.id,
            product_id=products[11].id,
            product_name=products[11].name,
            quantity=1,
            unit_price=products[11].price,
        )
    )

    db.commit()
