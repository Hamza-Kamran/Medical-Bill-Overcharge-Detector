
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

    
def parse_money(string):
    MONEY_PATTERN = "^[+-]?\$?(\d{1,3}(,\d{3})+|\d+)\.?(\d+)?$" 
    MONEY_RE = re.compile(MONEY_PATTERN)

    if not isinstance(string, str):
        raise TypeError(f"Expected str, got {type(string).__name__}")

    matches = re.compile(MONEY_RE).fullmatch(string)
    if not matches: 
        raise ValueError(f"Money {string} is not valid money representation")

    string = re.sub(r"\s+", "", string).replace("$", "").replace(",", "")
    return float(string)


CODE_KEYS = ["CPT", "ProcedureCode", "HCPCS"]
CHARGE_KEYS = ["Cost", "Charge", "Amount"]
QUANTITY_KEYS = ["Quantity", "Qty"]
