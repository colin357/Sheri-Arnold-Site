#!/usr/bin/env python3
"""Builds every inner page, sitemap.xml, robots.txt and llms.txt.

index.html is edited by hand. Its header, footer, apply dialog, team bios and calculator
are reused here, so change them there and run:  python3 tools/build.py
Page copy lives in tools/content.py.
"""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import PAGES, SRC, HECM_NOTE
from team_faqs import TEAM_FAQS, SUPPORT, PROCESSORS, NO_PROCESSORS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.thewayhomegrp.com'
UPDATED = '2026-12-29'          # bump when copy or yearly figures change
UPDATED_TEXT = 'December 29, 2026'
ORG = SITE + '/#organization'
esc = lambda s: html.escape(s, quote=True)
strip = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))

src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
def between(a, b, s=src):
    i = s.index(a); return s[i:s.index(b, i) + len(b)]
def rooted(s):  # home-page links and assets, made to work from any folder
    s = s.replace('src="assets/', 'src="/assets/')
    return re.sub(r'href="#(?!main)([\w-]*)"', lambda m: 'href="/"' if m[1] == 'top' else f'href="/#{m[1]}"', s)

HEADER = rooted(between('<header', '</header>'))
FOOTER = rooted(between('<footer', '</footer>'))
APPLY = rooted(between('<dialog class="apply"', '</dialog>'))
CALC = between('<section class="calc"', '</section>')
FONTS = between('<link rel="preconnect" href="https://fonts.googleapis.com">', 'rel="stylesheet">')

# ---------- offices and people ----------
OFFICES = {
 'carlsbad-ca': dict(city='Carlsbad', st='CA', state='California', tag='carlsbad', street='2888 Loker Ave. E., Suite 206', zip='92010', county='San Diego County', limit='$1,143,100',
   intro='Our Carlsbad office is home base for The Way Home Group, led by co-founders Sheri Arnold and Chris Catania. We help buyers, homeowners and investors across San Diego County, from North County coastal cities to inland communities and military families near Camp Pendleton.',
   local=[('What should buyers in Carlsbad and San Diego County know?', 'Home prices here often push buyers near or past standard loan limits. In 2027, a one-unit loan is conforming up to $1,143,100 in San Diego County. Loans above $855,400 are called high-balance, and anything over the county limit is a [jumbo loan](/loans/jumbo/).\n\nMany local buyers are active duty or veterans. A [VA loan](/loans/va/) with full entitlement has no loan limit, which goes a long way in a high-cost county.'),
          ('Which loans are most useful here?', '- [Jumbo](/loans/jumbo/) and high-balance loans for coastal prices\n- [VA loans](/loans/va/) for Camp Pendleton and San Diego-area families\n- [FHA loans](/loans/fha/) and low down payment options for [first-time buyers](/first-time-home-buyers/)\n- [Reverse mortgages](/loans/reverse-mortgage/) for longtime owners with a lot of equity')]),
 'las-vegas-nv': dict(city='Las Vegas', st='NV', state='Nevada', tag='vegas', street='5512 South Fort Apache Road, Suite 120', zip='89148', county='Clark County', limit='$855,400',
   intro='Our Las Vegas office is in the southwest valley on South Fort Apache Road. Michael Rodriguez, Haley Wheat and Tommy Mangione help buyers and homeowners across Clark County, including people relocating from California.',
   local=[('What should buyers in Las Vegas know?', 'Clark County uses the 2027 baseline conforming limit of $855,400 for a one-unit home. Above that, you will need a [jumbo loan](/loans/jumbo/).\n\nMany communities have HOA dues, and some have special improvement district charges. Both count toward your monthly housing payment, so ask for the figures before you make an offer.'),
          ('Are you moving from California to Nevada?', 'We have offices in both states. Michael Rodriguez is licensed in Nevada and California, so one person can look at the sale of your current home and the purchase of the next one together.')]),
 'loudon-tn': dict(city='Loudon', st='TN', state='Tennessee', tag='tn', street='405 Mulberry St., Suite B', zip='37774', county='Loudon County', limit='$855,400',
   intro='Our Loudon office serves East Tennessee, southwest of Knoxville. Michela Griffin specializes in VA loans, relocation and reverse mortgages, and is licensed in 20 states.',
   local=[('What should buyers in Loudon County know?', 'The 2027 conforming limit is the $855,400 baseline for a one-unit home. That covers most purchases without a jumbo loan.\n\nSome addresses in East Tennessee may be in USDA-eligible areas, where qualifying buyers can purchase with no down payment. Read about [USDA loans](/loans/usda/) and ask us to check a specific address.'),
          ('Are you relocating or retiring to East Tennessee?', 'Buying before you sell, moving with a [VA loan](/loans/va/), or using equity from a home elsewhere all need planning. If you are 62 or older, a [reverse mortgage](/loans/reverse-mortgage/) can also be used to buy a home.')]),
 'mountlake-terrace-wa': dict(city='Mountlake Terrace', st='WA', state='Washington', tag='wa', street='5800 236th Street Southwest', zip='98043', county='Snohomish County', limit='$1,063,750',
   intro='Our Mountlake Terrace office serves Snohomish County and the greater Seattle area. Christy Austin is licensed in Washington and California.',
   local=[('What should buyers in Snohomish County know?', 'The 2027 conforming limit in Snohomish County is $1,063,750 for a one-unit home, well above the national baseline of $855,400. Loans above it are [jumbo](/loans/jumbo/).\n\nFor a duplex, triplex or fourplex the limits are higher, up to $2,045,700 for four units. See the full [2027 limits table](/guides/conforming-loan-limits-2027/).'),
          ('Are you moving between California and Washington?', 'Christy is licensed in both states, and several of our Carlsbad loan officers are licensed in Washington too.')]),
}
STATES = dict(re.findall(r'<option value="([A-Z]{2})">([^<]+)</option>', APPLY))
LOS = {}
for b in re.findall(r'<button type="button" class="ap-lo".*?</button>', src, re.S):
    d = {k: html.unescape(v) for k, v in re.findall(r'data-([\w-]+)="([^"]*)"', b)}
    d['key'] = re.search(r'team-(\w+)\.jpg', b)[1]
    d['nmls'] = re.search(r'NMLS #(\d+)', b)[1]
    d['states'] = d['states'].split()
    d['slug'] = d['name'].lower().replace(' ', '-')
    LOS[d['key']] = d
