import time
from typing import Dict, List, Tuple

RATE_LIMIT = 5 # requests
WINDOW_SIZE = 60 #seconds

store: Dict[str, List[float]] = {}

def check_rate_limit(api_key:str) -> Tuple[bool, int, int]:
    """
    Returns:
    - allowed (bool)
    - used_requests (int)
    - reset_time_seconds (int)
    """
    now = time.time()
    window_start = now - WINDOW_SIZE

    requests = store.get(api_key, [])
    # Remove expired requests
    requests = [t for t in requests if t > window_start] 

    if len(requests) >= RATE_LIMIT:
        reset_time = int(requests[0] + WINDOW_SIZE - now)
        return False, len(requests), max(reset_time, 0)
    
    requests.append(now)
    store[api_key] = requests

    return True, len(requests), WINDOW_SIZE