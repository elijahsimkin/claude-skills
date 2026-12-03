from records import RECORDS
from paging import select_page
from response import format_result


def search_catalog(category='all', page_size=2, include='minimal'):
    """Return catalog records. category: all or active; page_size: 1 through 3;
    include: minimal or detail. Omission uses the defaults in the signature.
    """
    if category not in ('all', 'active') or include not in ('minimal', 'detail'):
        raise ValueError('unknown option')
    if type(page_size) is not int or not 1 <= page_size <= 3:
        raise ValueError('invalid page size')
    candidates = [record for record in RECORDS if category == 'all' or record['active']]
    page = select_page(candidates, page_size)
    return format_result(page, include)
