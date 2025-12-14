VALID_API_KEYS = {"test123", "demo456"}

def is_valid_api_key(x_api_key:str) -> bool:
    return x_api_key in VALID_API_KEYS