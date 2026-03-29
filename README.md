# 🛒 My First Django Project - Shop

Welcome to the **Django Shop Project**! This is a dynamic, fully-functional web application built using Python and the Django framework. It serves as a comprehensive starting point for building digital storefronts and online e-commerce platforms.

---

## ✨ Features

- **Product Catalog:** A beautifully rendered list of available products.
- **Product Details:** Dedicated pages for individual products displaying full descriptions, pricing, and images.
- **Discount System:** Built-in models to handle discount percentages on products.
- **Admin Dashboard:** A secure, built-in Django back-office interface for product and inventory management.
- **SQLite Database:** A lightweight out-of-the-box database setup for easy development.
- **Mock Data Generator:** Includes a built-in Python script (`generate_data.py`) to easily populate the database with dummy products.

---

## 🛠️ Tech Stack

- **Backend:** Python 3, Django
- **Database:** SQLite3 (development)
- **Frontend:** HTML5, CSS (Django Templates)
- **Image Processing:** Pillow (for handling product image uploads)

---

## 📂 Project Structure

```text
my-first-project/
├── config/                 # Core Django project settings and routing
│   ├── settings.py         # Main configuration file
│   └── urls.py             # Global URL declarations
├── shop/                   # The main "Shop" application folder
│   ├── admin.py            # Admin dashboard configuration
│   ├── models.py           # Database models (Product, Category, etc.)
│   ├── views.py            # Application logic and request handling
│   └── templates/shop/     # HTML templates used in the web app
├── .vscode/                # VS Code workspace settings (Pylance/Pyright)
├── db.sqlite3              # The local development database
├── generate_data.py        # Helper script to populate mock initial data
├── manage.py               # Django's command-line utility
└── README.md               # This documentation file
```

---

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

Make sure you have the following installed on your system:
- **Python 3.8+**
- **Git**
- **VS Code** (recommended IDE)

### 1. Clone the repository

```bash
git clone https://github.com/pavaneeshsakthivel17-lang/my-first-project.git
cd my-first-project
```

### 2. Set Up a Virtual Environment

It is highly recommended to isolate the project dependencies using a virtual environment:

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

Install Django, Pillow, and all other required packages:
```bash
pip install django pillow
```

### 4. Database Setup & Migrations

Prepare your database schema by applying the Django migrations:
```bash
python manage.py migrate
```

### 5. Generate Test Data (Optional but Recommended)

You can automatically populate your new database with sample products by running the bundled generator script:
```bash
python generate_data.py
```

### 6. Create an Admin User

To access the backend administrator dashboard, create a superuser account:
```bash
python manage.py createsuperuser
```
*(You will be prompted to enter a username, email, and password).*

### 7. Run the Development Server

Finally, fire up the Django development server:
```bash
python manage.py runserver
```

Congratulations! 🎉 Your application is now running. 
- **View the Shop:** Open a web browser and go to [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **View the Admin Panel:** Go to [http://127.0.0.1:8000/admin](http://127.0.0.1:8000/admin) and log in with the superuser credentials you created.

---

## 💡 Future Enhancements

As the project grows, the following features could be implemented:
- [ ] User authentication (Login / Registration for customers)
- [ ] Shopping Cart and Checkout functionality
- [ ] Payment Gateway Integration (Stripe or PayPal)
- [ ] RESTful API endpoints using Django Rest Framework
- [ ] Search and Filtering capabilities for the product catalog

---

## 📝 License

This project is intended for educational purposes and serves as an introductory repository for mastering the Django Framework. Feel free to fork it, modify it, and make it your own!
