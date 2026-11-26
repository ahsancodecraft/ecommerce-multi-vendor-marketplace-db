from sqlalchemy import Column, Integer, String, TIMESTAMP, Text, Boolean, Numeric, ForeignKey, CheckConstraint, text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

# 1. Users Table
class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    address = Column(Text)
    phone = Column(String(50))
    created_at = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

# 2. Categories Table
class Category(Base):
    __tablename__ = "categories"
    category_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    slug = Column(String(100), unique=True, nullable=False)
    description = Column(Text)
    parent_category_id = Column(Integer, ForeignKey("categories.category_id", ondelete="SET NULL"), nullable=True)

# 3. Vendors Table
class Vendor(Base):
    __tablename__ = "vendors"
    vendor_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), unique=True, nullable=False)
    business_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False)
    bank_details = Column(Text)
    verified = Column(Boolean, default=False)
    created_at = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

# 4. Products Table
class Product(Base):
    __tablename__ = "products"
    product_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    vendor_id = Column(Integer, ForeignKey("vendors.vendor_id", ondelete="CASCADE"), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.category_id", ondelete="SET NULL"), nullable=True)
    name = Column(String(150), nullable=False)
    description = Column(Text)
    sku_base = Column(String(100))
    created_at = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

# 5. Product Variants Table
class ProductVariant(Base):
    __tablename__ = "product_variants"
    variant_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey("products.product_id", ondelete="CASCADE"), nullable=False)
    sku = Column(String(100), unique=True, nullable=False)
    color = Column(String(50))
    size = Column(String(50))
    price = Column(Numeric(10, 2), nullable=False)
    stock_quantity = Column(Integer, nullable=False, default=0)
    weight = Column(Numeric(10, 2))

# 6. Orders Table
class Order(Base):
    __tablename__ = "orders"
    order_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    order_date = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))
    total_amount = Column(Numeric(10, 2), nullable=False)
    status = Column(String(50), default='pending')
    shipping_address = Column(Text, nullable=False)

# 7. Order Items Table
class OrderItem(Base):
    __tablename__ = "order_items"
    order_item_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.order_id", ondelete="CASCADE"), nullable=False)
    variant_id = Column(Integer, ForeignKey("product_variants.variant_id", ondelete="RESTRICT"), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=False)

# 8. Payments Table
class Payment(Base):
    __tablename__ = "payments"
    payment_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.order_id", ondelete="CASCADE"), unique=True, nullable=False)
    payment_date = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))
    payment_method = Column(String(50), nullable=False)
    amount = Column(Numeric(10, 2), nullable=False)
    transaction_id = Column(String(150), unique=True)
    status = Column(String(50), default='success')

# 9. Wishlists Table
class Wishlist(Base):
    __tablename__ = "wishlists"
    wishlist_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    created_at = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

# 10. Wishlist Products Table (Junction)
class WishlistProduct(Base):
    __tablename__ = "wishlist_products"
    wishlist_product_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    wishlist_id = Column(Integer, ForeignKey("wishlists.wishlist_id", ondelete="CASCADE"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.product_id", ondelete="CASCADE"), nullable=False)

# 11. Product Reviews Table
class ProductReview(Base):
    __tablename__ = "product_reviews"
    review_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.product_id", ondelete="CASCADE"), nullable=False)
    rating = Column(Integer)
    review_text = Column(Text)
    review_date = Column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))

# 12. Product Review Images Table
class ProductReviewImage(Base):
    __tablename__ = "product_review_images"
    review_image_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    review_id = Column(Integer, ForeignKey("product_reviews.review_id", ondelete="CASCADE"), nullable=False)
    image_url = Column(String(512), nullable=False)