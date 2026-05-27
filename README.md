# django-ecommerce-project
# 🛒 ShopNest — Django E-Commerce Platform

A lightweight, full-stack e-commerce web application built with **Django 5.2** and **MySQL**, featuring product management and a shopping cart system with a clean Bootstrap 5 UI.

---

## 📌 Project Name Suggestions

| Name | Why it works |
|------|-------------|
| **ShopNest** | Conveys a cozy, organized shopping hub — modern and brandable |
| **CartFlow** | Emphasizes the core cart functionality, clean and developer-friendly |
| **MarketDjango** | Makes the Django stack immediately clear to recruiters/collaborators |
| **PyMart** | Python-powered marketplace — short, memorable, tech-savvy |

> ✅ **Recommended:** `ShopNest` — professional, unique, and easy to remember on GitHub.

---

## 🚀 Features

- **Product Management** — Add, view, and delete products via a clean form interface
- **Product Catalog** — Browse all available products in a responsive Bootstrap card grid
- **Shopping Cart** — Add products to cart, view cart contents, and remove items
- **Django Admin Panel** — Built-in admin interface for backend data management
- **MySQL Database** — Persistent relational storage using Django ORM
- **Bootstrap 5 UI** — Responsive, mobile-friendly design out of the box

---

## 🧱 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend Framework | Django 5.2 |
| Language | Python 3.10 |
| Database | MySQL 8.x |
| Frontend | HTML5, Bootstrap 5.3, Django Templates |
| ORM | Django ORM |
| Server | Django Dev Server (WSGI/ASGI ready) |

---

## 📁 Project Structure

```
ShopNest/
├── ecomapp/                   # Django project root
│   ├── ecomapp/
│   │   ├── settings.py        # Project configuration
│   │   ├── urls.py            # Root URL dispatcher
│   │   ├── wsgi.py            # WSGI entry point
│   │   └── asgi.py            # ASGI entry point
│   ├── productapp/            # Core application
│   │   ├── models.py          # Product & Cart database models
│   │   ├── views.py           # Business logic & view handlers
│   │   ├── urls.py            # App-level URL routing
│   │   ├── admin.py           # Admin panel registration
│   │   ├── migrations/        # Database migration files
│   │   └── templates/         # HTML templates
│   │       ├── add_product.html
│   │       ├── productlist.html
│   │       ├── viewcart.html
│   │       └── success*.html
│   └── manage.py              # Django management CLI
└── requirements.txt           # Python dependencies
```

---

## 🗄️ Database Models

### `productmodel`
| Field | Type | Description |
|-------|------|-------------|
| `pid` | AutoField (PK) | Unique product ID |
| `pname` | CharField | Product name |
| `ptype` | CharField | Product category/type |
| `pprice` | CharField | Product price (₹) |
| `pquantity` | CharField | Available stock quantity |

### `cart`
| Field | Type | Description |
|-------|------|-------------|
| `cartid` | AutoField (PK) | Unique cart entry ID |
| `productid` | IntegerField | Reference to product |
| `pprice` | FloatField | Price at time of adding to cart |

---

## 🔗 API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET/POST | `/product/addproduct/` | Add a new product |
| GET | `/product/viewallproducts/` | List all products |
| GET | `/product/delete_by_id/<id>` | Delete a product by ID |
| GET | `/product/addtocart/<id>` | Add a product to the cart |
| GET | `/product/viewcart/` | View all cart items |
| GET | `/product/removefromcart/<id>` | Remove item from cart |
| — | `/admin/` | Django admin panel |

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.10+
- MySQL 8.x
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/ShopNest.git
   cd ShopNest
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install django mysqlclient
   ```

4. **Configure the database**

   Create a MySQL database named `productdb`:
   ```sql
   CREATE DATABASE productdb;
   ```

   Update `ecomapp/settings.py` with your MySQL credentials:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'productdb',
           'USER': 'your_mysql_user',
           'PASSWORD': 'your_mysql_password',
           'HOST': 'localhost',
           'PORT': '3306',
       }
   }
   ```

5. **Apply migrations**
   ```bash
   cd ecomapp
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

   Visit `http://127.0.0.1:8000/product/viewallproducts/` in your browser.

---

## 🖥️ Screenshots

> _(Add screenshots of the product list page, add product form, and cart view here)_

---

## 🛠️ Planned Improvements

- [ ] User authentication (login/register)
- [ ] Product image upload support
- [ ] Order checkout and payment integration
- [ ] Search and filter functionality
- [ ] Pagination for product listing
- [ ] REST API with Django REST Framework

---

## 🤝 Contributing

Contributions are welcome! Please fork the repository, create a feature branch, and open a pull request.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 👤 Author

**Your Name**  
[GitHub](https://github.com/your-username) • [LinkedIn](https://linkedin.com/in/your-profile)
