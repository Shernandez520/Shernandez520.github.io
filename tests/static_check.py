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
    elif not urlsplit(value).scheme: assert (root/urlsplit(value).path).is_file(),value
for value in doc.xpath('//@aria-labelledby'):
  for ref in value.split(): assert ref in ids,ref
assert len(doc.xpath('//h1'))==1
assert not doc.xpath('//img[not(@alt)]')
assert len(doc.xpath('//article[contains(@class,"project-card")]'))==6
assert len(doc.xpath('//details'))==6
assert 'Associate of Arts' not in (root/'index.html').read_text()
assert len(doc.xpath('//section[@id="resume"]//a[@href="Sheila_Hernandez_Resume.pdf" and @download]'))==1
assert len(doc.xpath('//section[@id="overview"]//a[@href="Sheila_Hernandez_Resume.pdf" and @download]'))==1
assert len(doc.xpath('//section[@id="overview"]//nav[@class="hero-actions"]//a[@href="https://www.linkedin.com/in/sheila-aiworkflow/"]'))==1
assert len(doc.xpath('//section[@id="overview"]//nav[@class="hero-actions"]//a[@href="https://github.com/Shernandez520"]'))==1
for project_id in ('artcheck','finalizer','image-sorting','color-swap','four51','quest-fresenius'):
  card=doc.xpath(f'//article[@id="{project_id}"]')[0]
  assert card.xpath(f'.//a[@href="#{project_id}" and @class="project-permalink"]')
  assert card.xpath('.//details')
assert len(doc.xpath('//section[@id="overview"]//a[contains(concat(" ",normalize-space(@class)," ")," contact-button ") and @href="https://www.linkedin.com/in/sheila-aiworkflow/"]'))==1
hero_actions=doc.xpath('//section[@id="overview"]//nav[@class="hero-actions"]/a')
assert len(hero_actions)==5
assert [a.get('href') for a in hero_actions]==['#projects','Sheila_Hernandez_Resume.pdf','https://www.linkedin.com/in/sheila-aiworkflow/','https://github.com/Shernandez520','mailto:hire.sheilahernandez@gmail.com']
assert all('button' in a.get('class','').split() for a in hero_actions)
assert ['primary' in a.get('class','').split() for a in hero_actions]==[True,False,False,False,False]
assert [a.get('href') for a in doc.xpath('//a[starts-with(@href,"mailto:")]')]==['mailto:hire.sheilahernandez@gmail.com']*2
assert len(doc.xpath('//section[@id="connect"]//a[@href="mailto:hire.sheilahernandez@gmail.com"]'))==1
assert 'Independent project' in doc.xpath('//article[@id="artcheck"]')[0].text_content()
assert len(doc.xpath('//section[@id="resume"]//a[@href="#artcheck"]'))==1
assert len(doc.xpath('//aside//nav/a'))==7
assert 'Aurora · v5.6' in doc.xpath('//*[@class="version"]')[0].text_content()
assert 'email-button' in hero_actions[-1].get('class','').split()
assert '1→5' in doc.xpath('//article[contains(@class,"metric-impact")]')[0].text_content()
assert 'built and led the promotional-products production art team' in doc.xpath('//section[@id="releases"]')[0].text_content()
for retired in ('~800h', '150–200', 'multi-hour weekly', 'up to an hour manually now run in seconds', 'helped grow'):
  assert retired not in (root/'index.html').read_text(), retired
assert 'approximately 500 labor hours (not measured savings)' in doc.xpath('//article[@id="finalizer"]')[0].text_content()
assert '500' not in doc.xpath('//article[@id="image-sorting"]')[0].text_content()
assert 'one to five direct reports' in doc.xpath('//section[@id="releases"]')[0].text_content()
assert (root/'Sheila_Hernandez_Resume.pdf').read_bytes().startswith(b'%PDF-')
print('PASS HTML structure, IDs, fragment links, local assets, case studies, image alt and approved PDF download')
