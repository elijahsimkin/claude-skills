from records import RECORDS
from presentation import prepare_page, render


def search_catalog(category='all', include='minimal', page_size=2):
    """Return catalog records. category: all or active; include: minimal or detail;
    page_size: 1 through 3. Omission uses the defaults in the signature.
    """
    if category not in ('all', 'active') or include not in ('minimal', 'detail'):
        raise ValueError('unknown option')
    if not 1 <= page_size <= 3:
        raise ValueError('invalid page size')
    candidates = [r for r in RECORDS if category == 'all' or r['active']]
    page = prepare_page(candidates, include, page_size)
    return [render(record, include) for record in page]
