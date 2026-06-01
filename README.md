# 🛒 Complete E-Commerce Store - Developed by Elias Zananiri

[![Django](https://img.shields.io/badge/Django-6.0-green)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple)](https://getbootstrap.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

## 📌 Project Overview

A **fully functional e-commerce web application** built with Django framework. This project includes product listings, shopping cart functionality, user authentication, order processing, and an admin panel for management.

## ✨ Features

### 🛍️ Customer Features
- ✅ **Product Listings** - Browse products with real images
- ✅ **Shopping Cart** - Add, remove, and update quantities
- ✅ **User Registration** - Create new accounts
- ✅ **User Login/Logout** - Secure authentication
- ✅ **Order Processing** - Checkout with shipping information
- ✅ **Order History** - View all past orders
- ✅ **Responsive Design** - Works on all devices

### 👑 Admin Features
- ✅ **Product Management** - Add, edit, delete products
- ✅ **Order Management** - View and update order status
- ✅ **User Management** - View registered users
- ✅ **Inventory Tracking** - Monitor stock levels

## 📸 Product Images Included

| Product | Image Type | Description |
|---------|-----------|-------------|
| 💻 **Laptop** | Real Photo | High-performance laptop computer |
| 📱 **Smartphone** | Real Photo | Latest smartphone with amazing features |
| 🐍 **Python Programming** | Real Photo | Learn Python programming from scratch |
| 🌿 **Django Framework** | Real Photo | Master Django web framework |

## 🛠️ Technology Stack

### Backend
- **Django 6.0.5** - Web framework
- **SQLite3** - Database (can be swapped for PostgreSQL)
- **Python 3.13** - Programming language

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling
- **Bootstrap 5** - Responsive design
- **JavaScript** - Interactive elements

### Additional Packages
- **django-crispy-forms** - Form styling
- **Pillow** - Image handling

## 🚀 Installation Guide

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git

### Step-by-Step Installation

```bash
# 1. Clone the repository
git clone https://github.com/eliaszananiri942-coder/CodeAlpha_Simple_E-commerce_Store_Task1.git
cd CodeAlpha_Simple_E-commerce_Store_Task1

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run migrations
python manage.py migrate

# 6. Create superuser (admin)
python manage.py createsuperuser

Username: admin
Password: admin123

# 7. Run the development server
python manage.py runserver