PEOPLE = []
for tags, key in re.findall(r'<li data-tags="([^"]*)">\s*<button type="button" class="face" data-bio="bio-(\w+)"', src):
    dlg = between(f'id="bio-{key}"', '</dialog>')
    role = strip(re.search(r'<p class="bio-role">(.*?)</p>', dlg, re.S)[1])
    paras = [p for c, p in re.findall(r'<p(?: class="([^"]*)")?>(.*?)</p>', dlg, re.S) if not c]
    tel = re.search(r'href="(tel:[^"]+)"[^>]*>([^<]+)', dlg); mail = re.search(r'href="mailto:([^"?]+)', dlg)
    PEOPLE.append(dict(key=key, tags=tags.split(), name=strip(re.search(r'<h3[^>]*>(.*?)</h3>', dlg, re.S)[1]), role=role.split(' · ')[0],
        nmls=(re.search(r'NMLS #(\d+)', role) or [0, ''])[1], bio=[p for p in paras if 'href=' not in p], tel=tel and tel[1], phone=tel and strip(tel[2]), email=mail and mail[1]))
BY = {p['key']: p for p in PEOPLE}
assert len(PEOPLE) == 23 and len(LOS) == 13
office_of = lambda p: next((s for s, o in OFFICES.items() if o['tag'] in p['tags']), None)

# ---------- tiny markdown ----------
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s)
def md(text):
    out = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = [l.strip() for l in block.split('\n')]
        # a block can be a paragraph followed directly by a list or table
        while lines:
            kind = lambda l: 'ul' if l.startswith('- ') else 'ol' if re.match(r'\d+\. ', l) else 'table' if l.startswith('|') else 'p'
            k = kind(lines[0]); n = 0
            while n < len(lines) and kind(lines[n]) == k: n += 1
            part, lines = lines[:n], lines[n:]
            if k == 'ul': out.append('<ul>' + ''.join(f'<li>{inline(l[2:])}</li>' for l in part) + '</ul>')
            elif k == 'ol': out.append('<ol>' + ''.join('<li>' + inline(re.sub(r'^\d+\. ', '', l)) + '</li>' for l in part) + '</ol>')
            elif k == 'p': out.append(f'<p>{inline(" ".join(part))}</p>')
            else:
                rows = [[c.strip() for c in l.strip('|').split('|')] for l in part]
                head = ''.join(f'<th scope="col">{inline(c)}</th>' if c else '<td></td>' for c in rows[0])
                body = ''.join('<tr>' + ''.join(f'<th scope="row">{inline(c)}</th>' if i == 0 else f'<td>{inline(c)}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows[1:])
                out.append(f'<div class="tbl" tabindex="0"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
    return '\n'.join(out)

# ---------- shared blocks ----------
URLS = []
def crumbs_for(url, name):
    parents = {'loans': ('Loan programs', '/loans/'), 'guides': ('Guides', '/guides/'), 'team': ('Team', '/team/'), 'locations': ('Locations', '/locations/')}
    parts = url.strip('/').split('/')
    c = [('Home', '/')]
    if len(parts) > 1: c.append(parents[parts[0]])
    return c + [(name, url)]
def lo_cards(keys, h='Talk to a loan officer'):
    items = ''.join(f'<li><a href="/team/{LOS[k]["slug"]}/"><img src="/assets/team-{k}.jpg" alt="" width="64" height="80" loading="lazy"><span><b>{esc(LOS[k]["name"])}</b>{esc(BY[k]["role"])}<br>NMLS #{LOS[k]["nmls"]}</span></a></li>' for k in keys)
    return f'<h2>{h}</h2><ul class="pg-los">{items}</ul>'
def faq_html(faq):
    return '<h2>Common questions</h2><div class="pg-faq">' + ''.join(f'<h3>{esc(q)}</h3><p>{inline(a)}</p>' for q, a in faq) + '</div>' if faq else ''
def faq_ld(faq): return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(inline(a))}} for q, a in faq]}
def links(urls): return '<ul class="pg-links">' + ''.join(f'<li><a href="{u}">{esc(n)}</a></li>' for u, n in urls) + '</ul>'
def btn(goal='', cls='btn btn-sun'):
    return f'<a class="{cls}" href="https://fairway.tidalwave.ai/signup/zpu7ry" target="_blank" rel="noopener" data-apply="{goal}">Apply now</a>'

