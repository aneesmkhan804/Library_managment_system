from storage import load_json, save_json

USERS_FILE = "users.json"

def authenticate_user(username, password):
    users = load_json(USERS_FILE)
    
    if not users:
        admin_user = [{"username": "admin", "password": "123", "role": "admin"}]
        save_json(USERS_FILE, admin_user)
        users = admin_user

    for u in users:
        if u["username"] == username and u["password"] == password:
            return u
    return None