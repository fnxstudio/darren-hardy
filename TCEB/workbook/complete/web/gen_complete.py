"""The Complete Workbook selector page (/business/complete-workbook), built natively on the duplicated Chapter 1 page.
Writes: styles.json (create_style actions for every wbc- class), wfparts/*.html (native markup for data_whtml_builder),
head.html + foot.html (page code: noindex, hover/phone CSS that Webflow classes can't hold, status + resume script).
Design approved from complete/mock/index.html."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'wfparts'); os.makedirs(OUT, exist_ok=True)
GH = 'https://fnxstudio.github.io/darren-hardy/TCEB/workbook'
D = "'bebas-neue-pro','bebas-neue-pro-semiexpanded',Impact,'Arial Narrow',sans-serif"
C = "Inter, Arial, sans-serif"
I = "Inter, Arial, sans-serif"
INK, RED, MUTE = '#0B0B0D', '#e1132e', '#4a4f57'

S = {
 # opening
 'wbc-title': f'background-image:linear-gradient(#fff 0%, #f7f7f5 55%, #f3f3f1 100%);border-top-style:solid;border-top-width:1px;border-top-color:#d5d9de;padding-top:64px;padding-bottom:34px;text-align:center',
 'wbc-wrap': 'max-width:1180px;margin-left:auto;margin-right:auto;padding-left:32px;padding-right:32px',
 'wbc-orn': 'display:flex;align-items:center;justify-content:center;column-gap:14px;max-width:300px;margin-left:auto;margin-right:auto',
 'wbc-orn-l': f'flex-grow:1;flex-shrink:1;flex-basis:0%;height:4px;border-top-style:solid;border-top-width:1px;border-top-color:{INK};border-bottom-style:solid;border-bottom-width:1px;border-bottom-color:{INK}',
 'wbc-orn-d': f'width:8px;height:8px;background-color:{RED};transform:rotate(45deg)',
 'wbc-big-h': f'margin-top:22px;margin-bottom:0px;font-family:{D};font-size:76px;line-height:.9;font-weight:600;text-transform:uppercase;letter-spacing:.01em;color:{INK}',
 'wbc-lead': f'max-width:680px;margin-top:16px;margin-bottom:0px;margin-left:auto;margin-right:auto;font-family:{I};font-size:19px;line-height:1.55;color:{MUTE}',
 'wbc-lead-b': f'color:{INK};font-weight:600',
 'wbc-cta': 'margin-top:26px;display:flex;justify-content:center;align-items:center;column-gap:22px;row-gap:12px;flex-wrap:wrap',
 'wbc-go': f'display:inline-flex;column-gap:16px;align-items:center;padding-top:18px;padding-bottom:18px;padding-left:26px;padding-right:26px;background-color:{RED};color:#fff;text-decoration:none;font-family:{C};font-size:12px;line-height:1.1;font-weight:700;letter-spacing:.12em;text-transform:uppercase',
 'wbc-or': f'font-family:{I};font-size:15px;line-height:1.4;color:#6b7078',
 'wbc-resume': f'display:none;max-width:820px;margin-top:26px;margin-left:auto;margin-right:auto;align-items:center;column-gap:18px;row-gap:12px;flex-wrap:wrap;padding-top:14px;padding-bottom:14px;padding-left:22px;padding-right:14px;background-color:#fff;border-top-style:solid;border-top-width:1px;border-top-color:{INK};border-bottom-style:solid;border-bottom-width:1px;border-bottom-color:{INK};border-left-style:solid;border-left-width:1px;border-left-color:{INK};border-right-style:solid;border-right-width:1px;border-right-color:{INK};text-align:left',
 'wbc-resume-p': f'flex-grow:1;flex-shrink:1;flex-basis:0%;min-width:220px;margin-top:0px;margin-bottom:0px;font-family:{I};font-size:16px;line-height:1.35;color:{MUTE};white-space:nowrap',
 'wbc-resume-b': f'color:{INK};font-weight:600;white-space:nowrap',
 'wbc-resume-a': f'display:inline-flex;column-gap:12px;align-items:center;padding-top:14px;padding-bottom:14px;padding-left:20px;padding-right:20px;background-color:{INK};color:#fff;text-decoration:none;font-family:{C};font-size:12px;line-height:1.1;font-weight:700;letter-spacing:.12em;text-transform:uppercase',
 # cards
 'wbc-chs': 'padding-top:30px;padding-bottom:88px;background-color:#f3f3f1',
 'wbc-grid': 'display:grid;grid-template-columns:1fr 1fr 1fr;grid-column-gap:28px;grid-row-gap:28px',
 'wbc-card': f'position:relative;display:flex;flex-direction:column;min-height:360px;padding-top:30px;padding-bottom:24px;padding-left:28px;padding-right:28px;background-color:#fff;border-top-style:solid;border-top-width:5px;border-top-color:{INK};box-shadow:0 1px 0 0 #e4e1db, 0 10px 28px 0 rgba(11,11,13,.07);text-decoration:none;color:{INK}',
 'wbc-top': 'display:flex;justify-content:space-between;align-items:flex-start;column-gap:10px',
 'wbc-num': f'font-family:{D};font-size:64px;line-height:.8;font-weight:600;color:{RED}',
 'wbc-st': f'margin-top:4px;font-family:{I};font-size:13px;line-height:1;font-weight:500;color:#888;white-space:nowrap',
 'wbc-h3': f'margin-top:14px;margin-bottom:0px;font-family:{D};font-size:38px;line-height:.92;font-weight:600;text-transform:uppercase;color:{INK}',
 'wbc-s': f'margin-top:8px;margin-bottom:0px;font-family:{I};font-size:15px;line-height:1.45;color:#555',
 'wbc-tl': 'margin-top:20px;margin-bottom:0px;padding-left:0px;list-style-type:none',
 'wbc-li': f'display:flex;column-gap:12px;align-items:baseline;padding-top:9px;padding-bottom:9px;border-top-style:solid;border-top-width:1px;border-top-color:#ece9e3;font-family:{I};font-size:14.5px;line-height:1.3;font-weight:500',
 'wbc-li-n': f'min-width:22px;font-family:{D};font-size:15px;line-height:1;font-weight:600;font-style:normal;letter-spacing:.04em;color:{RED}',
 'wbc-foot': f'margin-top:auto;padding-top:22px;display:flex;justify-content:space-between;align-items:center;font-family:{C};font-size:11px;line-height:1.1;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:{INK}',
 'wbc-arw': f'display:grid;place-items:center;width:38px;height:38px;border-top-style:solid;border-top-width:1.5px;border-top-color:{INK};border-bottom-style:solid;border-bottom-width:1.5px;border-bottom-color:{INK};border-left-style:solid;border-left-width:1.5px;border-left-color:{INK};border-right-style:solid;border-right-width:1.5px;border-right-color:{INK};font-size:16px',
 'wbc-conc': f'grid-column-start:1;grid-column-end:-1;min-height:0px;display:grid;grid-template-columns:auto 1fr auto;align-items:center;grid-column-gap:36px;grid-row-gap:8px;padding-top:34px;padding-bottom:34px;padding-left:36px;padding-right:36px;border-top-color:{RED}',
 'wbc-cn': f'font-family:{D};font-size:96px;line-height:.8;font-weight:600;color:transparent',
 # print
 'wbc-print': 'padding-top:72px;padding-bottom:80px;background-color:#fff',
 'wbc-h2': f'margin-top:0px;margin-bottom:0px;font-family:{D};font-size:54px;line-height:.9;font-weight:600;text-transform:uppercase;color:{INK}',
 'wbc-d': f'max-width:640px;margin-top:14px;margin-bottom:0px;font-family:{I};font-size:18px;line-height:1.55;color:#555',
 'wbc-rgrid': 'margin-top:30px;display:grid;grid-template-columns:1.25fr 1fr;grid-column-gap:16px;grid-row-gap:16px',
 'wbc-big': f'display:flex;flex-direction:column;row-gap:12px;padding-top:28px;padding-bottom:28px;padding-left:28px;padding-right:28px;background-color:{INK};color:#fff',
 'wbc-big-h3': f'margin-top:0px;margin-bottom:0px;font-family:{D};font-size:34px;line-height:.95;font-weight:600;text-transform:uppercase;color:#fff',
 'wbc-big-p': f'margin-top:0px;margin-bottom:0px;font-family:{I};font-size:16px;line-height:1.5;color:#bbb',
 'wbc-big-a': f'align-self:flex-start;margin-top:8px;display:inline-flex;column-gap:14px;padding-top:16px;padding-bottom:16px;padding-left:22px;padding-right:22px;background-color:{RED};color:#fff;text-decoration:none;font-family:{C};font-size:12px;line-height:1.1;font-weight:700;letter-spacing:.12em;text-transform:uppercase',
 'wbc-ones': 'padding-top:22px;padding-bottom:22px;padding-left:24px;padding-right:24px;border-top-style:solid;border-top-width:1px;border-top-color:#dcdad6;border-bottom-style:solid;border-bottom-width:1px;border-bottom-color:#dcdad6;border-left-style:solid;border-left-width:1px;border-left-color:#dcdad6;border-right-style:solid;border-right-width:1px;border-right-color:#dcdad6',
 'wbc-ones-h': f'margin-top:0px;margin-bottom:8px;font-family:{D};font-size:30px;line-height:.95;font-weight:600;text-transform:uppercase;color:{INK}',
 'wbc-one': f'display:flex;align-items:center;column-gap:14px;padding-top:13px;padding-bottom:13px;border-bottom-style:solid;border-bottom-width:1px;border-bottom-color:#eee;text-decoration:none;color:{INK};font-family:{I};font-size:15px;line-height:1.3',
 'wbc-on': 'flex-grow:1;flex-shrink:1;flex-basis:0%;font-weight:500',
 'wbc-om': f'color:#999;font-family:{C};font-size:10.5px;line-height:1.6;font-weight:700;letter-spacing:.08em;text-transform:uppercase;white-space:nowrap',
 'wbc-dl': f'flex-grow:0;flex-shrink:0;display:grid;place-items:center;width:38px;height:38px;border-top-style:solid;border-top-width:1.5px;border-top-color:{INK};border-bottom-style:solid;border-bottom-width:1.5px;border-bottom-color:{INK};border-left-style:solid;border-left-width:1.5px;border-left-color:{INK};border-right-style:solid;border-right-width:1.5px;border-right-color:{INK};color:{INK}',
 # top bar additions
 'wbc-print-a': f'white-space:nowrap',
}


def props(css):
    out = []
    for p in css.split(';'):
        if not p.strip(): continue
        k, v = p.split(':', 1)
        out.append({'property_name': k.strip(), 'property_value': v.strip()})
    return out


json.dump([{'create_style': {'name': k, 'properties': props(v)}} for k, v in S.items()], open(os.path.join(HERE, 'styles.json'), 'w'), indent=0)

CH = [('1', 'The Operating System.', 'The Invisible Force Driving Your Business', [('01', 'The Compounding Audit'), ('02', 'The Default Settings Check')]),
      ('2', 'Decisions.', 'The Source Code Behind Every Result', [('03', 'The Multiplier Test'), ('04', 'The Leader&rsquo;s Ledger'), ('05', 'The One Number Worksheet')]),
      ('3', 'Systems.', 'Your Best Work, Repeated by Everyone', [('06', 'The Master Dashboard'), ('07', 'The Role Scorecard'), ('08', 'The Role Dashboard'), ('09', 'The Success Vitals Scorecard'), ('10', 'The Second-Time Rule Capture Card')]),
      ('4', 'Routines.', 'The Rhythm That Builds Unstoppable&nbsp;Momentum', [('11', 'The Sacred Focus Sheet'), ('12', 'The Routine Builder Card')]),
      ('5', 'Environment.', 'The Culture That Makes Excellence&nbsp;Contagious', [('13', 'The Environment Audit'), ('14', 'The 60-Day Reset')]),
      ('6', 'Be the Exception.', 'From Ordinary to Legendary', [('15', 'The Exception Audit')])]


def url(n, h=''):
    return f'/business/workbook-ch{n}?from=complete{h}'


NAV = ''.join(f'<a class="wb-a" href="{url(n)}" title="Chapter {n}"><i class="wb-i">{n}</i><span class="wb3-nt">{lab}</span></a>'
              for n, lab in [('1', 'Operating'), ('2', 'Decisions'), ('3', 'Systems'), ('4', 'Routines'), ('5', 'Environment'), ('6', 'Exception')])
NAV += f'<a class="wb-a" href="{url(6, "#t31")}" title="My Thirty-One Months"><i class="wb-i">31</i><span class="wb3-nt">Months</span></a>'

TITLE = ('<section class="wbc-title" id="ch"><div class="wbc-wrap">'
         '<div class="wbc-orn" aria-hidden="true"><div class="wbc-orn-l"></div><div class="wbc-orn-d"></div><div class="wbc-orn-l"></div></div>'
         '<h2 class="wbc-big-h">Resources for every&nbsp;chapter.</h2>'
         '<p class="wbc-lead">Tool 01, the Compounding Audit, shows you where your business is quietly compounding against you. <b class="wbc-lead-b">It also tells you which chapter to open&nbsp;next.</b></p>'
         f'<div class="wbc-cta"><a class="wbc-go" href="{url(1, "#t01")}">Start the Compounding Audit<span>&rarr;</span></a><span class="wbc-or">Or open any chapter&nbsp;below.</span></div>'
         '<div class="wbc-resume" id="resume"><p class="wbc-resume-p">Welcome back. <b class="wbc-resume-b">Last working in <span id="lastCh">Chapter&nbsp;1</span>.</b></p>'
         f'<a class="wbc-resume-a" id="resumeA" href="{url(1)}">Pick up where you left off<span>&rarr;</span></a></div>'
         '</div></section>')


def card(n, name, sub, tl):
    lis = ''.join(f'<li class="wbc-li"><i class="wbc-li-n">{x}</i>{t}</li>' for x, t in tl)
    return (f'<a class="wbc-card" href="{url(n)}" data-ch="ch{n}"><div class="wbc-top"><span class="wbc-num">{n}</span><span class="wbc-st" data-st="ch{n}">Not started</span></div>'
            f'<h3 class="wbc-h3">{name}</h3><p class="wbc-s">{sub}</p><ul class="wbc-tl">{lis}</ul>'
            f'<div class="wbc-foot"><span data-go="ch{n}">Open chapter {n}</span><span class="wbc-arw">&rarr;</span></div></a>')


CARDS = ''.join(card(*c) for c in CH)
CONC = (f'<a class="wbc-card wbc-conc" href="{url(6, "#t31")}"><span class="wbc-cn">31</span>'
        '<div><h3 class="wbc-h3">My Thirty-One Months.</h3><p class="wbc-s">The Conclusion. Knowing is not installing. Pick the first upgrade, date it and sign&nbsp;it.</p></div>'
        '<div class="wbc-foot"><span>Open the Conclusion</span><span class="wbc-arw">&rarr;</span></div></a>')
GRID_OPEN = '<section class="wbc-chs"><div class="wbc-wrap"><div class="wbc-grid" id="grid"></div></div></section>'

ONES = [('ch2/TCEB-Leaders-Ledger.pdf', 'The Leader&rsquo;s Ledger', 'Ch 2 &middot; 7 days'),
        ('ch3/TCEB-Frank-Test.pdf', 'The Frank Test', 'Ch 3 &middot; 7 days'),
        ('ch4/TCEB-Sacred-Focus-Sheet.pdf', 'The Sacred Focus Sheet', 'Ch 4 &middot; every Sunday'),
        ('ch4/TCEB-Never-Skip-A-Sunday.pdf', 'Never Skip A Sunday', 'Ch 4 &middot; one year'),
        ('ch5/TCEB-Weekly-Check.pdf', 'The Weekly Check', 'Ch 5 &middot; 60 days')]
DL = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="square"><path d="M16 5v15M9.5 13.5 16 20l6.5-6.5M7 26h18"/></svg>'
PRINT = ('<section class="wbc-print" id="print"><div class="wbc-wrap"><h2 class="wbc-h2">Everything to print.</h2>'
         '<p class="wbc-d">Every page in one file, or just the one&#8209;sheets that live on a desk all&nbsp;week.</p><div class="wbc-rgrid">'
         '<div class="wbc-big"><h3 class="wbc-big-h3">The complete workbook.</h3><p class="wbc-big-p">All six chapters, all 15 tools and My Thirty-One Months in one PDF. A linked contents page takes you straight to any chapter. 58&nbsp;pages.</p>'
         f'<a class="wbc-big-a" target="_blank" rel="noopener noreferrer" href="{GH}/complete/TCEB-Complete-Workbook-Blank.pdf">Download the complete workbook<span>&rarr;</span></a></div>'
         '<div class="wbc-ones"><h3 class="wbc-ones-h">The one&#8209;sheets.</h3>'
         + ''.join(f'<a class="wbc-one" target="_blank" rel="noopener noreferrer" href="{GH}/{f}"><span class="wbc-on">{t}</span><span class="wbc-om">{m}</span><span class="wbc-dl" aria-hidden="true">{DL}</span></a>' for f, t, m in ONES)
         + '</div></div></div></section>')

for k, v in {'nav': NAV, 'title': TITLE, 'grid': GRID_OPEN, 'conc': CONC, 'print': PRINT}.items():
    open(os.path.join(OUT, f'{k}.html'), 'w').write(v)
for i, c in enumerate(CH, 1):
    open(os.path.join(OUT, f'card{i}.html'), 'w').write(card(*c))

# page code
HEAD = '''<!-- Complete Workbook: hidden from search -->
<meta name="robots" content="noindex, nofollow">
<!-- Complete Workbook: hover states, text balance, the outlined 31, the download icon and phone sizes (things Webflow classes can't hold) -->
<style>
.wbc-big-h,.wbc-lead,.wbc-s,.wbc-d{text-wrap:balance}
.wbc-card{transition:transform .25s,box-shadow .25s}
.wbc-card:hover{transform:translateY(-4px);box-shadow:0 1px 0 #e4e1db,0 22px 40px rgba(11,11,13,.12)}
.wbc-arw,.wbc-dl{transition:background-color .2s,color .2s,border-color .2s}
.wbc-card:hover .wbc-arw,.wbc-one:hover .wbc-dl{background-color:#e1132e;border-color:#e1132e;color:#fff}
.wbc-go:hover,.wbc-big-a:hover{background-color:#e1132e;filter:brightness(1.06)}
.wbc-cn{-webkit-text-stroke:1.5px #e1132e}
.wbc-resume.is-on{display:flex}
.wbc-st.is-prog{color:#0B0B0D}
.wbc-st.is-prog:before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:#e1132e;margin-right:6px;vertical-align:1px}
.wbc-one:last-child{border-bottom:0}
@media (max-width:991px){.wbc-grid{grid-template-columns:1fr 1fr}.wbc-rgrid{grid-template-columns:1fr}}
@media (max-width:640px){.wbc-wrap{padding-left:18px;padding-right:18px}.wbc-title{padding-top:48px;padding-bottom:28px}.wbc-big-h{font-size:54px}.wbc-lead{font-size:18px}
.wbc-resume-p{white-space:normal;font-size:14.5px}.wbc-resume-b{display:block;margin-top:2px}
.wbc-grid{grid-template-columns:1fr;grid-row-gap:20px}.wbc-card{min-height:0}.wbc-conc{grid-template-columns:1fr;padding:28px}.wbc-cn{font-size:72px}.wbc-h2{font-size:42px}}
</style>'''

FOOT = '''<!-- Complete Workbook: chapter status and "pick up where you left off", from the answers each chapter page saves in this browser -->
<script>
(function(){
var NAMES={ch1:'The Operating System',ch2:'Decisions',ch3:'Systems',ch4:'Routines',ch5:'Environment',ch6:'Be the Exception'};
function count(k){try{var s=JSON.parse(localStorage.getItem('tceb-workbook-'+k)||'{}')||{};var n=0;
  for(var x in s){var v=s[x];if(x==='checkdate'||x==='c_today'||x==='c_rerun'||x==='crUser')continue;
    if(v&&v!==true&&(typeof v!=='object'||Object.keys(v).length))n++}return n}catch(e){return 0}}
var best=null;
Object.keys(NAMES).forEach(function(k){var n=count(k),st=document.querySelector('[data-st='+k+']'),go=document.querySelector('[data-go='+k+']');
  if(n){if(st){st.textContent=n+(n>1?' answers saved':' answer saved');st.classList.add('is-prog')}if(go)go.textContent='Keep going';best=k}});
var last=null;try{last=JSON.parse(localStorage.getItem('tceb-workbook-last')||'null')}catch(e){}
var k=last&&last.ch?'ch'+last.ch:best;
if(k&&NAMES[k]){var r=document.getElementById('resume'),l=document.getElementById('lastCh'),a=document.getElementById('resumeA');
  if(l)l.textContent='Chapter\\u00a0'+k.slice(2)+'\\u00a0\\u00b7\\u00a0'+NAMES[k];
  if(a)a.setAttribute('href','/business/workbook-'+k+'?from=complete');if(r)r.classList.add('is-on')}
})();
</script>'''
open(os.path.join(HERE, 'head.html'), 'w').write(HEAD)
open(os.path.join(HERE, 'foot.html'), 'w').write(FOOT)
print('styles', len(S), '| head', len(HEAD), '| foot', len(FOOT))