def write(url, *, title, desc, h1, answer, main, name, side='', ld=(), goal='', cta=None, image='team-meeting.jpg', head_extra='', ptype='WebPage', index=True, updated=True, wide=False):
    canon, crumbs = SITE + url, crumbs_for(url, name)
    graph = [{'@type': ptype, '@id': canon + '#page', 'url': canon, 'name': title, 'headline': h1, 'description': desc, 'inLanguage': 'en-US', 'dateModified': UPDATED,
              'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': ORG}, 'image': f'{SITE}/assets/{image}'},
             {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(crumbs)]}, *ld]
    if ptype == 'Article': graph[0].update(author={'@id': ORG}, datePublished=UPDATED, mainEntityOfPage=canon)
    trail = ''.join(f'<li><a href="{u}">{esc(n)}</a></li>' if u != url else f'<li aria-current="page">{esc(n)}</li>' for n, u in crumbs)
    ld_json = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('</', '<\\/')
    head = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)} | The Way Home Group</title>
  <meta name="description" content="{esc(desc)}">
  {f'<link rel="canonical" href="{canon}">' if index else '<meta name="robots" content="noindex">'}
  <meta property="og:type" content="{'article' if ptype == 'Article' else 'website'}">
  <meta property="og:site_name" content="The Way Home Group">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{SITE}/assets/{image}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#0e0e0d">
  {FONTS}
  <link rel="stylesheet" href="/styles.css">
  <script type="application/ld+json">{ld_json}</script>
</head>
<body class="inner">

<a class="skip" href="#main">Skip to content</a>

{HEADER}

<main id="main">
  <section class="pg-head">
    <div class="wrap pg-head-in">
      <div>
        <nav aria-label="Breadcrumb"><ol class="crumbs">{trail}</ol></nav>
        <h1>{esc(h1)}</h1>
        <p class="pg-answer">{inline(answer)}</p>
        <div class="hero-actions">{cta if cta is not None else btn(goal) + ('' if url == '/team/' else '<a class="btn btn-ghost" href="/team/">Meet the team</a>')}</div>
      </div>
      {head_extra}
    </div>
  </section>
'''
    if main:
        aside = f'<aside class="pg-side">{side}</aside>' if side else ''
        stamp = f'<p class="pg-date">Last updated {UPDATED_TEXT}. General information, not financial, legal or tax advice. Rates, programs and guidelines change.</p>' if updated else ''
        main = main if wide else f'<div class="wrap pg-grid{"" if side else " solo"}"><article class="prose">{main}{stamp}</article>{aside}</div>'
    page = head + main + f'\n</main>\n\n{FOOTER}\n\n{APPLY}\n\n<script src="/script.js"></script>\n</body>\n</html>\n'
    out = os.path.join(ROOT, url.strip('/'), 'index.html') if index else os.path.join(ROOT, url.strip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
    if index: URLS.append((url, name, desc))

LOANS = [(u, p) for u, p in PAGES.items() if p['kind'] == 'loan']
GUIDES = [(u, p) for u, p in PAGES.items() if p['kind'] == 'guide']
TOPICS = [(u, p) for u, p in PAGES.items() if p['kind'] == 'topic']
ORGREF = {'@id': ORG}

# ---------- loan, topic and guide pages ----------
for url, p in PAGES.items():
    body = ''.join(f'<h2>{esc(h)}</h2>{md(t)}' for h, t in p['body'])
    body += faq_html(p['faq'])
    body += '<h2>Sources</h2><ul class="pg-src">' + ''.join(f'<li><a href="{SRC[s][1]}" target="_blank" rel="noopener">{esc(SRC[s][0])}</a></li>' for s in p['src'].split()) + '</ul>'
    if p.get('note'): body += f'<p class="pg-note">{esc(p["note"])}</p>'
    side = ''
    if p['facts']: side += '<h2>At a glance</h2><dl class="pg-facts">' + ''.join(f'<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in p['facts']) + '</dl>'
    side += lo_cards(p['los'].split())
    kin = {'loan': LOANS, 'guide': GUIDES, 'topic': TOPICS}[p['kind']]
    side += f'<h2>{ {"loan": "Other loan programs", "guide": "More guides", "topic": "Related"}[p["kind"]] }</h2>' + links([(u, q['name']) for u, q in kin if u != url] + ([('/guides/closing-costs/', 'Closing costs'), ('/mortgage-calculator/', 'Mortgage calculator')] if p['kind'] == 'topic' else []))
    ld = [faq_ld(p['faq'])]
    if p['kind'] == 'loan': ld.append({'@type': 'LoanOrCredit', '@id': SITE + url + '#loan', 'name': p['h1'], 'description': p['answer'], 'url': SITE + url, 'provider': ORGREF, 'loanType': p['name'], 'currency': 'USD'})
    write(url, title=p['title'], desc=p['desc'], h1=p['h1'], answer=p['answer'], main=body, name=p['name'], side=side, ld=ld, goal=p['goal'], ptype='WebPage' if p['kind'] == 'loan' else 'Article')

# ---------- hubs ----------
def rows(items): return '<ul class="pg-rows">' + ''.join(f'<li><a href="{u}"><b>{esc(n)}</b><span>{esc(d)}</span></a></li>' for u, n, d in items) + '</ul>'
write('/loans/', title='Mortgage Loan Programs Compared', name='Loan programs', h1='Mortgage loan programs',
  desc='Compare twelve mortgage options side by side: fixed, adjustable, VA, FHA, USDA, jumbo, renovation, construction, DSCR, bank statement and reverse loans, with down payments and who each one fits.',
  answer='The right mortgage depends on your down payment, credit, military service, the property and how long you plan to stay. Eligible veterans often start with VA, buyers with smaller savings with FHA or a 3% down conventional loan, and long-term owners with a 30-year fixed.',
  main='<h2>Which loan fits which situation?</h2>' + md('''| Loan | Minimum down payment | Often fits |
