"""The Complete Workbook, one blank PDF: a new cover and a clickable contents page, then every chapter's blank PDF
(chapter cover dropped, resource pages dropped) in order, then the two resource pages once at the end.
Adds PDF bookmarks for every chapter and tool, and links from each contents line to its page.
Cover + contents: complete-front.html (head and cover styles copied from v3/web/print-blank.html), printed through the
tceb-workbook-web preview server (v3/web/complete -> this folder). Writes TCEB-Complete-Workbook-Blank.pdf here."""
import os, re, subprocess, fitz
HERE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.dirname(HERE)
SRC = [os.path.join(WB, 'v3/web/TCEB-Workbook-Chapter-1-Blank.pdf')] + [os.path.join(WB, f'ch{n}/TCEB-Workbook-Chapter-{n}-Blank.pdf') for n in range(2, 7)]
CH = [('1', 'The Operating System.', 'The Invisible Force Driving Your Business'),
      ('2', 'Decisions.', 'The Source Code Behind Every Result'),
      ('3', 'Systems.', 'Your Best Work, Repeated by Everyone'),
      ('4', 'Routines.', 'The Rhythm That Builds Unstoppable Momentum'),
      ('5', 'Environment.', 'The Culture That Makes Excellence Contagious'),
      ('6', 'Be the Exception.', 'From Ordinary to Legendary')]


def title_case(s):
    s = s.replace('\xa0', ' ').strip().rstrip('.')
    small = {'the', 'a', 'of', 'to', 'in', 'and', 'or'}
    w = s.lower().split()
    return ' '.join(x if (i and x in small) else (x[0].upper() + x[1:]) for i, x in enumerate(w)).replace('Leader’s', 'Leader’s').replace('60-day', '60-Day').replace('Second-time', 'Second-Time')


def tools(d):
    """(page index, number, name) for every tool opener page in one chapter PDF."""
    out = []
    for i, p in enumerate(d):
        t = [x for x in p.get_text().split('\n') if x.strip()]
        m = re.fullmatch(r'(\d\d)\1?', t[0].strip()) if t else None
        if m:
            name = []
            for x in t[1:]:
                if re.fullmatch(r'\d+', x.strip()):
                    continue
                name.append(x)
                if x.strip().endswith('.'):
                    break
            out.append((i, m.group(1), title_case(' '.join(name))))
        elif t and t[0].strip() == '31':
            out.append((i, '31', 'Where Your Advantage Begins'))
    return out


def front(rows):
    head = open(os.path.join(WB, 'v3/web/print-blank.html')).read()
    head = head[:head.index('</head>')]
    cover = re.search(r'<section class="pg cover">.*?</section>', open(os.path.join(WB, 'v3/web/print-blank.html')).read(), re.S).group(0)
    cover = cover.replace('<div class="wb">The Workbook</div>', '<div class="wb">The Complete Workbook</div>').replace('Chapter 1 &middot; The Operating System', 'Chapters 1 to 6 &middot; 15 tools')
    items = ''
    for n, name, sub, tl in rows:
        lab = 'Conclusion' if n == 'C' else f'Chapter {n}'
        tls = ''.join(f'<li><b>{num}</b>{tn}</li>' for num, tn in tl)
        ul = f'<ul class="ct">{tls}</ul>' if tls else ''
        items += (f'<div class="ci" data-n="{n}"><div class="cn">{"31" if n == "C" else n}</div><div class="cb"><p class="cl">{lab}</p>'
                  f'<h2 class="ch">{name}</h2><p class="cs">{sub}</p>{ul}</div></div>')
    css = '''<style>
.toc{padding-top:.7in}
.toc h1{font:600 44pt/.9 var(--display);text-transform:uppercase}
.toc .tsub{margin-top:8pt;font:400 10.5pt/1.45 var(--sans);color:var(--body);max-width:5.6in}
.toc .tsub b{color:#000}
.cl2{margin-top:16pt;border-top:2pt solid #000}
.ci{display:grid;grid-template-columns:.62in 1fr;gap:0 10pt;padding:9pt 0 8pt;border-bottom:.75pt solid #bbb}
.cn{font:600 34pt/.85 var(--display);color:#000}
.cl{font:600 7.5pt/1 var(--cond);letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.ch{margin-top:3pt;font:600 17pt/1 var(--display);text-transform:uppercase}
.cs{margin-top:2pt;font:400 9pt/1.3 var(--sans);color:var(--body)}
.ct{list-style:none;margin-top:5pt;display:flex;flex-wrap:wrap;gap:3pt 16pt}
.ct li{font:500 9pt/1.3 var(--sans);color:#000}
.ct b{font:600 9pt/1 var(--cond);letter-spacing:.06em;color:var(--mute);margin-right:5pt}
</style>'''
    return (head + css + '</head><body>' + cover +
            '<section class="pg toc"><h1>Contents.</h1>'
            '<p class="tsub">Every chapter and every tool in one place. <b>New here? Start with Tool 01, the Compounding Audit.</b> It takes about 20 minutes and tells you which chapter you need&nbsp;first.</p>'
            f'<div class="cl2">{items}</div>'
            '<div class="pf"><span>The Compound Effect In Business &middot; The Complete Workbook</span><span>TheCompoundEffect.com/Business</span></div></section></body></html>')


