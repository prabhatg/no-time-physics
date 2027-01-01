"""Preserve the public data attribution notice with the derived data."""
from urllib.request import urlopen
from html import unescape
import re
url='https://data.desi.lbl.gov/doc/acknowledgments/'
page=urlopen(url,timeout=20).read().decode()
notice=re.search(r'<blockquote[^>]*>(.*?)</blockquote>',page,flags=re.S).group(1)
body=' '.join(unescape(re.sub('<[^>]+>','',notice)).split())
assert 'DESI construction' in body and 'funding agencies' in body
print('NOTICE',body)
