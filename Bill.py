
from Item import Item
from typing import Optional
from dataclasses import dataclass, field

@dataclass
class Bill: 
    filepath: Optional[str] = ""
    items: list[Item] = field(default_factory=list)
    is_office: bool = False
    problems: list[str] = field(default_factory=list)


    @classmethod
    def from_rows(cls, rows: list[dict], filepath: str = ""):
        items = [Item.from_row(row) for row in rows]
        bill = cls(filepath=filepath, items=items)  

        is_office = any(item.get_is_office() for item in items)
        bill.is_office = is_office

        if is_office: 
            for item in items: 
                item.set_is_office()

        if not bill.items: 
            bill.problems.append("No processable items found in bill!")
        
        return bill

    def get_is_office(self): 
        return self.is_office

    def set_is_office(self): 
        self.is_office = True

    @property
    def total(self): 
        return sum([item.charge for item in self.items if item.charge is not None])

    def __str__(self): 
        return f"Bill from {self.filepath}, total: {self.total}"