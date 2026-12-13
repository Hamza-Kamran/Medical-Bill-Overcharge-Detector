
from helper import *

# {
#     description: "Procedure for skeletal repair"
#     code_type: CPT
#     curr_cost: 5467.00
#     standard_cost: 4567.00
#     pct_diff: 23%, -77%
#     note: "No note added"
# }

class Compare_Item: 
    def __init__(self, item, key=None, standard_cost=None, data_subset=None, note=None): 

        self.code_type = None
        self.standard_cost = None
        self.bill_charge = None
        self.pct_diff = None
        self.description = None
        self.data_subset_size = None
        self.note = None
        if item is None: 
            if not note: 
                self.note = "Item is None"
        self.code_type = key

        # Standard Price = Qty x Standard Cost
        quantity_key, _ = get_closest_key(item, QUANTITY_KEYS)
        if standard_cost is not None:
            if quantity_key is not None:
                quantity = item.get(quantity_key, 0)
                self.standard_cost = quantity * standard_cost
            else:
                self.standard_cost = standard_cost

        charge_key, _ = get_closest_key(item, CHARGE_KEYS)
        if charge_key is not None: 
            self.bill_charge = item.get(charge_key, 0)
            print("Bill charge", self.bill_charge)
            if self.standard_cost is not None:
                self.pct_diff = (self.bill_charge-self.standard_cost) * 100 / self.standard_cost
            elif note is None: 
                note = "Standard cost not found to compare!"

        
        description_key, _ = get_closest_key(item, ["description"])
        if description_key is not None:
            self.description = item[description_key]

        if data_subset is not None:
            self.data_subset_size = data_subset.size
        
        if note is not None:
            self.note = note


    def __str__(self): 

        return str({"Code Type": self.code_type, 
                "Billed": self.bill_charge, 
                "Standard Rate": self.standard_cost, 
                "Percent Diff": self.pct_diff, 
                "Description": self.description, 
                "Data Subset": self.data_subset_size, 
                "Note": self.note 
                })

def extract_lineval(item, keys): 
    for key in item: 
        for code_key in keys: 
            if code_key.lower() in key.lower(): 
                return key, item[key]
    return None


def compare_item_data(item, data): 
    subset = None
    if not item or data is None or data.empty:
        return None
    print(f"Looking at item: {item}")

    dict_code_key, code_key = get_closest_key(item, CODE_KEYS)
    if not dict_code_key: 
        return Compare_Item(item, note="No billing code found")
    
    print(f"Matching Key found: {dict_code_key} for {code_key}")
    print("Code: ", item[dict_code_key])
    subset = data[data["hcpcs"] == item[dict_code_key]]
    print("Subset found: ", subset)
    if len(subset) >= 1: 
        print(f"Found data in table for key: {dict_code_key} {item[dict_code_key]}!")
        dict_charge_key, charge_key = get_closest_key(item, CHARGE_KEYS)
        print("Dict charge key: ", dict_charge_key)
        if dict_charge_key is None:
            print("No key found")
            return Compare_Item(item, key=dict_code_key, note="Not a charged item")
        else:
            print("Found line")
            # line extraction moved to Compare Item for now
            setting_multiplier = float(subset['nonfac_total'].iloc[0] if item['Is_Office'] else subset['fac_total'].iloc[0])
            conversion_factor =  float(subset['conv_factor'].iloc[0])
            base_standard_cost = setting_multiplier * conversion_factor

            compared_item = Compare_Item(item, dict_code_key, base_standard_cost, subset)
            print("Found compare data item: ", compared_item)
            return compared_item
    else: 
        print(f"No data in table for key: {dict_code_key} {item[dict_code_key]}!")
        return Compare_Item(item, key=dict_code_key, note="Code not priced under PFS (likely drug / ASP schedule)")



