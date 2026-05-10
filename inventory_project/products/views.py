# products/views.py
# Create your views here.
# This file contains the view logic for the products app. It defines the API endpoint for retrieving product data.
# The ProductView class inherits from APIView and implements the GET method to fetch all products from the database, serialize them using the ProductSerializer, and return the serialized data as a response.  

from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework.parsers import JSONParser, FormParser, MultiPartParser
from rest_framework import status, permissions, authentication

# This decorator tells Django to ignore CSRF tokens for this class
@method_decorator(csrf_exempt, name='dispatch')
class ProductView(APIView):
    authentication_classes = [] # This line disables authentication for this view, allowing anyone to access it without needing to provide credentials. This is useful for testing purposes or when you want to allow public access to the API endpoint.    
    permission_classes = [permissions.AllowAny] # This line allows any user to access this view, regardless of their authentication status. It is used in conjunction with the authentication_classes setting to ensure that the view is accessible to all users.   
    parser_classes = [JSONParser, FormParser, MultiPartParser]

    # Task 1: Implement the GET method to retrieve all products from the database, serialize them, and return the serialized data as a response.    
    # Task 5: Filter products by price range using query parameters. The GET method should accept 'min_price' and 'max_price' as query parameters and return only the products that fall within the specified price range.
        # min_price = request.query_params.get('min_price')
        # max_price = request.query_params.get('max_price')
    def get(self, request, pk=None):

        if pk is not None:
            print(f"--- SUCCESS: URL routing works for ID {pk} ---")
            # --- Scenario: GET /products/1/ ---
            try:
                product = Product.objects.get(pk=pk)
                serializer = ProductSerializer(product) # many=False by default
                return Response(serializer.data)
            except Product.DoesNotExist:
                return Response({'error': 'Product not found'}, status=404)

        # Mapping our URL keys to Django lookups
        lookup_map = {
            'min_price': 'price__gte',
            'max_price': 'price__lte',
            'search': 'name__icontains',
            'category': 'category__iexact',
        }
        
        for param, lookup in lookup_map.items():
            value = request.query_params.get(param)
            if value:
                print(f"Applying filter: {lookup}={value}")
                try:
                    if 'price' in lookup:
                        value = float(value) # Convert price filters to float
                    products = Product.objects.filter(**{lookup: value})
                except ValueError:
                    return Response({"error": f"{param} must be a valid number"}, status=400)
            else:
                products = Product.objects.all() # Default to all products if no filters are applied

        
        """
        products = Product.objects.all() # This line is ORM query. Equivalent to "SELECT * FROM product;" in SQL. It retrieves all product records from the database and stores them in the 'products' variable.
        min_price = request.query_params.get('min_price')
        max_price = request.query_params.get('max_price')
        try:
            if min_price:
                products = products.filter(price__gte=float(min_price))
            if max_price:
                products = products.filter(price__lte=float(max_price))
        except ValueError:
            return Response({"error": "Price filters must be numbers"}, status=400)

        name_search = request.query_params.get('name')
        if name_search:
            # eg - products.filter(name__icontains='phone') (Matches "iPhone", "PHONE", "Telephone")
            products = products.filter(name__icontains=name_search) # Case-insensitive search. Most common for search bars.
        """

        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)
    
    # Task 2: Implement the POST method to create a new product in the database using the data provided in the request body. The method should validate the input data, save the new product to the database, and return the serialized data of the created product as a response.
    def post(self, request):
        print(request.content_type)
        print(request.body)
        print(request.data)

        data = request.data
        
        # 1. Check if the data is wrapped in the Browsable API's '_content' envelope
        if isinstance(data, dict) and '_content' in data:
            import json
            try:
                # Unpack the actual JSON string from the '_content' field
                data = json.loads(data['_content'])
            except (ValueError, TypeError):
                pass
        
        serializer = ProductSerializer(data=data) # request.data is a dictionary containing the data sent in the POST request. The ProductSerializer is initialized with this data to validate and serialize it.

        if serializer.is_valid(): # This line checks if the data provided in the request is valid according to the rules defined in the ProductSerializer. If the data is valid, it proceeds to save the new product to the database.
            serializer.save() # This line saves the new product to the database using the validated data from the serializer. It creates a new Product instance and populates it with the data from the request, then saves it to the database. Equivalent SQL: "INSERT INTO product (name, price, quantity) VALUES (...);"
            return Response(serializer.data, status=201) # Resource created successfully
        else:
            print(serializer.errors) # If the data is not valid, this line prints the validation errors to the console for debugging purposes. The serializer.errors attribute contains a dictionary of error messages that explain why the validation failed.
            return Response(serializer.errors, status=400)
        
    # Task 3: Implement the PUT method to update an existing product in the database using the data provided in the request body. The method should validate the input data, update the specified product in the database, and return the serialized data of the updated product as a response.
    def put(self, request, pk=None): # Added =None for safety
        print(f"--- Debugging PUT for ID: {pk} ---")
        if pk is None:
            return Response({"error": "Method PUT requires ID"}, status=400)
        
        try:
            product = Product.objects.get(pk=pk) # This line retrieves the product with the specified primary key (pk) from the database. If the product does not exist, it will raise a DoesNotExist exception.
        except Product.DoesNotExist:
            print("ERROR: Product not found in DB")
            return Response({'error': 'Product not found'}, status=404) # If the product is not found, this line returns a response with a 404 status code and an error message indicating that the product was not found.

        data = request.data
        # 1. Check if the data is wrapped in the Browsable API's '_content' envelope
        if isinstance(data, dict) and '_content' in data:
            import json
            try:
                # Unpack the actual JSON string from the '_content' field
                data = json.loads(data['_content'])
                print(f"UNPACKED DATA: {data}")
            except (ValueError, TypeError):
                pass
        
        # serializer = ProductSerializer(product, data=data) # This line initializes the ProductSerializer with the existing product instance and the new data from the request. It will validate the new data against the existing product's fields.

        # You MUST pass the 'product' object as the first argument.
        # This tells the serializer: "Update THIS row, don't make a new one."
        serializer = ProductSerializer(product, data=data, partial=True)
        
        if serializer.is_valid(): # This line checks if the new data provided in the request is valid according to the rules defined in the ProductSerializer. If the data is valid, it proceeds to update the existing product in the database.
            print("SUCCESS: Data is valid. Saving...")
            serializer.save() # This line saves the updated product to the database using the validated data from the serializer. It updates the existing Product instance with the new data from the request and saves it to the database. Equivalent SQL: "UPDATE product SET name = ..., price = ..., quantity = ... WHERE id = pk;"
            return Response(serializer.data) # Resource updated successfully
        else:
            print(f"VALIDATION FAILED: {serializer.errors}")
            return Response(serializer.errors, status=400)
        
    # Task 4: Implement the DELETE method to delete an existing product from the database. The method should delete the specified product and return a response indicating that the deletion was successful.
    def delete(self, request, pk=None):
        print(f"--- Debugging DELETE for ID: {pk} ---")
        if pk is None:
            return Response({"error": "Method DELETE requires ID"}, status=400)
        
        try:
            product = Product.objects.get(pk=pk) # This line retrieves the product with the specified primary key (pk) from the database. If the product does not exist, it will raise a DoesNotExist exception.
        except Product.DoesNotExist:
            print("ERROR: Product not found in DB")
            return Response({'error': 'Product not found'}, status=404) # If the product is not found, this line returns a response with a 404 status code and an error message indicating that the product was not found.

        product.delete() # This line deletes the specified product from the database. Equivalent SQL: "DELETE FROM product WHERE id = pk;"
        return Response(status=204) # No content to return, but deletion was successful
    