# UsedMachineIndia 

### A Django-Based Marketplace for Used Industrial Machinery

UsedMachineIndia is a web-based marketplace developed using **Python and Django**. The platform aims to connect buyers and sellers of used industrial machinery through an organized online marketplace.

It helps buyers explore available machinery and allows sellers to showcase their equipment with important details such as machine name, category, price, location, description, and images.

---

##  Project Overview

Buying and selling used industrial machinery can be challenging because buyers and sellers may have difficulty finding a suitable platform to connect.

UsedMachineIndia aims to simplify this process by providing a centralized platform where users can browse machinery listings and sellers can manage their listed equipment.

The project follows a modular Django architecture, with separate applications for different functionalities.

##  Project Objectives

- Develop an online marketplace for used industrial machinery.
- Provide an organized machinery listing system.
- Allow buyers to browse and search for machinery.
- Provide a seller dashboard for managing machinery listings.
- Support buyer enquiries and seller communication.
- Develop a user-friendly and responsive interface.
- Build a scalable application using Django.

## ✨ Key Features

### 1. Home Page
- Introduction to the UsedMachineIndia platform.
- Navigation to different website sections.
- Marketplace information.

### 2. Machinery Listings
- Display available industrial machinery.
- Show machine images and descriptions.
- Display category, price, and location.
- Search and category filtering.

### 3. Seller Dashboard
- Dashboard overview.
- Machinery listing information.
- Listing status display.
- Buyer enquiry overview.

### 4. Account Section
- Account landing page.
- Login and registration entry points planned.

### 5. Buyer Enquiries
- Planned functionality for buyers to express interest in machinery.
- Planned enquiry management for sellers.

### 6. Management Section
- Dedicated Django application for future administrative functionality.

> **Note:** Some features are currently represented by sample data or interface elements. Database-driven listing management, complete authentication, and end-to-end enquiry workflows are planned enhancements.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling and responsive layouts |
| JavaScript | Client-side interactions |
| SQLite | Development database |
| Git | Version control |
| GitHub | Source code hosting |
| VS Code | Development environment |

## 📂 Project Structure

```text
UsedMachineIndia/
│
├── UsedMachineIndia/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── core/
│   ├── migrations/
│   ├── templates/
│   │   └── core/
│   │       └── home.html
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   │   └── accounts/
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── machinery/
│   ├── migrations/
│   ├── templates/
│   │   └── machinery/
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── enquiries/
│   ├── migrations/
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── seller_profiles/
│   ├── migrations/
│   ├── templates/
│   │   └── seller_profiles/
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── management/
│   ├── migrations/
│   ├── views.py
│   ├── urls.py
│   └── models.py
│
├── templates/
│   └── base.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│
├── media/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

*This is the intended project structure. Adjust the tree to match the actual files in your repository.*

##  Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.x
- pip
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/UsedMachineIndia.git
```

### Step 2: Navigate to the Project Folder

```bash
cd UsedMachineIndia
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 7: Start the Development Server

```bash
python manage.py runserver
```

### Step 8: Open the Application

Visit the following URL in your browser:

```text
http://127.0.0.1:8000/
```

##  Testing

The following areas should be checked before release:

- Homepage loading.
- Machinery listing display.
- Machinery search and category filtering.
- Navigation between pages.
- Seller dashboard loading.
- Account page loading.
- Machinery image display.
- Responsive layout on mobile and desktop.
- Django system checks.

Testing results should be updated after executing the test cases.

##  Future Enhancements

- User registration and login authentication.
- Separate buyer, seller, and administrator roles.
- Database-driven machinery listings.
- Add, edit, and delete machinery functionality.
- Machinery image uploads.
- Buyer enquiry submission and tracking.
- Seller enquiry management.
- Advanced search and filtering.
- Improved responsive UI and animations.
- Deployment to a production hosting platform.

## User Roles

| Role | Responsibility |
|---|---|
| Buyer | Browse machinery and submit enquiries. |
| Seller | Showcase and manage machinery listings. |
| Admin | Manage platform users, listings, and activities. |

These roles describe the planned platform functionality; access control must be implemented and tested before they are considered operational.

##  Project Documentation

Refer to the project documentation PDF for the overview, architecture, modules, implementation status, and testing checklist.

##  Development

**Project Name:** UsedMachineIndia  
**Project Type:** Web Application  
**Framework:** Django  
**Language:** Python

---

⭐ If you find this project interesting, feel free to explore the repository and follow its development.