| [30-year fixed](/loans/30-year-fixed/) | 3% for eligible buyers | A stable, predictable budget |
| [15-year fixed](/loans/15-year-fixed/) | Varies by loan type | Paying off the home sooner |
| [Adjustable-rate](/loans/adjustable-rate/) | Varies by loan type | A known, shorter time frame |
| [VA](/loans/va/) | None for most | Veterans, service members, some spouses |
| [FHA](/loans/fha/) | 3.5% with a 580+ score | Smaller savings or lower credit |
| [USDA](/loans/usda/) | None | Eligible rural and suburban areas |
| [Jumbo](/loans/jumbo/) | Varies by lender | Loans above the county limit |
| [Renovation 203(k)](/loans/renovation-203k/) | 3.5% with a 580+ score | Buying a home that needs work |
| [One-time close construction](/loans/one-time-close-construction/) | Varies by loan type | Building a new home |
| [DSCR](/loans/dscr/) | Varies by program | Rental property investors |
| [Bank statement](/loans/bank-statement/) | Usually larger than a standard loan | Self-employed borrowers |
| [Reverse mortgage](/loans/reverse-mortgage/) | Not applicable | Homeowners 62 and older |''')
  + '<h2>Read about each program</h2>' + rows([(u, p['name'], p['desc']) for u, p in LOANS]) + '<h2>Start with your situation</h2>' + rows([(u, p['name'], p['desc']) for u, p in TOPICS]),
  side=lo_cards(['sheri', 'chris', 'michela']) + '<h2>Useful next steps</h2>' + links([('/mortgage-calculator/', 'Mortgage calculator'), ('/guides/mortgage-pre-approval-checklist/', 'Pre-approval checklist'), ('/faq/', 'Common questions')]),
  ptype='CollectionPage')
write('/guides/', title='Mortgage Guides in Plain English', name='Guides', h1='Mortgage guides',
  desc='Clear answers on pre-approval, closing costs, loan limits, VA funding fees, FHA vs. conventional and when to refinance, with official sources.',
  answer='Short, sourced answers to the questions buyers and homeowners ask us most. Each guide leads with the answer, then shows the numbers and links to the official source.',
  main=rows([(u, p['h1'], p['desc']) for u, p in GUIDES]) + '<h2>By situation</h2>' + rows([(u, p['h1'], p['desc']) for u, p in TOPICS]), ptype='CollectionPage',
  side=lo_cards(['sheri', 'aaron', 'michela'], 'Still have a question?'))

# ---------- team ----------
def person_ld(k, full=False):
    p = BY[k]; d = {'@type': 'Person', 'name': p['name'], 'jobTitle': p['role'], 'worksFor': ORGREF, 'image': f'{SITE}/assets/team-{k}.jpg'}
    if k in LOS:
        u = f'{SITE}/team/{LOS[k]["slug"]}/'; d.update({'@id': u + '#person', 'url': u})
        if full: d.update(telephone='+1-' + LOS[k]['phone'], email=LOS[k]['email'], identifier={'@type': 'PropertyValue', 'propertyID': 'NMLS', 'value': LOS[k]['nmls']},
            areaServed=[{'@type': 'State', 'name': STATES[s]} for s in LOS[k]['states'] if s != 'NY'],
            sameAs=[f'https://www.fairway.com/lo/{LOS[k]["fslug"]}-{LOS[k]["nmls"]}'] + (['https://www.linkedin.com/in/sheri-arnold-rates', 'https://www.facebook.com/SheriArnoldRates', 'https://www.instagram.com/SherBearArnold', 'https://twitter.com/SheriArnoldMtgs', 'https://www.experience.com/reviews/sheri-arnold'] if k == 'sheri' else []))
    return d
for k, l in LOS.items(): l['fslug'] = l['slug']
grid = '<ul class="crew">' + ''.join((lambda inner: f'<li>{inner}</li>')(
    (f'<a class="face" href="/team/{LOS[p["key"]]["slug"]}/">' if p['key'] in LOS else '<div class="face">')
    + f'<span class="face-photo"><img src="/assets/team-{p["key"]}.jpg" alt="{esc(p["name"])}" width="640" height="800" loading="lazy"></span><span class="face-name">{esc(p["name"])}</span><span class="face-role">{esc(p["role"])}</span>'
    + ('</a>' if p['key'] in LOS else f'</div><a class="face-tel" href="{p["tel"]}">{p["phone"]}</a>')) for p in PEOPLE) + '</ul>'
support = ''.join(f'<h3>{esc(BY[k]["name"])}, {esc(BY[k]["role"])}</h3>' + ''.join(f'<p>{x}</p>' for x in BY[k]['bio']) for k in ('amy', 'judy'))
write('/team/', title='Meet Our Mortgage Team: 23 People, Four Offices', name='Team', h1='Meet the team',
  desc='Meet the 23 people of The Way Home Group at Fairway Home Mortgage, with offices in Carlsbad, Las Vegas, Loudon and Mountlake Terrace.',
  answer='The Way Home Group is a 23-person mortgage team at Fairway Home Mortgage, led by co-founders Sheri Arnold and Chris Catania. Thirteen licensed loan officers work with processors and support staff across four offices in California, Nevada, Tennessee and Washington.',
  main=f'<div class="wrap pg-wide">{grid}<div class="prose"><h2>The people behind the file</h2>{support}</div></div>', wide=True, ptype='AboutPage',
  ld=[{'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': person_ld(k)} for i, k in enumerate(LOS)]}])

FOCUS = {  # only what the person's title, bio or signature already says
 'sheri': ('strategic mortgage planning for first-time buyers, investors, relocations and second homes', ['/first-time-home-buyers/', '/investment-property/', '/refinance/', '/loans/jumbo/']),
 'chris': ('home purchases, refinancing and investment property', ['/loans/30-year-fixed/', '/refinance/', '/investment-property/']),
 'aaron': ('affordable lending, including low down payment loans and assistance for first-time buyers', ['/first-time-home-buyers/', '/loans/fha/', '/guides/fha-vs-conventional-loan/']),
 'ashley': ('home purchases and refinancing', ['/loans/30-year-fixed/', '/refinance/']),
 'bonita': ('VA loans, home purchases, refinancing and investment property', ['/loans/va/', '/military/', '/refinance/']),
 'cathy': ('retirement mortgages, including reverse mortgages for homeowners 62 and older', ['/loans/reverse-mortgage/', '/refinance/']),
 'leonard': ('home purchases and refinancing', ['/loans/30-year-fixed/', '/loans/jumbo/', '/refinance/']),
 'raquel': ('home purchases and refinancing', ['/first-time-home-buyers/', '/refinance/']),
 'michael': ('home purchases and refinancing', ['/loans/30-year-fixed/', '/refinance/', '/investment-property/']),
 'haley': ('home purchases and refinancing', ['/first-time-home-buyers/', '/refinance/']),
 'tommy': ('home purchases and refinancing', ['/first-time-home-buyers/', '/refinance/']),
 'michela': ('VA loans, relocation and reverse mortgages', ['/loans/va/', '/military/', '/loans/reverse-mortgage/', '/loans/usda/']),
 'christy': ('home purchases and refinancing', ['/loans/jumbo/', '/refinance/']),
}
NAMES = {u: p['name'] for u, p in PAGES.items()}
def join(xs): return xs[0] if len(xs) == 1 else ' and '.join(xs) if len(xs) == 2 else ', '.join(xs[:-1]) + ' and ' + xs[-1]
def crew_card(k):  # loan officers link to their profile, support staff to their phone
    p = BY[k]; href, line = (f'/team/{LOS[k]["slug"]}/', f'NMLS #{LOS[k]["nmls"]}') if k in LOS else (p['tel'], (f'NMLS #{p["nmls"]} · ' if p['nmls'] else '') + p['phone'])
    return f'<li><a href="{href}"><img src="/assets/team-{k}.jpg" alt="" width="64" height="80" loading="lazy"><span><b>{esc(p["name"])}</b>{esc(p["role"])}<br>{line}</span></a></li>'
def crew_html(k, first):
    team, procs = SUPPORT.get(k, []), [] if k in NO_PROCESSORS else PROCESSORS
    if not team and not procs: return ''
    out = f'<h2>Who works with {first}</h2>'
    if team: out += '<ul class="pg-los">' + ''.join(map(crew_card, team)) + '</ul>'
    if procs: out += ('<h3>Processing</h3>' if team else '') + '<p>These are the people who move your file from application to closing.</p><ul class="pg-los">' + ''.join(map(crew_card, procs)) + '</ul>'
    return out
for k, l in LOS.items():
    p, o = BY[k], OFFICES[office_of(BY[k])]; first = l['name'].split()[0]; full = sorted(STATES[s] for s in l['states']); n = len(full)
    where = f'{n} states' if n > 4 else join(full)
    focus, urls = FOCUS[k]
    bio = [re.sub(r'\s*Licensed in 34 states, she', ' She', x) for x in p['bio']]   # the state list below is the current one
    faq = TEAM_FAQS[k] + [
           (f'What happens when I apply with {first}?', f'The Apply with {first} button opens your application on Fairway\'s secure site in a new tab. Have your photo ID, recent pay stubs, W-2s and bank statements nearby. See the [full checklist](/guides/mortgage-pre-approval-checklist/).'),
           (f'How can I verify {first}\'s license?', f'Search NMLS #{l["nmls"]} on [NMLS Consumer Access](https://www.nmlsconsumeraccess.org). You can look up Fairway there too, under company NMLS #2289.')]
    main = (f'<h2>About {first}</h2>' + ''.join(f'<p>{x}</p>' for x in bio) if bio else '')
    main += f'<h2>What {first} can help with</h2><p>{first} works with clients on {focus}.</p>' + links([(u, NAMES[u]) for u in urls])
    main += f'<h2>Where {first} is licensed</h2><ul class="pg-states">' + ''.join(f'<li>{s}</li>' for s in full) + '</ul>' + ('<p>Applications for New York properties are not accepted through this site.</p>' if 'NY' in l['states'] else '') + '<p>Buying somewhere else? <a href="/team/">Another loan officer on the team</a> may be licensed there.</p>' + crew_html(k, first) + faq_html(faq) + (f'<p class="pg-note">{HECM_NOTE}</p>' if '/loans/reverse-mortgage/' in urls else '')
    side = f'<h2>Contact {first}</h2><dl class="pg-facts"><div><dt>Phone</dt><dd><a href="tel:+1{l["phone"].replace("-", "")}">{l["phone"]}</a></dd></div><div><dt>Email</dt><dd><a href="mailto:{l["email"]}">{l["email"].replace("@", "<wbr>@")}</a></dd></div><div><dt>Office</dt><dd><a href="/locations/{office_of(p)}/">{o["street"]}, {o["city"]}, {o["st"]} {o["zip"]}</a></dd></div><div><dt>NMLS</dt><dd>#{l["nmls"]}</dd></div></dl>'
    side += lo_cards([x for x in LOS if x != k and x not in SUPPORT.get(k, []) and office_of(BY[x]) == office_of(p)][:3] or ['sheri', 'chris'], 'Also on the team')
    write(f'/team/{l["slug"]}/', title=f'{l["name"]}, Mortgage Loan Officer in {o["city"]}, {o["st"]}', name=l['name'], h1=l['name'],
      desc=f'{l["name"]}, {p["role"]} at Fairway Home Mortgage in {o["city"]}, {o["st"]}. NMLS #{l["nmls"]}. Licensed in {where}. Call {l["phone"]}.',
      answer=f'{l["name"]} (NMLS #{l["nmls"]}) is {"an" if p["role"][0] in "AEIOU" else "a"} {p["role"]} with The Way Home Group at Fairway Home Mortgage in {o["city"]}, {o["state"]}. {first} is licensed in {where} and helps clients with {focus}.',
      main=main, side=side, image=f'team-{k}.jpg', ptype='ProfilePage', ld=[person_ld(k, True), faq_ld(faq)],
      cta=f'<a class="btn btn-sun" href="{esc(l["url"])}" target="_blank" rel="noopener">Apply with {first}</a><a class="btn btn-ghost" href="tel:+1{l["phone"].replace("-", "")}">Call {l["phone"]}</a>',
      head_extra=f'<img class="pg-portrait" src="/assets/team-{k}.jpg" alt="{esc(l["name"])}" width="640" height="800">')

# ---------- locations ----------
def office_ld(slug):
    o = OFFICES[slug]; u = f'{SITE}/locations/{slug}/'
    d = {'@type': 'FinancialService', '@id': u + '#office', 'name': f'The Way Home Group at Fairway Home Mortgage, {o["city"]}', 'url': u, 'image': SITE + '/assets/team-meeting.jpg',
         'address': {'@type': 'PostalAddress', 'streetAddress': o['street'], 'addressLocality': o['city'], 'addressRegion': o['st'], 'postalCode': o['zip'], 'addressCountry': 'US'},
         'areaServed': {'@type': 'AdministrativeArea', 'name': f'{o["county"]}, {o["state"]}'}, 'parentOrganization': ORGREF}
    if slug == 'carlsbad-ca': d.update(openingHours='Mo-Fr 08:00-17:00')
    return d
for slug, o in OFFICES.items():
    staff = [k for k in LOS if office_of(BY[k]) == slug]
    faq = [(f'Where is The Way Home Group\'s {o["city"]} office?', f'{o["street"]}, {o["city"]}, {o["st"]} {o["zip"]}. Please contact a loan officer ahead of time for an appointment.'),
           (f'What is the 2027 conforming loan limit in {o["county"]}?', f'{o["limit"]} for a one-unit home, according to FHFA.'),
           (f'Who are the loan officers in {o["city"]}?', join([f'{LOS[k]["name"]} (NMLS #{LOS[k]["nmls"]})' for k in staff]) + '.')]
    main = ''.join(f'<h2>{esc(h)}</h2>{md(t)}' for h, t in o['local']) + lo_cards(staff, f'Loan officers in {o["city"]}') + faq_html(faq)
    q = re.sub(r'[ ,.]+', '+', f'{o["street"]} {o["city"]} {o["st"]} {o["zip"]}')
    side = f'<h2>Visit</h2><dl class="pg-facts"><div><dt>Address</dt><dd>{o["street"]}<br>{o["city"]}, {o["st"]} {o["zip"]}</dd></div>' + ('<div><dt>Hours</dt><dd>Mon to Fri, 8am to 5pm</dd></div>' if slug == 'carlsbad-ca' else '') + f'<div><dt>2027 loan limit</dt><dd>{o["limit"]}, one unit</dd></div></dl><a class="btn btn-dark" href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener">Get directions</a><h2>Other offices</h2>' + links([(f'/locations/{s}/', f'{x["city"]}, {x["st"]}') for s, x in OFFICES.items() if s != slug])
    write(f'/locations/{slug}/', title=f'Mortgage Lender in {o["city"]}, {o["st"]}', name=f'{o["city"]}, {o["st"]}', h1=f'Mortgage loans in {o["city"]}, {o["state"]}',
      desc=f'The Way Home Group at Fairway Home Mortgage in {o["city"]}, {o["st"]}: {len(staff)} local loan officer{"s" if len(staff) > 1 else ""}, purchase, refinance, VA, FHA and jumbo loans. 2027 limit: {o["limit"]}.',
      answer=o['intro'], main=main, side=side, ld=[office_ld(slug), faq_ld(faq)])
write('/locations/', title='Our Mortgage Offices in CA, NV, TN and WA', name='Locations', h1='Four offices, one team',
  desc='Visit The Way Home Group at Fairway Home Mortgage in Carlsbad, CA, Las Vegas, NV, Loudon, TN or Mountlake Terrace, WA.',
  answer='The Way Home Group has offices in Carlsbad, California; Las Vegas, Nevada; Loudon, Tennessee; and Mountlake Terrace, Washington. Our loan officers are licensed in many other states, so you do not need to live near an office to work with us.',
  main=rows([(f'/locations/{s}/', f'{o["city"]}, {o["st"]}', f'{o["street"]}, {o["city"]}, {o["st"]} {o["zip"]}') for s, o in OFFICES.items()]) + '<h2>Which loan officers are licensed where?</h2>'
    + md('| State | Licensed loan officers |\n' + '\n'.join(f'| {STATES[s]} | {", ".join(l["name"] for l in LOS.values() if s in l["states"])} |' for s in ('CA', 'NV', 'TN', 'WA', 'AZ', 'TX', 'FL', 'OR', 'CO', 'VA')))
    + '<p>Looking for another state? Choose Apply now and pick the state the home is in to see who is licensed there.</p>', ld=[office_ld(s) for s in OFFICES], ptype='CollectionPage', side=lo_cards(['sheri', 'michael', 'michela', 'christy']))

# ---------- FAQ and calculator ----------
GROUPS = [
 ('Working with us', [
  ('What is The Way Home Group?', 'The Way Home Group is a mortgage team at Fairway Home Mortgage, led by Sheri Arnold and Chris Catania. It has 23 people and offices in Carlsbad, Las Vegas, Loudon and Mountlake Terrace.'),
  ('Is The Way Home Group a lender or a broker?', 'We are a team within Fairway Independent Mortgage Corporation, a mortgage lender doing business as Fairway Home Mortgage, NMLS #2289.'),
  ('What states can you lend in?', 'Our loan officers are licensed in many states, and each one is licensed in different places. Choose Apply now and select a state to see who can help. We do not accept applications for New York properties through this site.'),
  ('When can I reach a loan officer?', 'The Carlsbad office is open Monday to Friday, 8am to 5pm. Loan officers are reachable by call or text after hours.'),
  ('What happens after closing?', 'We review your mortgage with you every year. We look at rates, equity and your goals, and tell you honestly if the best move is to do nothing.')]),
 ('Buying a home', [
  ('How much down payment do I need?', 'It can be nothing with a VA or USDA loan, 3% with some conventional loans, or 3.5% with FHA. See [first-time home buyers](/first-time-home-buyers/).'),
  ('What credit score do I need to buy a house?', 'It depends on the loan. FHA rules allow 3.5% down from a score of 580, although lenders can require more. Conventional loans usually need a higher score, and better scores get better pricing.'),
  ('How much are closing costs?', 'Typically 2% to 5% of the purchase price. See [what is included](/guides/closing-costs/).'),
  ('What documents do I need for pre-approval?', 'Photo ID, recent pay stubs, two years of W-2s and two months of bank statements for most employees. See the [full checklist](/guides/mortgage-pre-approval-checklist/).')]),
 ('VA loans', [
  ('Can I use a VA loan more than once?', 'Yes. The benefit is reusable, and in some cases you can have two VA loans at once. See [VA loans](/loans/va/).'),
  ('Who is exempt from the VA funding fee?', 'Veterans receiving VA disability compensation, some surviving spouses and certain active-duty members, including Purple Heart recipients. See the [full list](/guides/va-funding-fee/).')]),
 ('Refinancing and equity', [
  ('When is it worth refinancing?', 'When you will keep the loan past the break-even point: closing costs divided by monthly savings. See [when to refinance](/guides/when-to-refinance/).'),
  ('How old do I have to be for a reverse mortgage?', '62 for an FHA-insured HECM. You must live in the home and keep paying property taxes and insurance. See [reverse mortgages](/loans/reverse-mortgage/).'),
  ('What is the conforming loan limit for 2027?', '$855,400 for a one-unit home in most counties, and $1,143,100 in San Diego County. See [all 2027 limits](/guides/conforming-loan-limits-2027/).')]),
]
write('/faq/', title='Mortgage FAQ: Buying, VA Loans and Refinancing', name='FAQ', h1='Mortgage questions, answered',
  desc='Direct answers about down payments, credit scores, closing costs, VA loans, refinancing and working with The Way Home Group at Fairway Home Mortgage.',
  answer='Short answers to what people ask us most, with links to the detail. If yours is not here, contact [any loan officer on the team](/team/).',
  main=''.join(f'<h2>{g}</h2><div class="pg-faq">' + ''.join(f'<h3>{esc(q)}</h3><p>{inline(a)}</p>' for q, a in f) + '</div>' for g, f in GROUPS),
  side=lo_cards(['sheri', 'chris', 'michela']) + '<h2>Guides</h2>' + links([(u, p['name']) for u, p in GUIDES]), ptype='FAQPage',
  ld=())
# FAQPage is the page itself here, so attach its questions to the page node
fp = os.path.join(ROOT, 'faq/index.html'); s = open(fp, encoding='utf-8').read()
qa = json.dumps(faq_ld([x for _, f in GROUPS for x in f])['mainEntity'], ensure_ascii=False)
s = s.replace('"@type": "FAQPage", ', '"@type": "FAQPage", "mainEntity": ' + qa + ', ', 1); open(fp, 'w', encoding='utf-8').write(s)

calc_faq = [('What does a mortgage payment include?', 'Principal, interest, property taxes and homeowners insurance, often shortened to PITI. HOA dues and mortgage insurance can be added on top.'),
  ('Is this calculator a rate quote?', 'No. The rate is one you choose, for illustration only. Your actual rate depends on credit, down payment, loan type, property and the market that day.'),
  ('How do I lower my monthly payment?', 'Put more down, choose a longer term, improve your credit before applying, or compare the cost of discount points.')]
write('/mortgage-calculator/', title='Mortgage Calculator With Taxes and Insurance', name='Mortgage calculator', h1='Mortgage calculator',
  desc='Estimate a monthly mortgage payment with principal, interest, property tax and homeowners insurance. Compare 15- and 30-year terms in seconds.',
  answer='Move the sliders to estimate a monthly payment. The result includes principal, interest, property tax at 1.1% of the price a year, and $1,800 a year for homeowners insurance. It does not include HOA dues or mortgage insurance.',
  main=CALC + '<div class="wrap pg-grid solo"><article class="prose"><h2>How is a mortgage payment calculated?</h2>' + md('''Principal and interest come from a standard formula based on the loan amount, the monthly rate and the number of payments. Taxes and insurance are added on top, usually collected monthly and held in escrow.

