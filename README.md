# E-Commerce Multi-Vendor Marketplace — PostgreSQL Database Architecture

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?style=flat-square&logo=postgresql&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-DDL%20%2F%20DML-CC2927?style=flat-square)
![Normalization](https://img.shields.io/badge/Design-3NF%20Normalized-2EA44F?style=flat-square)
![Alembic](https://img.shields.io/badge/Migrations-Alembic-6BA539?style=flat-square)

A normalized (3NF) relational database architecture designed in **PostgreSQL 16** for a scalable **Multi-Vendor E-Commerce Marketplace**. The schema models end-to-end marketplace workflows including multi-seller onboarding, hierarchical product catalogs, SKU-level product variants, order fulfillment, payment tracking, verified reviews with media attachments, and many-to-many customer wishlists.

---

## Entity-Relationship Diagram (ERD)

![E-Commerce Multi-Vendor ERD](assets/erd-diagram.png)

---

## Database Schema Overview (13 Tables)

The database (`E_Commerce_Multi_Vendor_Marketplacedb`) is organized into four core functional domains alongside schema migration tracking:

| Domain | Table Name | Architectural Role |
| :--- | :--- | :--- |
| **Identity & Sellers** | `users` | Stores customer and platform user accounts with hashed credentials and contact details. |
| | `vendors` | Represents independent marketplace sellers linked to user accounts. |
| **Catalog & Variants** | `categories` | Organizes marketplace listings into structured product categories. |
| | `products` | Core product listings owned by specific `vendors` and mapped to `categories`. |
| | `product_variants` | Manages SKU-level attributes (e.g., size, color, pricing, and stock per variant). |
| **Orders & Payments** | `orders` | Tracks customer purchase headers, order status, and timestamps. |
| | `order_items` | Line-item breakdown linking `orders` to specific `product_variants` and quantities. |
| | `payments` | Records transaction status, payment methods, and settlement details per order. |
| **Engagement & Lists** | `product_reviews` | Customer ratings and written feedback tied to products and users. |
| | `product_review_images` | One-to-many media storage for user-uploaded review photos. |
| | `wishlists` | Customer-owned saved product collections. |
| | `wishlist_products` | Junction table resolving the many-to-many relationship between `wishlists` and `products`. |
| **Schema Versioning** | `alembic_version` | Tracks database migration revisions managed via SQLAlchemy / Alembic. |

---

## pgAdmin 4 Implementation Preview

![pgAdmin 4 Schema Preview](assets/pgadmin-tables.png)

---

## Local Setup & Restoration

1. **Clone the repository**
   ```bash
   git clone [https://github.com/ahsancodecraft/ecommerce-multi-vendor-marketplace-db.git](https://github.com/ahsancodecraft/ecommerce-multi-vendor-marketplace-db.git)
   cd ecommerce-multi-vendor-marketplace-db
   ```

2. **Create the PostgreSQL database**
   ```bash
   psql -U postgres -c "CREATE DATABASE ecommerce_marketplace_db;"
   ```

3. **Restore the schema**
   ```bash
   psql -U postgres -d ecommerce_marketplace_db -f schema.sql
   ```

---

## Author

**Muhammad Ahsan** — AI Backend Developer  
- GitHub: [@ahsancodecraft](https://github.com/ahsancodecraft)  
- LinkedIn: [Muhammad Ahsan](https://www.linkedin.com/in/muhammad-ahsan-4433031aa)