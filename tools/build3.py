import re,os
os.chdir('/mnt/user-data/outputs/shun/website-mockup')
draft=lambda t:f'<span class="draft" style="margin:0">{t}</span>'
def navhtml(a):
    cls=lambda k:' class="here"' if a==k else ''
    sub=''.join(f'<a href="{u}"{" class=\"here\"" if a==k else ""}>{t}</a>' for u,t,k in [('mentors.html','For mentors','m'),('employers.html','For employers','e'),('partners.html','For partners','p'),('ambassadors.html','Ambassadors','b')])
    ddhere=' class="here"' if a in 'mepb' and a else ''
    return ('<ul class="nav-links">'
     f'<li><a href="youngpeople.html"{cls("y")}>For young people</a></li>'
     f'<li class="dd"><a href="mentors.html"{ddhere}>Get involved</a><div class="dd-menu">{sub}</div></li>'
     f'<li><a href="events.html"{cls("ev")}>Events and news</a></li>'
     f'<li><a href="blog.html"{cls("bl")}>Blog</a></li>'
     f'<li><a href="about.html"{cls("a")}>About</a></li>'
     f'<li><a href="contact.html"{cls("c")}>Contact</a></li></ul>')
def col(t,l): return f'<div><h4>{t}</h4><ul>'+''.join(f'<li><a href="{u}">{x}</a></li>' for x,u in l)+'</ul></div>'
def foot_links(home):
    h='' if home else 'home.html'
    return '<div class="foot-links">'+col('Get involved',[('For young people','youngpeople.html'),('Become a mentor','mentors.html'),('Post a job','employers.html'),('Partner with us','partners.html'),('Become an ambassador','ambassadors.html')])+col('Explore',[('Events and news','events.html'),('Blog','blog.html'),('Ambassador spotlight','ambassadors.html#spotlight'),("What's inside the app",h+'#inside'),('Download the app',h+'#download')])+col('SHUN',[('About us','about.html'),('Contact us','contact.html')])+col('Help and safety',[('Safety','safety.html'),('Community rules','safety.html#rules'),('FAQ','contact.html#faq'),('Support','contact.html'),('Delete your account','contact.html#delete')])+col('Legal',[('Privacy policy','#'),('Terms of service','#')])+'</div>'
def old_foot(home):
    h='' if home else 'home.html'
    return '<div class="foot-links">'+col('Get involved',[('For young people','youngpeople.html'),('Become a mentor','mentors.html'),('Post a job','employers.html'),('Partner with us','partners.html'),('Become an ambassador','ambassadors.html')]) if False else None
DD_CSS='''<style id="ddcss">
.nav-links li{position:relative}
.nav-links .dd>a::after{content:"";display:inline-block;width:6px;height:6px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg) translateY(-2px);margin-left:7px}
.dd-menu{display:none;position:absolute;top:100%;left:-14px;padding-top:12px;min-width:210px;z-index:30}
.dd-menu a{display:block;background:#fff;padding:11px 18px;font-size:.95rem;border-left:1px solid var(--line);border-right:1px solid var(--line)}
.dd-menu a:first-child{border-top:1px solid var(--line);border-radius:14px 14px 0 0}
.dd-menu a:last-child{border-bottom:1px solid var(--line);border-radius:0 0 14px 14px;box-shadow:0 14px 30px rgba(8,63,58,.12)}
.dd-menu a:hover{background:var(--mint)}
.dd:hover .dd-menu,.dd:focus-within .dd-menu{display:block}
</style>'''
def apply_global(f,active,home=False):
    s=open(f,encoding='utf8').read()
    s=re.sub(r'<ul class="nav-links">.*?</ul>',lambda m:navhtml(active),s,count=1,flags=re.S)
    if 'id="ddcss"' not in s: s=s.replace('</head>',DD_CSS+'</head>',1)
    return s
