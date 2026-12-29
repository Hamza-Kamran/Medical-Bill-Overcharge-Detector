
import re
from keys import *

MONEY_PATTERN = r"^\$?[+-]?\$?(\d{1,3}(,\d{3})+|\d+)(\.\d+)?$" 
MONEY_RE = re.compile(MONEY_PATTERN)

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

def get_closest_keys(d, keywords): 
    closest_keys = []
    for key in d: 
        for keyword in keywords: 
            if keyword.lower() in key.lower(): 
                closest_keys.append(key)

    return closest_keys


def is_numeric(string): 
    try: 
        float(string)
        return True
    except ValueError: 
        return False

def is_charge(string): 
    if (is_similar(string, CHARGE_KEYS)[0]
        and not is_similar(string, PAID_KEYS)[0]): 
            return True
    return False

def get_charge_key(d): 
    for k, v in d.items(): 
        if is_charge(k.lower()): 
            return k
    return None

def get_code_keys(d): 
    closest_keys = get_closest_keys(d, CODE_KEYS)
    closest_valid_keys = []
    for key in closest_keys:
        val = d[key]
        if isinstance(val, str) and val.strip(): 
            closest_valid_keys.append(key)
        elif val is not None: 
            closest_valid_keys.append(key)
    return closest_valid_keys



def is_money_like(string):
    if MONEY_RE.search(string): 
        return True
    return False

    
def parse_money(string):

    if not isinstance(string, str):
        raise TypeError(f"Expected str, got {type(string).__name__}")

    string = re.sub(r"\s+", "", string).replace("$", "")
    matches = MONEY_RE.fullmatch(string)
    if not matches: 
        raise ValueError(f"Money {string} is not valid money representation")

    string = string.replace(",", "")

    return float(string)
