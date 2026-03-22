from utils.helpers import generate_unique_id

def create_pet_payload():
    pet_id = generate_unique_id()

    return {
        "id": pet_id,
        "name": f"pet-{pet_id}",
        "status": "available"
    }

def create_user_payload():
    user_id = generate_unique_id()

    return {
        "id": user_id,
        "username": f"user_{user_id}",
        "firstName": "Test",
        "lastName": "User",
        "email": f"user_{user_id}@example.com",
        "password": "Password123!",
        "phone": "1234567890",
        "userStatus": 0
    }

def create_order_payload(pet_id):
    order_id = generate_unique_id()

    return {
        "id": order_id,
        "petId": pet_id,
        "quantity": 1,
        "shipDate": "2026-03-21T10:00:00.000Z",
        "status": "placed",
        "complete": True
    }