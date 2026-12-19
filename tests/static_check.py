from pathlib import Path
from lxml import html
from urllib.parse import urlsplit
from collections import Counter
root=Path(__file__).resolve().parents[1]
doc=html.parse(str(root/'index.html'))
ids=Counter(doc.xpath('//@id'))
assert all(n==1 for n in ids.values()), 'Duplicate ID'
for node in doc.xpath('//*[@href or @src]'):
  for attr in ('href','src'):
    value=node.get(attr)
    if not value: continue
    if value.startswith('#'): assert value[1:] in ids, value
    elif not urlsplit(value).scheme: assert (root/value).is_file(),value
for value in doc.xpath('//@aria-labelledby'):
  for ref in value.split(): assert ref in ids,ref
assert len(doc.xpath('//h1'))==1
assert not doc.xpath('//img[not(@alt)]')
assert len(doc.xpath('//article[contains(@class,"project-card")]'))==6
assert len(doc.xpath('//details'))==6
assert 'Associate of Arts' not in (root/'index.html').read_text()
assert len(doc.xpath('//section[@id="resume"]//a[@href="Sheila_Hernandez_Resume.pdf" and @download]'))==1
assert len(doc.xpath('//section[@id="overview"]//a[@href="Sheila_Hernandez_Resume.pdf" and @download]'))==1
assert len(doc.xpath('//section[@id="overview"]//nav[@class="hero-socials"]//a[@href="https://www.linkedin.com/in/sheila-aiworkflow/"]'))==1
assert len(doc.xpath('//section[@id="overview"]//nav[@class="hero-socials"]//a[@href="https://github.com/Shernandez520"]'))==1
assert (root/'Sheila_Hernandez_Resume.pdf').read_bytes().startswith(b'%PDF-')
print('PASS HTML structure, IDs, fragment links, local assets, case studies, image alt and approved PDF download')
