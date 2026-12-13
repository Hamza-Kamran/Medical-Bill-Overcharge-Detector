
from data import get_dataset
from ingest import extract_items, process_items, apply_office_settings
from compare import compare_item_data
from pprint import pprint


DOCS = ["sample-detail-bill.pdf", "bill-sample-template.pdf"]

bill_lists = extract_items(DOCS, verbose=False)
print(bill_lists)

# process items together, lump apply office settings in process items
items = [process_items(bill) for bill in bill_lists]

data = get_dataset()

compared_items = []
for item_list in items: 
    for item in item_list: 
        compared_items.append(compare_item_data(item, data))


for item in compared_items: 
    print(item)


