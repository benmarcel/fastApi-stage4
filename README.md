Write the followind endpoints (use a postgresql database for it).

 

GET /products - Gets a paginated list of products

GET /products/{product_id} - Gets a product by ID

POST /products - Creates a new product

PUT /products/{product_id} - Updates a product

DELETE /products/{product_id} - Deletes a product

 

Each product should have the following properties:

1. Product ID (integer)

2. Product name (string)

3. Product description (string)

4 Product cost (float)

5. Product picture (an array of strings)

6. Created At (Date)

7. Updated At(Date)


note: i used uv package manager and the current fastapi syntax a bit different from what was tuaght in the class 