# Flask REST API – Task 4

This project is a simple REST API built using Flask to manage user data.

## Features
- GET /users → Fetch all users  
- POST /users → Add new user  
- PUT /users/<id> → Update user by ID  
- DELETE /users/<id> → Delete user by ID  

## How to Run
1. Install dependencies

pip install -r requirements.txt

2. Run the Flask app

python app.py

3. Test using Postman or Curl.

## Sample JSON for POST
```json
{
"id": 1,
"name": "Rushali"
}
