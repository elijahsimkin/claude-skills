def format_result(page, include):
    return [format_record(record, include) for record in page]


def format_record(record, include):
    result = {'id': record['id']}
    if include == 'detail':
        result['profile'] = record['profile']
    return result
