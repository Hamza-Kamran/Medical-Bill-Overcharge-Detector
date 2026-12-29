import pymupdf 
from pprint import pprint
from bisect import bisect_right
from helper import *
from keys import *

# TODO: detect office vs facility -> find charges accordingly

VERBOSE = False

def flatten(lst): 
    if len(lst) == 0: 
        return lst
    final_lst = []
    if type(lst[0]) != list: 
        return lst
    else: 
        for sub_list in lst: 
            final_lst.extend(sub_list)
    return final_lst

def get_main_table(tables, verbose=False): 
    global VERBOSE   
    if verbose: 
        VERBOSE = verbose

    main_table = None
    key_table_words = ["Date", "Charge", "Description"]
    for table in tables: 
        words = table.extract()
        if VERBOSE: 
            print(words)
        table_words = flatten(words)
        matched = {keyword for keyword in key_table_words for word in table_words if word and keyword.lower() in word.lower()}
        if len(matched) == len(key_table_words): 
            main_table = table

    return main_table

def get_table_rows(table, page): 
    seen = set()
    col_xs = []

    # COLUMN BOUNDARIES - x
    for ind, (x0, y0, x1, y1) in enumerate(table.cells):
        if x0 in seen and x1 in seen: 
            continue
        if x0 not in seen: 
            seen.add(x0)
        if x1 not in seen: 
            seen.add(x1)
        
        col_xs.append((x0, x1))

    # Find all dates and their coordinates
    dates = []
    all_table_words = page.get_text("words", clip=table.bbox)
    col0_x0, col0_x1 = col_xs[0]
    for x0, y0, x1, y1, word, _, _, _ in all_table_words: 

        if col0_x0 <= x0 <= col0_x1 and word[0].isdigit(): 
            dates.append((word, y0))


    # Just extract the positions for date, and cols
    date_ys = sorted(y for _, y in dates)
    col_lefts = sorted(x0 for x0, _ in col_xs)

    # Iterate over all words and find correct rows and columns for words
    rows = [[[] for _ in col_lefts] for _ in (date_ys)]
    for x0, y0, x1, y1, word, _, _, _ in all_table_words: 
        if y0 < date_ys[0] - 2: 
            continue
        
        if word is None: 
            continue

        r = bisect_right(date_ys, y0 + 1)-1
        c = bisect_right(col_lefts, x0 + 1)-1

        rows[r][c].append(word)

    rows = [[" ".join(c) for c in r] for r in rows] 
    return rows



def extract_items(DOCS, verbose=False):
    doc_extracts = []
    for document in DOCS:
        line_items = []
        pydoc = pymupdf.open(document)
        for page in pydoc: 
            tabs = page.find_tables(strategy="lines")
            if VERBOSE and tabs: 
                print(f"{len(tabs.tables)} found on {page}")

            main_table = get_main_table(tabs, verbose=verbose)
            if main_table is None: 
                print(f"Doc: {document} -- No table found with required attributes!!")
                continue
            else: 
                if VERBOSE: 
                    print("Main table found with columns: ", main_table.header.names)
            # print(main_table.cells)


            EXCLUDE_COLUMNS = ["Credits"]
            col_names = main_table.header.names
            rows = get_table_rows(main_table, page)

            REMOVE_WORDS = set(["adjustment", "payment", "deductible"])
            for row in rows: 
                matches = {word for remove in REMOVE_WORDS for word in row if remove.lower() in word.lower()}
                if len(matches) >= 1: 
                    continue
                entry = {}
                for i in range(len(col_names)): 
                    attr = col_names[i]
                    val = row[i]
                    key = "".join(attr.replace(" ", "\n").split("\n"))
                    if attr.lower() in list(map(str.lower, EXCLUDE_COLUMNS)): 
                        continue
                    entry[key] = val

                line_items.append(entry)

            for entry in line_items: 
                if VERBOSE: 
                    pprint(entry)

        doc_extracts.append(line_items)
    
    return doc_extracts

# Add office / facility setting to item
# Convert dictionary items to <Item> class objects


# def process_items(items): 
#     processed_items = []
#     for item in items: 
#         processed_item = {}
#         processed_item['is_malformed'] = False
#         for key, val in item.items(): 
#             if isinstance(key, str): 
#                 key = key.lower()

#             is_charge, _ = is_similar(key, CHARGE_KEYS)
#             is_qty, _ = is_similar(key, QUANTITY_KEYS)

#             if (is_charge
#                 and isinstance(val, str) 
#                 and not is_money_like(val.strip())
#                 and not is_similar(key, PAID_KEYS)
#                 ): 

#                 processed_item[key] = val
#                 processed_item['is_malformed'] = True
#                 continue

#             if is_qty and is_numeric(val): 
#                 val = float(val)

#             if is_charge and isinstance(val, str) and is_money_like(val.strip()): 
#                 val = parse_money(val)

#             if val:
#                 processed_item[key.lower()] = val

#         processed_items.append(processed_item)
    
#     apply_office_settings(processed_items)
    
#     return processed_items


# def apply_office_settings(processed_items): 
#     # Check and set office setting
#     office_key = "office"
#     found_office = False
#     for item in processed_items: 
#         for key, val in item.items():
#             if isinstance(val, str) and office_key in val.lower(): 
#                 found_office = True
#                 break
#         if found_office: 
#             break

#     for item in processed_items: 
#         item["is_office"] = found_office

