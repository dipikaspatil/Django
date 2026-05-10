# Django
 - Django is a Python web framework used to build secure and scalable web applications and REST APIs quickly.

# Product Inventory API

Because it teaches:

- Models
- ORM
- CRUD APIs
- Serializers
- URL routing
- Request flow

Exactly what interviews/assessments care about.

## What You Will Build

APIs like:

```
GET /products
POST /products
PUT /products/1
DELETE /products/1
```

```bash
python3 -m venv venv
source venv/bin/activate
pip install django djangorestframework # Install Django + DRF
django-admin startproject inventory_project # create project
cd inventory_project
python manage.py startapp products # create app, Project = whole backend, App = products module

# Open
settings.py # Register App
# add 
INSTALLED_APPS = [
    ...
    'rest_framework',
    'products',
]

# Create Model
# Open
products/models.py
# Create database table structure.
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    quantity = models.IntegerField()

    def __str__(self):
        return self.name

# Create Database Tables
# This creates SQLite database automatically.
python manage.py makemigrations
python manage.py migrate

"
(venv) niteshmishra@Mac inventory_project % python manage.py makemigrations
Migrations for 'products':
  products/migrations/0001_initial.py
    + Create model Product

(venv) niteshmishra@Mac inventory_project % python manage.py migrate
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, products, sessions
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  Applying admin.0001_initial... OK
  Applying admin.0002_logentry_remove_auto_add... OK
  Applying admin.0003_logentry_add_action_flag_choices... OK
  Applying contenttypes.0002_remove_content_type_name... OK
  Applying auth.0002_alter_permission_name_max_length... OK
  Applying auth.0003_alter_user_email_max_length... OK
  Applying auth.0004_alter_user_username_opts... OK
  Applying auth.0005_alter_user_last_login_null... OK
  Applying auth.0006_require_contenttypes_0002... OK
  Applying auth.0007_alter_validators_add_error_messages... OK
  Applying auth.0008_alter_user_username_max_length... OK
  Applying auth.0009_alter_user_last_name_max_length... OK
  Applying auth.0010_alter_group_name_max_length... OK
  Applying auth.0011_update_proxy_permissions... OK
  Applying auth.0012_alter_user_first_name_max_length... OK
  Applying products.0001_initial... OK
  Applying sessions.0001_initial... OK
"

# Create Serializer
# Create file
products/serializers.py

# Add
# This converts: Python object ↔ JSON
from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model = Product
        fields = "__all__"

# Create API View
# Open:
products/views.py

# Add:
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer

class ProductView(APIView):

    def get(self, request):

        products = Product.objects.all()

        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)

# Create URLs
# Create:
products/urls.py

# Add:
from django.urls import path
from .views import ProductView

urlpatterns = [
    path('products/', ProductView.as_view()),
]

# Connect Main URLs
# Open:
inventory_project/urls.py
# Update
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('products.urls')),
]

# Run Server
python manage.py runserver

# Output
"
(venv) niteshmishra@Mac inventory_project % python manage.py runserver
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
May 09, 2026 - 22:09:22
Django version 6.0.5, using settings 'inventory_project.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.0/howto/deployment/
"

# Need to add allowed host in setting.py
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

# Also open - http://127.0.0.1:8000/products/ as route for / is not created

# Output
"
Django REST framework
Product

GET 
json
api
OPTIONS
Product
GET /products/
HTTP 200 OK
Allow: GET, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

[]
"

URL matched
    ↓
ProductView executed
    ↓
Returned JSON response

# Next Step — Add Real Product Data
# Step 1 - Create Superuser
python manage.py createsuperuser

# Enter:
    # username : dipikaspatil
    # email: dipika.s.patil@gmail.com
    # password

# Step 2 - Register Product Model
# Open
products/admin.py
# Add
from django.contrib import admin
from .models import Product

admin.site.register(Product)

# Step 3 - Open Admin Panel
http://127.0.0.1:8000/admin/

# Login

# Step 4 — Add Products
# Add Sample Data 
| Name   | Price | Quantity |
| ------ | ----- | -------- |
| Laptop | 1200  | 5        |
| Mouse  | 25    | 20       |

# Step 5 — Update View
products/views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer

class ProductView(APIView):

    def get(self, request):

        products = Product.objects.all()

        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)

# Step 6 — Refresh Browser
# Open again
http://127.0.0.1:8000/products/

# Output
"Product
GET /products/
HTTP 200 OK
Allow: GET, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

[
    {
        "id": 1,
        "name": "Laptop",
        "price": 1200.0,
        "quantity": 5
    },
    {
        "id": 2,
        "name": "Mouse",
        "price": 25.0,
        "quantity": 20
    }
]
"

# VERY Important Learning
# Below line from views.py is is ORM query. Equivalent SQL: SELECT * FROM product;
Product.objects.all()

# Another Important Thing You Just Saw
# The page saying: Django REST framework. It comes from DRF Browsable API.

# Django REST Framework
# It’s extremely useful for debugging APIs during development.
```

# Best Practice Exercise For You

Implement these locally:

## Task 1

Return all products
```
GET /products
```

## Task 2

Create product
```
POST /products
```

Request:
```json
{
  "name": "Laptop",
  "price": 1000,
  "quantity": 5
}
```

## Task 3

Filter products

```
/products?min_price=100
```

## Task 4

Get single product
```
GET /products/1
```

## Task 5

Delete product
```
DELETE /products/1
```
If you can do these confidently, you can handle many assessment questions.

--------------------------------------------------------------------------------------------------

# Task 2 — Create Product

```bash
# Now we’ll implement:
POST /products

# This is your first “write to database” API.

# Frontend sends JSON:

{
  "name": "Laptop",
  "price": 1000,
  "quantity": 5
}

# Django should:

- read request data
- validate it
- create database row
- return created object

# Update views.py

# Test

# Error 
POST /products/
HTTP 403 Forbidden
Allow: GET, POST, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

{
    "detail": "CSRF Failed: CSRF token missing."
}

# Add in setting.py 
# settings.py

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.BasicAuthentication',
    ], 
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',
    ]
}

OR

REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
    'DEFAULT_AUTHENTICATION_CLASSES': [],
}

# Test again
{

        "name": "Desktop",
        "price": 1000.0,
        "quantity": 7
}

# Output