- **Loan amount:** price minus down payment
- **Monthly rate:** annual rate divided by 12
- **Payments:** 360 for a 30-year loan, 180 for a 15-year loan

Property tax varies widely by state and county, and by neighborhood where special assessments apply. Ask for the real figure on any home you are serious about.''') + faq_html(calc_faq) + '<h2>Keep going</h2>' + links([('/loans/30-year-fixed/', '30-year fixed'), ('/loans/15-year-fixed/', '15-year fixed'), ('/guides/closing-costs/', 'Closing costs'), ('/guides/when-to-refinance/', 'When to refinance')]) + '</article></div>',
  wide=True, ld=[faq_ld(calc_faq), {'@type': 'WebApplication', 'name': 'Mortgage calculator', 'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Any', 'url': SITE + '/mortgage-calculator/', 'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'USD'}, 'publisher': ORGREF}])

write('/404.html', title='Page Not Found', name='Not found', h1='This page moved out.', desc='The page you are looking for is not here.', index=False,
  answer='The page you were looking for is not here. Try the [loan programs](/loans/), [meet the team](/team/), or go back to the [home page](/).', main='', updated=False)

# ---------- crawl files ----------
today = UPDATED
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>\n' for u in ['/'] + [u for u, _, _ in URLS]) + '</urlset>\n')
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'# Search engines and AI assistants are welcome\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
sect = lambda t, pre: f'\n## {t}\n\n' + ''.join(f'- [{n}]({SITE}{u}): {d}\n' for u, n, d in URLS if u.startswith(pre))
open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write('''# The Way Home Group at Fairway Home Mortgage

> A 23-person mortgage team led by Sheri Arnold (NMLS #311417) and Chris Catania (NMLS #971555), with offices in Carlsbad CA, Las Vegas NV, Loudon TN and Mountlake Terrace WA. Part of Fairway Independent Mortgage Corporation, NMLS #2289.
''' + sect('Loan programs', '/loans/') + '\n## Situations\n\n' + ''.join(f'- [{p["h1"]}]({SITE}{u}): {p["desc"]}\n' for u, p in TOPICS) + sect('Guides', '/guides/') + sect('Team', '/team/') + sect('Locations', '/locations/') + sect('FAQ', '/faq/') + sect('Tools', '/mortgage-calculator/'))
print(len(URLS) + 1, 'indexable pages')
