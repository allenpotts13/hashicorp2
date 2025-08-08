import os
from dotenv import load_dotenv
import hvac

load_dotenv()


VAULT_PATH = os.getenv("VAULT_PATH")
USERNAME = os.getenv("VAULT_USER")
PASSWORD = os.getenv("VAULT_PASSWORD")
SECRET_PATH = os.getenv("VAULT_SECRET_PATH")
MOUNT_POINT = os.getenv("VAULT_MOUNT_POINT")



def get_vault_token_userpass(username, password):
    client = hvac.Client(url=VAULT_PATH)

    login_response = client.auth.userpass.login(
        username=username, 
        password=password
    )

    if client.is_authenticated():
        print("Authentication successful")
        return login_response["auth"]["client_token"]
    else:
        print("Authentication failed")
        return None

def get_my_secret(token):
    client = hvac.Client(url=VAULT_PATH)
    client.token = token

    secret_response = client.secrets.kv.v2.read_secret_version(path=SECRET_PATH, mount_point=MOUNT_POINT)
    if secret_response:
        return secret_response["data"]["data"]
    return None

if __name__ == "__main__":
    if USERNAME and PASSWORD:
        token = get_vault_token_userpass(USERNAME, PASSWORD)
        if token:
            print(f"Vault token: {token}")
            secret = get_my_secret(token)
            if secret:
                print(f"Secret data: {secret}")
            else:
                print("Failed to retrieve secret")
        else:
            print("Failed to obtain Vault token")
    else:
        print("Username and password must be provided")