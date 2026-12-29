
import Item
from helper import *
from keys import *
import pandas as pd
from dataclasses import dataclass, field
from Item import Item

# {
#     description: "Procedure for skeletal repair"
#     code_type: CPT
#     curr_cost: 5467.00
#     standard_cost: 4567.00
#     pct_diff: 23%, -77%
#     note: "No note added"
# }

# "Item 1 is x% of Item 2 / unit"

@dataclass
class Compare: 
    ratio: float | None = None
    pct_diff: float | None = None
    amt_diff: float | None = None
    problems: list[str] = field(default_factory=list)
    item1: Item | None = None 
    item2: Item | None = None

    @classmethod
    def from_items(cls, item1: Item | None, item2: Item | None) -> "Compare": 

        comp = cls(item1 = item1, item2 = item2)
        problems = []

        if  item1 is None or item2 is None: 
            problems.append("Item(s) not given")
            comp.problems = problems
            return comp

        if item1.charge is None: 
            problems.append("Item 1 does not have a charge!")

        if item2.charge is None: 
            problems.append("Item 2 does not have a charge!")

        if problems: 
            comp.problems = problems
            return comp

        if item1.qty == 0: 
            problems.append("Item 1 quantity = 0;")
        if item2.qty == 0: 
            problems.append("Item2.quantity == 0;")

        comp.problems = problems
        if problems: 
            return comp

        item1_unitprice = item1.charge / item1.qty
        item2_unitprice = item2.charge / item2.qty

        comp.ratio = item1_unitprice / item2_unitprice
        comp.pct_diff = (item1_unitprice - item2_unitprice) / item2_unitprice * 100
        comp.amt_diff = item1_unitprice - item2_unitprice
        return comp

    # Assumes the second item is the standard for that CPT code
    @classmethod
    def from_item(cls, item, data): 
        standard = Item.from_standard(item.code, data, office=item.get_is_office())
        if standard is None: 
            return cls(item1=item, problems=[f"{item.code} is not found under PFS"])
        return cls.from_items(item, standard)

    def __str__(self) -> str: 
        if not self.item1 or not self.item2: 
            return "Item 1 or Item 2 does not exist"

        class_name = self.__class__.__name__

        attrs = [
            f"  {k} : {v!r}"
            for k, v in vars(self).items()
            if not k.startswith("_") and v is not None
        ]

        return f"{class_name}\n" + "\n".join(attrs)


        # return (f"Item 1 charge: {self.item1.charge:.2f} \
        # vs Item 2 charge: {self.item2.charge:.2f} is: \
        # {self.pct_diff:.2f}% \
        # with problems: {self.problems}")
