
import re

# returns True if key is present in words or any word is present in key
def is_similar(key, words):
    lkey = key.lower()
    words = [word.lower() for word in words if word is not None]
    for word in words: 
        if word in lkey or lkey in word: 
            return True, word
    
    return False, None

def get_closest_key(d, keywords): 
    for key in d: 
        for keyword in keywords: 
            if keyword.lower() in key.lower(): 
                return key, keyword
    
    return None, None


def is_numeric(string): 
    try: 
        float(string)
        return True
    except ValueError: 
        return False

    
# Returns a float
VALID_MONEY_CHARS = set("0123456789-+.")

def parse_money(string):
    if not isinstance(string, str):
        raise TypeError(f"Expected str, got {type(string).__name__}")

    if string.count(",") > 1 or string.count(".") > 1: 
        raise ValueError(f"Not a valid money representation: {string!r}")
    
    s = re.sub(r"\s+", "", string).replace("$", "").replace(",", "")

    if not s or not set(s) <= VALID_MONEY_CHARS:
        raise ValueError(f"Not a valid money representation: {string!r}")
    if not is_numeric(s):
        raise ValueError(f"Not a valid money representation: {string!r}")
    return float(s)


CODE_KEYS = ["CPT", "ProcedureCode", "HCPCS"]
CHARGE_KEYS = ["Cost", "Charge", "Amount"]
QUANTITY_KEYS = ["Quantity", "Qty"]
