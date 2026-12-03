def prepare_page(records, include, page_size):
    ordered = sorted(records, key=lambda record: record['id'])
    eligible = [record for record in ordered if include != 'detail' or record['profile'] is not None]
    return eligible[:page_size]


def render(record, include):
    result = {'id': record['id']}
    if include == 'detail':
        result['profile'] = record['profile']
    return result
