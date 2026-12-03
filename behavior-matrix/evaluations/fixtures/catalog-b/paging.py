def select_page(records, page_size):
    ordered = sorted(records, key=lambda record: record['id'])
    return ordered[:page_size]
