
from dataclasses import dataclass, field
from typing import Optional
from helper import (is_charge, is_similar, 
    get_closest_key, get_charge_key, parse_money,
    get_code_keys)
from data import get_dataset
import pandas as pd

from keys import QUANTITY_KEYS, DESCRIPTION_KEYS, CHARGE_KEYS, OFFICE_KEYS

# TODO: Item creation logic in this class
@dataclass
class Item:
    code: str | None = None
    charge: float | None = None
    qty: float = 1.0
    date: str | None = None
    description: str | None = None
    deduction: float | None = None
    is_office: bool | None = None
    problems: list[str] = field(default_factory=list)
    raw: dict[str, str] = field(default_factory=dict, repr=False)

    @classmethod
    def from_row(cls, row: dict[str, str]) -> "Item":
        item = cls(raw=row)

        cleaned_cells = {}
        for k, v in row.items(): 
            if isinstance(v, str) and v.strip(): 
                v = v.strip()
            elif isinstance(v, float): 
                v = str(v).strip()
            else: 
                continue
            cleaned_cells[k.strip().lower()] = v

        # CHARGE
        charge_key = get_charge_key(cleaned_cells)
        if charge_key:
            charge_text = cleaned_cells[charge_key]
            try:
                item.charge = parse_money(charge_text)
            except ValueError:
                item.problems.append(f"Could not parse charge {charge_text!r} with key: {charge_key}")
        else:
            item.problems.append("No charge key detected")

        # CODE
        code_keys = get_code_keys(cleaned_cells)
        if code_keys:
            item.code = cleaned_cells[code_keys[0]].upper()
            if len(code_keys) > 1:
                item.problems.append(f"Multiple code keys detected: {', '.join(code_keys)}. Using the first")
        else:
            item.problems.append("No code key detected")

        # QUANTITY
        qty_key, _ = get_closest_key(cleaned_cells, QUANTITY_KEYS)
        qty = cleaned_cells.get(qty_key) if qty_key else None
        if qty:
            try:
                item.qty = float(qty)
            except ValueError:
                item.problems.append(f"Qty {qty!r} is not a number. Assuming 1")
        else:
            item.problems.append("No quantity found. Assuming 1")

        # DESCRIPTION
        description_key, _ = get_closest_key(cleaned_cells, DESCRIPTION_KEYS)
        item.description = cleaned_cells.get(description_key) if description_key else None
        if item.description is None:
            item.problems.append("No description found")

        # DATE
        date_key, _ = get_closest_key(cleaned_cells, ["date"])
        item.date = cleaned_cells.get(date_key) if date_key else None
        if item.date is None:
            item.problems.append("No date detected")

        # OFFICE
        found_office = False
        for office_key in OFFICE_KEYS: 
            office_key = office_key.lower()
            for k, v in cleaned_cells.items(): 
                if (isinstance(k, str) and office_key in k.lower() or
                    isinstance(v, str) and office_key in v.lower()): 
                    found_office = True
                    break
            if found_office: 
                break

        item.is_office = found_office

        return item

    @classmethod
    def from_standard(cls, code: str, data: pd.DataFrame, office: bool) -> "Item | None":
        rows = data[data["hcpcs"] == code]
        if rows.empty:
            return None
        base = rows[rows["mod"].isna()]
        row = (base if not base.empty else rows).iloc[0]
        rvu = row["nonfac_total"] if office else row["fac_total"]   # nonfac = office
        return cls(code=code, description=row["description"], is_office=office,
                charge=float(rvu) * float(row["conv_factor"]))

    def __str__(self): 
        class_name = self.__class__.__name__

        # Filter out private/internal attributes starting with '_'
        attrs = [
            f"  {k}: {v!r}" 
            for k, v in vars(self).items() 
            if not k.startswith("_") 
            and k != "raw" 
            and v is not None
        ]
        return f"{class_name}:\n" + "\n".join(attrs)


    def get_is_office(self):
        return self.is_office

    def set_is_office(self): 
        self.is_office = True
    
    def get_raw(self): 
        return self.raw

 