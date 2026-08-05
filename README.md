# Django Product Management System

A full-stack **Django** web application for managing products. This project was developed as a lab assignment and demonstrates core Django concepts such as models, views, templates, forms, static files, media handling, and CRUD operations.

## 🚀 Features

- 📋 Display all products in a clean and responsive layout
- 🔍 Search products by name
- 🗂️ Filter products by category
- 📄 View detailed information for each product
- ➕ Add new products using Django forms
- 🖼️ Upload and display product images
- 🎨 Responsive user interface built with Bootstrap 5

## 🛠️ Technologies Used

- Python 3
- Django
- HTML5
- CSS3
- Bootstrap 5
- SQLite3

## 📁 Project Structure

```
project/
│── app/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── media/
├── project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repository.git
cd your-repository
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create a superuser (optional)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

## 📸 Screenshots

Add screenshots of your application here.

Example:

```
screenshots/
├── home.png
├── details.png
└── add-product.png
```

## 📂 Media Files

Product images are uploaded to the `media/` directory. Make sure your project is configured to serve media files during development.

## 📦 Requirements

Generate the requirements file using:

```bash
pip freeze > requirements.txt
```

Install dependencies with:

```bash
pip install -r requirements.txt
```

## 📚 Learning Objectives

This project demonstrates:

- Django Models
- Django Views
- URL Routing
- Django Templates
- Template Inheritance
- Forms
- File Uploads
- Static & Media Files
- Bootstrap Integration
- Search & Filtering

## 🤝 Contributing

Feel free to fork the repository and submit pull requests for improvements.

## 📄 License

This project is for educational purposes only.
