
from data import get_dataset
from ingest import extract_items
from compare import compare_item_to_standard, Compare
from pprint import pprint
import Item
from Bill import Bill


DOCS = ["sample-detail-bill.pdf", "bill-sample-template.pdf"]

# # [[bill 1 dicts], [bill 2 dicts]]
# # bill dict {column_name: column_value, ...}
bill_lists = extract_items([DOCS[0]], verbose=False)
# # print(bill_lists)

# bills = []
# for filepath, bill in zip(DOCS, bill_lists): 
#     bills.append(Bill.from_rows(bill, filepath))

# # print(bills)

# data = get_dataset()
# # for bill in bills: 
# #     print(f"Bill: {bill}")
# #     for item in bill.items: 
# #         print(compare_item_to_standard(item, data))

# for bill in bills: 
#     for item in bill.items: 
#         print(Compare.from_item(item))

bill = Bill.from_rows(bill_lists[0])
item = bill.items[0]
# print(item)
print(Compare.from_item(item))