# 🌾 AgriTrade – Digital Crop Trading Platform

AgriTrade is a **Django-based agricultural trading platform** designed to digitally connect **farmers, merchants, and administrators** on a single secure system.  
The platform enables farmers to list crops, merchants to place orders, and admins to manage approvals, users, complaints, and system activities efficiently.

---

## 📌 Project Overview

AgriTrade aims to modernize the agricultural supply chain by providing:
- Transparent crop listings
- Direct farmer–merchant interaction
- Secure order management
- Centralized administrative control

This project is ideal for **AgriTech solutions**, **academic projects**, and **real-world agricultural marketplaces**.

---

## 🚀 Key Features

### 👨‍🌾 Farmer Module
- Farmer registration & login
- Admin approval-based activation
- Add and manage crop products
- Upload crop details with quantity and price
- View merchant orders
- Track order status

### 🧑‍💼 Merchant Module
- Merchant registration & login
- Admin approval-based access
- Browse available crops
- Place crop orders
- View order history
- Submit complaints or queries

### 🛠️ Admin Module
- Secure admin dashboard
- Approve or reject farmers & merchants
- View all registered users
- Manage crop listings
- View and resolve complaints
- Monitor system activities

---

## 🧩 Modules / Apps Used

| App Name | Description |
|--------|------------|
| adminapp | Admin authentication, approvals, user & complaint management |
| farmerapp | Farmer registration, crop listing, order handling |
| merchantapp | Merchant registration, product browsing, ordering |
| Agritrade | Main Django project configuration |

---

## 🛠️ Technology Stack

**Backend:** Python, Django  
**Frontend:** HTML5, CSS3, JavaScript, Bootstrap  
**Database:** SQLite  
**Tools:** VS Code, Git, GitHub

---

## 📂 Project Structure

Agritrade/
├── adminapp/
├── farmerapp/
├── merchantapp/
├── Agritrade/
├── db.sqlite3
├── manage.py
└── README.md

---

## ⚙️ Installation & Setup

```bash
git clone https://github.com/shreydev07/AgriTrade-Farmer-Merchant-Crops-Management-System
.git
cd Agritrade
python -m venv venv
venv\Scripts\activate
pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## 👨‍💻 Developer

**Shreyansh Srivastava**  
Django Developer  

---

## 📄 License

This project is for educational and learning purposes.

---

⭐ Star the repo if you like it!