if __name__ == '__main__':
    docs = [fitz.open(f) for f in SRC]
    rows, toc_map = [], []
    for k, d in enumerate(docs):
        n, name, sub = CH[k]
        tl = tools(d)
        main = [(num, tn) for _, num, tn in tl if num != '31']
        rows.append((n, name, sub, main))
        conc = [x for x in tl if x[1] == '31']
        if conc:
            rows.append(('C', 'My Thirty-One Months.', 'Knowing is not installing. Pick the first upgrade, date it and sign it.', []))
        toc_map.append(tl)
    open(os.path.join(HERE, 'complete-front.html'), 'w').write(front(rows))
    raw = os.path.join(HERE, 'front-print.pdf')
    subprocess.run(['python3', os.path.join(WB, 'ch4/web/tools/pdf.py'), 'http://localhost:8971/complete/complete-front.html', raw], check=True, stdout=subprocess.DEVNULL)
    out = fitz.open(raw)
    assert len(out) == 2, len(out)
    toc = [[1, 'Cover', 1], [1, 'Contents', 2]]
    starts = {}
    for k, d in enumerate(docs):
        first = len(out)  # page index where this chapter's opener lands
        out.insert_pdf(d, from_page=1, to_page=len(d) - 3)
        n, name, sub = CH[k]
        starts[n] = first
        toc.append([1, f'Chapter {n} · {name.rstrip(".")}', first + 1])
        for i, num, tn in toc_map[k]:
            pg = first + i - 1
            if num == '31':
                starts['C'] = pg
                toc.append([1, 'Conclusion · My Thirty-One Months', pg + 1])
            else:
                toc.append([2, f'{num} · {tn}', pg + 1])
    res = len(out)
    out.insert_pdf(docs[-1], from_page=len(docs[-1]) - 2, to_page=len(docs[-1]) - 1)
    toc.append([1, 'More from Darren Hardy', res + 1])
    out.set_toc(toc)
    # contents lines link to their pages
    cp = out[1]
    for n, name, sub, tl in rows:
        hits = cp.search_for(name.upper().rstrip('.')) or cp.search_for(name.rstrip('.'))
        if not hits:
            print('no hit for', name); continue
        r = hits[0]
        box = fitz.Rect(cp.rect.x0 + 60, r.y0 - 22, cp.rect.x1 - 60, r.y1 + 44)
        cp.insert_link({'kind': fitz.LINK_GOTO, 'from': box, 'page': starts[n]})
    out.set_metadata({'title': 'The Compound Effect In Business · The Complete Workbook', 'author': 'Darren Hardy'})
    dst = os.path.join(HERE, 'TCEB-Complete-Workbook-Blank.pdf')
    out.save(dst, garbage=3, deflate=True)
    print('pages', len(out), '| bookmarks', len(toc), '| size', os.path.getsize(dst))