NEW_CSS='''<style id="newcss">
.photo{border:1.5px dashed #9DB7B3;background:var(--mint);border-radius:22px;display:grid;place-items:center;text-align:center;color:var(--ink-soft);font-size:.85rem;padding:16px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:0}
.tabs a,.chip{display:inline-block;padding:9px 18px;border-radius:99px;border:1.5px solid var(--line);background:#fff;color:var(--ink);text-decoration:none;font-weight:600;font-size:.92rem}
.tabs a:hover,.chip:hover,.chip.on{background:var(--teal);border-color:var(--teal);color:#fff}
.band{padding:56px 0}
.date{width:72px;flex:none;text-align:center;background:var(--teal);color:#fff;border-radius:16px;padding:10px 0;line-height:1.1}
.date b{display:block;font-family:var(--display);font-size:1.7rem}.date small{font-size:.72rem;letter-spacing:.12em;text-transform:uppercase}
.row-ev{display:flex;gap:22px;align-items:center;padding:22px 0;border-top:1px solid var(--line)}
.row-ev h3{font-size:1.18rem;margin:0 0 4px}.row-ev p{margin:0;color:var(--ink-soft);font-size:.95rem}
.row-ev .go{margin-left:auto;white-space:nowrap}
.tag{display:inline-block;font-size:.75rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:4px 10px;border-radius:99px;background:#E3F4EF;color:var(--teal);margin-right:8px}
.tag.am{background:#FFF0C7;color:#6B4A00}
.spot{display:grid;grid-template-columns:.9fr 1.1fr;gap:0;background:var(--deep,#083F3A);color:#fff;border-radius:32px;overflow:hidden}
.spot .photo{border-radius:0;border:0;background:#0C5D56;color:#BFE3DC;min-height:480px}
.spot .txt{padding:52px 48px}
.spot h1{color:#fff;font-size:clamp(2.2rem,4.2vw,3.4rem);line-height:1.05;margin:10px 0 14px}
.spot .eyebrow{color:#FFB000}
.spot blockquote{margin:20px 0;padding:0 0 0 18px;border-left:4px solid #FFB000;font-family:var(--display);font-size:1.3rem;line-height:1.35}
.spot p{color:#CFE5E1}
.spot .draft{margin-top:10px}
.facts{display:flex;gap:30px;flex-wrap:wrap;margin:22px 0}
.facts div{font-size:.85rem;color:#BFE3DC}.facts b{display:block;font-family:var(--display);font-size:1.6rem;color:#fff}
.mini{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:28px}
.mini .card{padding:18px}.mini .photo{height:140px;margin-bottom:14px}
.mini h3{font-size:1.05rem;margin:0}.mini p{margin:4px 0 0;color:var(--ink-soft);font-size:.9rem}
.digest{display:grid;grid-template-columns:1fr 1fr;gap:48px;background:var(--mint);border-radius:32px;padding:52px;align-items:center}
.paper{background:#fff;border-radius:18px;padding:26px 28px;box-shadow:0 14px 40px rgba(8,63,58,.12);transform:rotate(1.2deg)}
.paper h4{margin:0 0 4px;font-family:var(--display);font-size:1.1rem}.paper small{color:var(--ink-soft)}
.paper ol{margin:14px 0 0;padding-left:20px;color:var(--ink-soft);display:flex;flex-direction:column;gap:7px;font-size:.95rem}
.issues{margin-top:22px;display:flex;flex-direction:column;gap:2px}
.issues a{display:flex;justify-content:space-between;padding:12px 0;border-top:1px solid rgba(8,63,58,.15);color:var(--ink);text-decoration:none;font-weight:600}
.campus{background:var(--deep,#083F3A);color:#fff;border-radius:32px;padding:56px}
.campus h2{color:#fff}.campus .eyebrow{color:#FFB000}.campus p{color:#CFE5E1}
.campuses{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:34px}
.campuses .c{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.15);border-radius:22px;padding:26px}
.campuses h3{color:#fff;margin:0 0 4px;font-size:1.25rem}.campuses .loc{color:#FFB000;font-size:.85rem;font-weight:600;margin-bottom:12px}
.campuses p{margin:0;font-size:.95rem}
.does{display:grid;grid-template-columns:repeat(2,1fr);gap:10px 40px;margin:26px 0 0;padding:0;list-style:none}
.does li{display:grid;grid-template-columns:18px 1fr;gap:10px;color:#CFE5E1}
.does li::before{content:"";width:8px;height:8px;border-radius:50%;background:#FFB000;margin-top:9px}
.people{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:30px}
.people .photo{height:210px;margin-bottom:12px}.people h3{font-size:1.05rem;margin:0}.people p{margin:2px 0 0;color:var(--ink-soft);font-size:.9rem}
.feature{display:grid;grid-template-columns:1.3fr 1fr;gap:28px}
.feature .big{background:#fff;border-radius:26px;overflow:hidden;border:1px solid var(--line)}
.feature .big .photo{height:340px;border-radius:0;border:0}
.feature .big .in{padding:28px 30px}
.feature h2,.feature h3{margin:8px 0}
.side{display:flex;flex-direction:column;gap:18px}
.side .card{padding:22px 24px}.side h3{font-size:1.1rem;margin:6px 0}
.posts{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin-top:30px}
.post .photo{height:190px;margin-bottom:14px;border-radius:18px}
.post h3{font-size:1.15rem;margin:6px 0}.post p{margin:0;color:var(--ink-soft);font-size:.95rem}
.post .by{font-size:.82rem;color:var(--ink-soft);margin-top:10px}
.news{display:flex;flex-direction:column}
.news a{display:grid;grid-template-columns:120px 130px 1fr;gap:20px;padding:20px 0;border-top:1px solid var(--line);text-decoration:none;color:var(--ink);align-items:baseline}
.news a:hover h3{color:var(--teal)}
.news h3{font-size:1.1rem;margin:0}.news time{color:var(--ink-soft);font-size:.9rem}
.sub-strip{display:flex;gap:24px;align-items:center;justify-content:space-between;flex-wrap:wrap;background:var(--mint);border-radius:26px;padding:34px 40px}
.sub-strip h3{margin:0 0 4px}.sub-strip p{margin:0;color:var(--ink-soft)}
.sub-strip form{display:flex;gap:10px;flex-wrap:wrap}
.sub-strip input{min-width:260px}
.art{max-width:720px;margin:0 auto}
.art h1{font-size:clamp(2.1rem,4.4vw,3.3rem);line-height:1.08;margin:12px 0 16px}
.art .photo{height:380px;margin:30px 0}
.art h2{font-size:1.6rem;margin:36px 0 10px}.art p{font-size:1.1rem;line-height:1.75;color:#2a3b37}
.art blockquote{margin:30px 0;padding-left:22px;border-left:4px solid var(--amber);font-family:var(--display);font-size:1.45rem;line-height:1.35}
.author{display:flex;gap:16px;align-items:center;margin-top:44px;padding:22px;background:var(--mint);border-radius:22px}
.author .photo{width:64px;height:64px;border-radius:50%;padding:0;flex:none}
@media(max-width:960px){.spot,.digest,.feature{grid-template-columns:1fr}.spot .photo{min-height:260px}.spot .txt,.digest,.campus{padding:32px 24px}.mini,.posts,.campuses,.people{grid-template-columns:1fr 1fr}.does{grid-template-columns:1fr}.news a{grid-template-columns:1fr;gap:4px}.row-ev{flex-wrap:wrap}.row-ev .go{margin-left:0}}
@media(max-width:560px){.mini,.posts,.campuses,.people{grid-template-columns:1fr}}
</style>'''
base=open('partners.html',encoding='utf8').read()
head0,rest=base.split('<body>',1)
nav0,rest2=rest.split('<div class="wrap"><div class="pagehero">',1)
foot0=rest2[rest2.index('<footer>'):]
import re as _r
head0=_r.sub(r'<title>.*?</title>','<title>@@T@@</title>',head0,count=1)
head0=head0.replace('</head>',NEW_CSS+'</head>',1)
def page(fn,title,active,body):
    n=_r.sub(r'<ul class="nav-links">.*?</ul>',lambda m:navhtml(active),nav0,count=1,flags=_r.S)
    open(fn,'w',encoding='utf8').write(head0.replace('@@T@@',title)+'<body>'+n+body+foot0)
def sec(inner,extra=''): return f'<section class="band" {extra}><div class="wrap">{inner}</div></section>'
sub=lambda ph='Email address',b='Subscribe':f'<form onsubmit="return false"><input type="email" placeholder="{ph}"><button class="btn btn-teal" type="submit">{b}</button></form>'
