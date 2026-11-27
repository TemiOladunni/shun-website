exec(open('/tmp/shunbuild/build3.py').read())
import re
S=draft
EXTRA='''<style id="extra4">
.hero-d{background:#083F3A;color:#fff;border-radius:32px;padding:60px 56px;display:grid;grid-template-columns:1.3fr .7fr;gap:48px;align-items:center}
.hero-d h1{color:#fff;font-size:clamp(2.3rem,4.6vw,3.7rem);line-height:1.05;margin:10px 0 18px;max-width:15ch}
.hero-d .eyebrow{color:#FFB000}.hero-d p{color:#CFE5E1}
.hero-d .card{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);color:#fff;box-shadow:none}
.hero-d .card h3{color:#fff}.hero-d .card b{color:#fff}
.kv{display:flex;flex-direction:column;gap:14px;margin:0;padding:0;list-style:none}
.kv li{display:flex;justify-content:space-between;gap:16px;border-bottom:1px solid rgba(255,255,255,.15);padding-bottom:12px;color:#CFE5E1;font-size:.95rem}
.kv li b{font-family:var(--display)}
.timeline{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin-top:34px;border-top:3px solid var(--teal)}
.timeline div{padding:22px 22px 0 0;position:relative}
.timeline div::before{content:"";position:absolute;top:-10px;left:0;width:17px;height:17px;border-radius:50%;background:var(--amber);border:3px solid var(--paper)}
.timeline small{color:var(--teal);font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:.75rem}
.timeline h3{font-size:1.15rem;margin:6px 0}.timeline p{margin:0;color:var(--ink-soft);font-size:.95rem}
.cvwrap{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.cv{background:#fff;border:1px solid var(--line);border-radius:6px;padding:32px 34px;box-shadow:0 18px 44px rgba(8,63,58,.12);transform:rotate(-1.2deg);font-size:.95rem}
.cv h4{font-family:var(--display);margin:0 0 2px;font-size:1.05rem}.cv small{color:var(--ink-soft)}
.cv ul{margin:12px 0 0;padding-left:18px;color:#2a3b37;display:flex;flex-direction:column;gap:7px}
.cv hr{border:0;border-top:1px solid var(--line);margin:18px 0}
.squads{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:26px}
.squads .card{border-top:5px solid var(--amber)}
.sq{background:var(--mint);border-radius:26px;padding:34px 36px;margin-top:26px}
.fgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:28px}
.fgrid .card{padding:22px}.fgrid h3{font-size:1.05rem;margin:0 0 6px}.fgrid p{margin:0;color:var(--ink-soft);font-size:.92rem}
.searchbar{display:flex;gap:10px;flex-wrap:wrap;margin:22px 0 14px}
.searchbar input,.searchbar select{max-width:260px;flex:1 1 200px}
.mcards{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:26px}
.mcard{background:#fff;border:1px solid var(--line);border-radius:22px;padding:18px}
.mcard .photo{height:170px;margin-bottom:14px}.mcard h3{font-size:1.05rem;margin:0}.mcard .r{color:var(--teal);font-weight:600;font-size:.88rem;margin:2px 0 8px}.mcard p{margin:0;color:var(--ink-soft);font-size:.9rem}
.cats{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:22px}
.cats a{background:var(--mint);border-radius:18px;padding:18px;text-decoration:none;color:var(--ink);font-weight:700;font-family:var(--display)}
.cats a small{display:block;font-family:var(--body);font-weight:400;color:var(--ink-soft);margin-top:4px}
.job{display:grid;grid-template-columns:56px 1fr auto;gap:18px;align-items:center;padding:20px 0;border-top:1px solid var(--line)}
.job .logo{width:56px;height:56px;border-radius:14px;background:var(--mint);display:grid;place-items:center;font-size:.7rem;color:var(--ink-soft);border:1.5px dashed #9DB7B3}
.job h3{font-size:1.12rem;margin:0 0 3px}.job p{margin:0;color:var(--ink-soft);font-size:.92rem}
.split{display:grid;grid-template-columns:1.6fr 1fr;gap:40px;align-items:start}
.panel{background:var(--mint);border-radius:26px;padding:30px}
.panel h3{margin:0 0 10px}.panel ol{padding-left:20px;margin:12px 0;color:var(--ink-soft);display:flex;flex-direction:column;gap:9px}
.logos{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin-top:26px}
.logos div{height:84px;border:1.5px dashed #9DB7B3;border-radius:16px;display:grid;place-items:center;color:var(--ink-soft);font-size:.85rem;background:#fff}
.stories{display:grid;grid-template-columns:repeat(2,1fr);gap:22px;margin-top:26px}
.stories .card{padding:30px}.stories blockquote{margin:0 0 14px;font-family:var(--display);font-size:1.25rem;line-height:1.35}
.goals{display:grid;grid-template-columns:repeat(2,1fr);gap:20px;margin-top:28px}
.goal{display:grid;grid-template-columns:1fr;gap:6px;background:#fff;border:1px solid var(--line);border-radius:26px;padding:30px;text-decoration:none;color:inherit}
.goal:hover{border-color:var(--teal)}
.goal .n{font-family:var(--display);font-weight:800;color:var(--amber);font-size:1.1rem}
.goal h3{font-size:1.4rem;margin:2px 0 4px}.goal p{margin:0;color:var(--ink-soft)}.goal .go2{margin-top:10px;color:var(--teal);font-weight:700}
.week{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:26px}
.week h3{font-size:1.1rem;margin:0 0 6px;padding-bottom:10px;border-bottom:3px solid var(--amber)}
.week .it{padding:14px 0;border-bottom:1px solid var(--line)}.week .it b{display:block}.week .it span{color:var(--ink-soft);font-size:.9rem}
@media(max-width:960px){.hero-d,.cvwrap,.split{grid-template-columns:1fr;padding:34px 24px}.timeline,.squads,.fgrid,.mcards,.cats,.logos,.stories,.goals,.week{grid-template-columns:1fr 1fr}.job{grid-template-columns:48px 1fr}.job .btn{grid-column:2}}
@media(max-width:560px){.timeline,.squads,.fgrid,.mcards,.cats,.logos,.stories,.goals,.week{grid-template-columns:1fr}}
</style>'''
head0=head0.replace('</head>',EXTRA+'</head>',1)

def navhtml(a):
    cls=lambda k:' class="here"' if a==k else ''
    items=[('mentors.html','For mentors','m'),('employers.html','For employers','e'),('partners.html','For partners','p'),('ambassadors.html','Ambassadors','b'),('campus.html','Campus Leads','cl')]
    sub=''.join(f'<a href="{u}"{" class=\"here\"" if a==k else ""}>{t}</a>' for u,t,k in items)
    ddhere=' class="here"' if a in ('m','e','p','b','cl') else ''
    return ('<ul class="nav-links">'
     f'<li><a href="youngpeople.html"{cls("y")}>For young people</a></li>'
     f'<li class="dd"><a href="mentors.html"{ddhere}>Get involved</a><div class="dd-menu">{sub}</div></li>'
     f'<li><a href="events.html"{cls("ev")}>Events and news</a></li><li><a href="blog.html"{cls("bl")}>Blog</a></li>'
     f'<li><a href="about.html"{cls("a")}>About</a></li><li><a href="contact.html"{cls("c")}>Contact</a></li></ul>')
def foot_links(home):
    h='' if home else 'home.html'
    return '<div class="foot-links">'+col('Get involved',[('For young people','youngpeople.html'),('Become a mentor','mentors.html'),('Post a job','employers.html'),('Partner with us','partners.html'),('Become an ambassador','ambassadors.html'),('Campus Leads','campus.html')])+col('Explore',[('Events and news','events.html'),('Blog','blog.html'),('Ambassador spotlight','ambassadors.html#spotlight'),("What's inside the app",h+'#inside'),('Download the app',h+'#download')])+col('SHUN',[('About us','about.html'),('Contact us','contact.html')])+col('Help and safety',[('Safety','safety.html'),('Community rules','safety.html#rules'),('FAQ','contact.html#faq'),('Support','contact.html'),('Delete your account','contact.html#delete')])+col('Legal',[('Privacy policy','#'),('Terms of service','#')])+'</div>'

phone=re.search(r'<div class="stage-sm">.*?</div></div></div></div>\s*</div></div>',open('youngpeople.html',encoding='utf8').read(),re.S)
stores=re.search(r'<div class="stores">.*?</div>',open('partners.html',encoding='utf8').read(),re.S).group(0)
FAQ=lambda items:'<div class="faq">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</div>'
CTA=lambda h,p:f'<section class="band" style="padding-top:0"><div class="wrap"><div class="cta"><div><h2>{h}</h2><p>{p}</p>{stores}<div class="store-note">Free on iPhone and Android.</div></div><div></div></div></div></section>'

# ================= CAMPUS LEADS =================
campus=f'''<section class="band" style="padding-top:28px"><div class="wrap"><div class="hero-d">
 <div><p class="eyebrow">Campus Leads &middot; semester cohorts</p><h1>Run the career events your campus has been missing.</h1>
 <p style="font-size:1.12rem;max-width:36rem">Campus Leads are students who start something real: a campus community on SHUN, career sessions with professionals, and a track record you can put straight on your CV.</p>
 <div class="btnrow" style="margin-top:22px"><a class="btn btn-amber" href="#apply">Apply to lead</a><a class="btn btn-line" style="color:#fff;border-color:rgba(255,255,255,.5)" href="#semester">See the programme</a></div></div>
 <div class="card"><h3 style="margin-top:0">Cohort at a glance</h3><ul class="kv"><li><span>Length</span><b>4 to 6 months</b></li><li><span>Team per campus</span><b>2 to 3 leads</b></li><li><span>Events</span><b>At least 1 a semester</b></li><li><span>Who</span><b>Students aged 18+</b></li></ul><p style="margin:14px 0 0">{S('Draft: confirm with Mr Mayowa')}</p></div>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="cvwrap">
 <div><p class="eyebrow">The idea</p><h2 class="h2">The best career sessions start with one student.</h2>
 <p class="sub" style="margin-top:14px">Think of the career and CV session you still remember: a student-run community, a professional invited in to coach everyone, a room full of people leaving with a better CV and more confidence. That is a Campus Lead's job.</p>
 <p class="sub" style="margin-top:12px">You are not here to hand out flyers. You build a community, host events with real professionals, and bring your classmates into SHUN, with our mentors, Events feature and Spaces behind you.</p></div>
 <div class="sq" style="margin:0"><h3 style="margin:0 0 12px">Sessions you could run</h3><ul class="bul" style="margin-top:0"><li><span>CV and LinkedIn clinic with a mentor from SHUN</span></li><li><span>Fireside chat with a professional in your field</span></li><li><span>"Ask a recruiter" Q and A</span></li><li><span>Internship and first-job workshop</span></li><li><span>Portfolio and interview practice night</span></li></ul></div>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">What you will do</p><h2 class="h2">Pick a squad, and own a piece of it</h2>
 <p class="sub" style="max-width:44rem">Your campus team splits into three squads, so each person builds a specific skill and has something concrete to talk about in interviews.</p>
 <div class="squads">
  <div class="card"><h3>Community and Spaces</h3><p>Start and moderate your campus Space on SHUN (our team approves each Space before it goes live), spark conversations and keep it welcoming and safe.</p></div>
  <div class="card"><h3>Campus events</h3><p>Plan, promote and run career events, online or on campus, and list them through SHUN's Events feature so students can register.</p></div>
  <div class="card"><h3>Content and social</h3><p>Tell your campus's story on social media, create posts and short videos, and spotlight students and mentors.</p></div>
 </div>
 <p style="margin-top:14px">{S('Confirm squad structure and team size')}</p>
</div></section>

<section class="band" id="semester" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">A semester with SHUN</p><h2 class="h2">From bootcamp to Demo Day</h2>
 <div class="timeline">
  <div><small>Week 1</small><h3>Virtual bootcamp</h3><p>Meet the team, learn the app, set up your squads and goals.</p></div>
  <div><small>Month 1</small><h3>Set up</h3><p>Launch your campus Space, get your invite code and plan your first event.</p></div>
  <div><small>Months 2 to 4</small><h3>Run</h3><p>Host events, grow your Space, join weekly check-ins and monthly masterclasses.</p></div>
  <div><small>Final month</small><h3>Demo Day</h3><p>Present your campus's results to SHUN's team and guests, then receive your certificate.</p></div>
 </div>
 <p style="margin-top:22px">{S('Timeline to be matched to each school calendar')}</p>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="cvwrap">
 <div><p class="eyebrow">What you take away</p><h2 class="h2">Experience you can put on your CV</h2>
 <ul class="bul" style="margin-top:20px"><li><span>An event you planned and delivered, with real turnout numbers</span></li><li><span>A community you built and moderated</span></li><li><span>Teamwork, project management and, where we can, a small budget you looked after</span></li><li><span>A verified "SHUN Campus Lead" badge on your profile</span></li><li><span>A completion certificate, and a reference or LinkedIn recommendation {S('Confirm who signs and what we can promise')}</span></li></ul></div>
 <div class="cv"><h4>Campus Lead, SHUN</h4><small>[Month Year] to [Month Year] &middot; [University]</small><ul><li>Built and moderated a campus community of [000] active members.</li><li>Organised [0] career events with [000] attendees, including a CV clinic with [0] professional mentors.</li><li>Brought [000] students onto the app through a tracked invite code.</li></ul><hr><small>Example only. Your numbers go here.</small></div>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">What SHUN gives you</p><h2 class="h2">Support that is worth showing up for</h2>
 <div class="fgrid">
  <div class="card"><h3>Priority mentor access</h3><p>Fast-track CV, portfolio and career reviews with SHUN mentors.</p></div>
  <div class="card"><h3>First look at jobs</h3><p>48-hour early access to jobs and internships listed on SHUN.</p></div>
  <div class="card"><h3>Closed masterclasses</h3><p>Monthly sessions on salary negotiation, cold emailing and personal branding, with industry guests.</p></div>
  <div class="card"><h3>Event support</h3><p>A small budget per campus for refreshments, venue or speakers. {S('Amount to be agreed')}</p></div>
  <div class="card"><h3>Data and airtime</h3><p>A monthly allowance to cover moderating and posting online. {S('Amount to be agreed')}</p></div>
  <div class="card"><h3>Merch and bonuses</h3><p>SHUN merch for everyone, and rewards for the top-performing campuses. {S('Prizes to be agreed')}</p></div>
  <div class="card"><h3>Demo Day</h3><p>Present to SHUN's team and guests. {S('Partner recruiters to be confirmed')}</p></div>
  <div class="card"><h3>Ambassador of the month</h3><p>Standout leads are spotlighted on SHUN's channels and in the Digest.</p></div>
 </div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="split">
 <div><p class="eyebrow">How we judge success</p><h2 class="h2">Impact, not just downloads</h2>
 <p class="sub" style="margin-top:12px">Every campus is measured on what actually helps students.</p>
 <ul class="bul" style="margin-top:16px"><li><span>Active weekly members in your campus Space</span></li><li><span>Turnout at your events</span></li><li><span>Students who complete a profile through your invite code</span></li><li><span>Mentor applications your campus generates</span></li></ul></div>
 <div class="panel"><h3>Starting with public campuses</h3><p style="margin:0;color:var(--ink-soft)">We are beginning with public universities and polytechnics. Private universities may come later, once we have the right arrangements in place.</p></div>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="campus">
 <p class="eyebrow">Pilot campuses</p><h2 class="h2" style="max-width:18ch">Where Cohort 1 could start</h2>
 <div class="campuses" style="grid-template-columns:repeat(5,1fr)">
  <div class="c"><h3 style="font-size:1.05rem">University of Lagos</h3><div class="loc">Akoka, Lagos</div></div>
  <div class="c"><h3 style="font-size:1.05rem">Yaba College of Technology</h3><div class="loc">Yaba, Lagos</div></div>
  <div class="c"><h3 style="font-size:1.05rem">University of Ibadan</h3><div class="loc">Ibadan, Oyo</div></div>
  <div class="c"><h3 style="font-size:1.05rem">Obafemi Awolowo University</h3><div class="loc">Ile-Ife, Osun</div></div>
  <div class="c"><h3 style="font-size:1.05rem">University of Nigeria</h3><div class="loc">Nsukka, Enugu</div></div>
 </div>
 <p style="margin-top:22px">Not on the list? Tell us your campus when you apply, and we will contact you when your school opens. {S('Pilot list to be confirmed. Start with the campuses where SHUN has the strongest contacts')}</p>
</div></div></section>

<section class="band" id="apply" style="padding-top:0"><div class="wrap"><div class="kit">
 <div><h2>Apply to be a Campus Lead</h2><p style="color:var(--ink-soft);margin:12px 0 0">Tell us about you, your campus and the kind of event you would run.</p>
  <ul><li>Enrolled student aged 18 or over</li><li>Able to commit for the whole cohort</li><li>Apply alone, or with one or two friends</li></ul>
  <p style="margin:14px 0 0">{S('Confirm eligibility and how we verify student status')}</p>
  <span class="draft" style="margin:12px 0 0">Form answers go to a private sheet: set up with the developer</span></div>
 <form onsubmit="return false">
  <div class="row"><input type="text" placeholder="Full name"><input type="email" placeholder="Email address"></div>
  <div class="row"><input type="text" placeholder="University or college"><input type="text" placeholder="Course and year"></div>
  <div class="row"><input type="text" placeholder="Main social platform"><input type="text" placeholder="Your username"></div>
  <select><option>Which squad interests you most?</option><option>Community and Spaces</option><option>Campus events</option><option>Content and social</option></select>
  <textarea placeholder="Describe one career event you would run on your campus, and who you would invite."></textarea>
  <label class="check"><input type="checkbox"><span>I am 18 or over and currently enrolled.</span></label>
  <label class="check"><input type="checkbox"><span>I agree to SHUN contacting me about this application. See our <a href="#">privacy policy</a>.</span></label>
  <div><button class="btn btn-teal" type="submit">Send my application</button></div>
 </form>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap"><p class="eyebrow">Questions</p><h2 class="h2">Before you apply</h2>
{FAQ([('Is it paid?','It is a volunteer programme with real support: a data and airtime allowance, an event budget, merch and rewards for top campuses. '+S('Confirm wording')),('How much time does it take?','Plan on a few hours a week, more in the weeks around an event. '+S('Confirm')),('Do I have to organise events alone?','No. You work in a team of two or three, with SHUN mentors, training and the Events feature behind you.'),('Is my campus included?','We are starting with a small number of public campuses. Apply anyway and we will tell you when your school opens.'),('How are leads chosen?','We look at your application, your idea for an event and how well you work with others. '+S('Confirm process')),('What about private universities?','Not yet. We want to get the first cohort right first.')])}
</div></section>
'''
page('campus.html','Campus Leads | SHUN (page mockup)','cl',campus)

# ================= AMBASSADORS: campus teaser =================
a=open('ambassadors.html',encoding='utf8').read()
i=a.index('<section class="band" id="campus"');j=a.index('<section class="band" id="meet"')
teaser=f'''<section class="band" id="campus" style="padding-top:8px"><div class="wrap"><div class="campus" style="display:grid;grid-template-columns:1.4fr 1fr;gap:40px;align-items:center">
 <div><p class="eyebrow">Campus Leads</p><h2 class="h2" style="max-width:16ch">Lead SHUN on your campus.</h2>
 <p style="max-width:40rem;margin-top:14px">A semester-long programme for students who want real experience: build a campus community, host career events with professionals, and finish with results you can put on your CV.</p>
 <div class="btnrow" style="margin-top:20px"><a class="btn btn-amber" href="campus.html">See the Campus Leads programme</a></div></div>
 <div class="c" style="background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.15);border-radius:22px;padding:26px"><ul class="kv"><li><span>Format</span><b>Semester cohort</b></li><li><span>Starting with</span><b>Public campuses</b></li><li><span>You get</span><b>CV-ready experience</b></li></ul></div>
</div></div></section>

'''
a=a[:i]+teaser+a[j:]
a=a.replace('<span class="eyebrow" style="margin:0">Jump to</span>','<span class="eyebrow" style="margin:0">Jump to</span>')
a=a.replace('<option>Campus ambassador</option>','<option>Not a student (general ambassador)</option>').replace('<option>General ambassador</option>','<option>General ambassador</option>')
a=a.replace('Pick general or campus ambassador in the form','Students: see <a href="campus.html" style="color:var(--teal);font-weight:600">Campus Leads</a>')
open('ambassadors.html','w',encoding='utf8').write(a)

# ================= MENTORS =================
def mc(n,r,f,c): return f'<div class="mcard"><div class="photo">Photo</div><h3>{n}</h3><div class="r">{r}</div><p>{f} &middot; {c}</p></div>'
mentors=f'''<section class="band" style="padding-top:28px"><div class="wrap">
 <p class="eyebrow">Mentors</p><h1 style="font-size:clamp(2.4rem,5vw,4rem);max-width:16ch;margin:0 0 16px">People who have been where you are going.</h1>
 <p class="sub" style="max-width:40rem">SHUN mentors are professionals from many fields and countries, approved by our team. Browse a few here, then apply to them in the app.</p>
 <div class="searchbar"><input type="text" placeholder="Search by name or skill"><select><option>Any field</option><option>Technology</option><option>Business</option><option>Design and creative</option><option>Finance</option><option>Health</option><option>Law</option></select><select><option>Any country</option><option>Nigeria</option><option>Canada</option><option>Elsewhere</option></select><a class="btn btn-amber" href="home.html#download">Search in the app</a></div>
 <p>{S('Only show mentors who have agreed. The full directory is in the app')}</p>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <div style="display:flex;justify-content:space-between;align-items:end;flex-wrap:wrap;gap:12px"><div><p class="eyebrow">Featured mentors</p><h2 class="h2" style="margin:0">Meet a few of them</h2></div><a class="btn btn-line" href="home.html#download">See every mentor in the app</a></div>
 <div class="mcards">{mc('[Mentor name]','[Role], [Company]','Technology','Nigeria')}{mc('[Mentor name]','[Role], [Company]','Business','Canada')}{mc('[Mentor name]','[Role], [Company]','Design','Nigeria')}{mc('[Mentor name]','[Role], [Company]','Finance','UK')}</div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">Find help in your field</p><h2 class="h2">Browse by area</h2>
 <div class="cats"><a href="#">Technology<small>[00] mentors</small></a><a href="#">Business and entrepreneurship<small>[00] mentors</small></a><a href="#">Design and creative<small>[00] mentors</small></a><a href="#">Finance<small>[00] mentors</small></a><a href="#">Health<small>[00] mentors</small></a><a href="#">Law<small>[00] mentors</small></a><a href="#">Engineering<small>[00] mentors</small></a><a href="#">Education<small>[00] mentors</small></a><a href="#">Media and communications<small>[00] mentors</small></a><a href="#">Public service<small>[00] mentors</small></a></div>
 <p style="margin-top:14px">{S('Replace with the final career categories and live counts')}</p>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="split">
 <div><p class="eyebrow">Stories</p><h2 class="h2">What mentoring looks like</h2>
 <div class="stories" style="grid-template-columns:1fr 1fr"><div class="card"><blockquote>"[A line from a mentee about what their mentor helped them do.]"</blockquote><p style="margin:0;color:var(--ink-soft)">[Mentee name], [city]</p></div><div class="card"><blockquote>"[A line from a mentor about why they give their time.]"</blockquote><p style="margin:0;color:var(--ink-soft)">[Mentor name], [role]</p></div></div>
 <p style="margin-top:14px">{S('Real stories only, with permission. Never invented')}</p></div>
 <div class="panel"><h3>Want to mentor?</h3><p style="margin:0 0 6px;color:var(--ink-soft)">Give a little time to a young person where you once were. You decide how much, and you can pause whenever you need to.</p>
  <ol><li>Apply in the app: Grow tab, then Become a mentor</li><li>Our team reviews you, usually within 48 hours</li><li>Your profile goes live, and mentees apply to you</li><li>Accept the ones you can help, and message in the app</li></ol>
  <div class="btnrow"><a class="btn btn-teal" href="home.html#download">Apply in the app</a></div></div>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">What we ask of mentors</p><h2 class="h2">Simple promises that keep it safe and useful</h2>
 <div class="squads" style="border:0"><div class="card" style="border-top:0"><h3>Be kind and honest</h3><p>Young people learn most from straight, supportive advice.</p></div><div class="card" style="border-top:0"><h3>Keep it in the app</h3><p>It keeps both of you safe, and lets us step in if something goes wrong.</p></div><div class="card" style="border-top:0"><h3>Never ask for money or favours</h3><p>Mentoring on SHUN is about helping, not selling.</p></div><div class="card" style="border-top:0"><h3>Reply in good time</h3><p>Or pause your timeline if you cannot.</p></div><div class="card" style="border-top:0"><h3>Remember who you are talking to</h3><p>Mentees are 16 and over, and some are just starting out.</p></div><div class="card" style="border-top:0"><h3>Follow the community rules</h3><p><a href="safety.html#rules" style="color:var(--teal);font-weight:600">Read the rules</a></p></div></div>
 <p style="margin-top:14px">{S('Draft promises: please confirm with Olamide and Mr Mayowa')}</p>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><p class="eyebrow">Questions</p><h2 class="h2">Before you apply</h2>
{FAQ([('How much time does it take?','You decide. Each mentoring timeline has an end date you agree with the mentee, and you can pause whenever you need to.'),('Do I need to live in a particular country?','No. SHUN is open to young people and mentors in every country. Mentees see mentors in their own country first, and can message mentors elsewhere.'),('Do I need a famous job title?','No. You need experience in a field a young person might want to enter, and a wish to help.'),('What happens after I apply?','Our team reviews your application. Once you are approved, your profile goes live and mentees can apply to you.')])}
</div></section>
'''+CTA('Ready to be the mentor you wished you had?','Download SHUN, open the Grow tab and tap Become a mentor.')
page('mentors.html','For mentors | SHUN (page mockup)','m',mentors)

# ================= EMPLOYERS / JOBS =================
def jb(t,c,m,tg): return f'<div class="job"><div class="logo">Logo</div><div><h3>{t}</h3><p>{c} &middot; {m}</p><div style="margin-top:8px">{tg}</div></div><a class="btn btn-teal" href="home.html#download">Apply in the app</a></div>'
T=lambda x:f'<span class="tag">{x}</span>'
emp=f'''<section class="band" style="padding-top:28px"><div class="wrap">
 <p class="eyebrow">Jobs and hiring</p><h1 style="font-size:clamp(2.4rem,5vw,4rem);max-width:15ch;margin:0 0 16px">Real first jobs, internships and volunteering.</h1>
 <p class="sub" style="max-width:40rem">Every role on SHUN is checked by our team before it goes live. Browse a few here, then apply in the app with your CV.</p>
 <div class="searchbar"><input type="text" placeholder="Search roles or companies"><select><option>Any type</option><option>Full-time</option><option>Part-time</option><option>Internship</option><option>Volunteering</option></select><select><option>Any location</option><option>Lagos</option><option>Abuja</option><option>Remote</option></select><a class="btn btn-amber" href="home.html#download">Browse jobs in the app</a></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="split">
 <div><p class="eyebrow">Jobs of the week</p><h2 class="h2" style="margin-bottom:10px">Fresh on SHUN</h2>
 {jb('[Job title]','[Company]','[City or Remote]',T('Full-time')+T('Entry level'))}
 {jb('[Job title]','[Company]','[City or Remote]',T('Internship'))}
 {jb('[Job title]','[Company]','[City or Remote]',T('Part-time'))}
 {jb('[Job title]','[Organisation]','[City or Remote]',T('Volunteering'))}
 <div style="border-top:1px solid var(--line)"></div>
 <p style="margin-top:12px">{S('Sample listings. A weekly pick of real approved jobs goes here. It is also shared in the ambassadors jobs group')}</p></div>
 <div class="panel"><h3>Hiring?</h3><p style="margin:0 0 6px;color:var(--ink-soft)">Post a role, internship or volunteer opportunity and review applicants in the app.</p>
  <ol><li>Open the Jobs tab and tap the plus button</li><li>Add the title, company, location, type and description</li><li>Our team reviews it. It shows as Pending Review until then</li><li>Once live, review each applicant's CV and accept or decline</li></ol>
  <p style="margin:0 0 14px;font-size:.92rem;color:var(--ink-soft)">We aim to review jobs within 48 hours.</p>
  <div class="btnrow"><a class="btn btn-teal" href="home.html#download">Post a job in the app</a></div></div>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">What you can post</p><h2 class="h2">Roles for people just starting out</h2>
 <div class="tabs" style="margin-top:16px"><a>Full-time</a><a>Part-time</a><a>Internships</a><a>Volunteering</a></div>
 <div class="squads" style="margin-top:30px"><div class="card"><h3>Reach young people near you</h3><p>People aged 16 and over see jobs in their own country first, and can look at roles anywhere.</p></div><div class="card"><h3>Every job is checked first</h3><p>That keeps scams away from young people, and keeps the board worth reading.</p></div><div class="card"><h3>Applicants come with a CV</h3><p>Open each CV in the app, then accept or decline without chasing attachments.</p></div></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="cvwrap">
 <div><p class="eyebrow">What we ask of employers</p><h2 class="h2">Good roles, honestly described</h2>
 <ul class="bul" style="margin-top:18px"><li><span><b>Post a real role</b> with a real company and a real contact.</span></li><li><span><b>Never charge applicants.</b> No application fees, training fees or deposits.</span></li><li><span><b>Describe it honestly:</b> pay or stipend, hours, location and what the person will do.</span></li><li><span><b>Treat applicants with respect.</b> Many are applying for the first time, and some are 16 or 17.</span></li><li><span><b>No discrimination,</b> and follow the <a href="safety.html#rules" style="color:var(--teal);font-weight:600">community rules</a>.</span></li></ul>
 <p style="margin-top:14px">{S('Draft promises: confirm with Olamide, Veronica and Mr Mayowa')}</p></div>
 <div class="sq" style="margin:0"><p class="eyebrow">Partner with us</p><h3 style="font-size:1.5rem;margin:0 0 8px">Hiring several people, or hiring regularly?</h3><p style="color:var(--ink-soft)">Partner with SHUN and we will help you post your roles and share them with young people. Tell us what you need and we will come back to you.</p><div class="btnrow"><a class="btn btn-teal" href="partners.html">How partnering works</a><a class="btn btn-line" href="contact.html">Contact us</a></div></div>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap"><p class="eyebrow">Questions</p><h2 class="h2">Before you post</h2>
{FAQ([('Is it free to post a job?',S('Confirm with Mr Mayowa: is posting free at launch?')),('How long does review take?','We aim to review jobs within 48 hours. Until then your job shows as Pending Review, and only you can see it.'),('Who can apply?','Anyone on SHUN aged 16 and over. People see jobs in their own country first.'),('Can I link to my own application page?','We are adding an external apply link, so people can apply on your site instead. '+S('Confirm with the developer')),('I am an organisation with several roles. Can you help?','Yes. Partner with us, and we will help you post your roles and share them with young people.')])}
</div></section>
'''+CTA('Ready to meet your next hire, intern or volunteer?','Download SHUN, open the Jobs tab and tap the plus button.')
page('employers.html','Jobs and hiring | SHUN (page mockup)','e',emp)

# ================= PARTNERS =================
part=f'''<section class="band" style="padding-top:28px"><div class="wrap">
 <p class="eyebrow">Partners</p><h1 style="font-size:clamp(2.4rem,5vw,4rem);max-width:15ch;margin:0 0 16px">Better together: the people who help SHUN grow.</h1>
 <p class="sub" style="max-width:42rem">Schools, universities, churches, youth groups, charities and employers partner with SHUN to give the young people they serve mentors, jobs, events and a community.</p>
 <div class="btnrow" style="margin-top:18px"><a class="btn btn-amber" href="#kit">Request the partner kit</a><a class="btn btn-line" href="#ways">Ways to partner</a></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">Our partners</p><h2 class="h2">Organisations working with SHUN</h2>
 <div class="logos"><div>Partner logo</div><div>Partner logo</div><div>Partner logo</div><div>Partner logo</div><div>Partner logo</div></div>
 <p style="margin-top:14px">{S('Add logos only with each partner\'s permission')}</p>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">Partner stories</p><h2 class="h2">What partnering looks like</h2>
 <div class="stories"><div class="card"><div class="photo" style="height:160px;margin-bottom:16px">Photo</div><span class="tag">School</span><blockquote style="margin-top:10px">"[A line from a partner about what changed for their students or members.]"</blockquote><p style="margin:0;color:var(--ink-soft)">[Name], [organisation]</p></div><div class="card"><div class="photo" style="height:160px;margin-bottom:16px">Photo</div><span class="tag">Charity</span><blockquote style="margin-top:10px">"[A line from a partner about what changed for their students or members.]"</blockquote><p style="margin:0;color:var(--ink-soft)">[Name], [organisation]</p></div></div>
 <p style="margin-top:14px">{S('Real partner stories only, after launch. Never invented')}</p>
</div></section>

<section class="band" id="ways" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">Ways to partner</p><h2 class="h2">Choose what fits your group</h2>
 <div class="fgrid" style="grid-template-columns:repeat(4,1fr)">
  <div class="card"><h3>A partner kit</h3><p>A poster, a short message for your members and a link that opens the right store. Share it in minutes.</p></div>
  <div class="card"><h3>An event for your members</h3><p>An in-app event such as a careers evening or CV clinic. Members register in the app, free.</p></div>
  <div class="card"><h3>A Space of your own</h3><p>A place for your community to talk and share. Every Space is checked by our team before it goes live.</p></div>
  <div class="card"><h3>Help posting jobs</h3><p>Hiring regularly? We help you post and promote your roles to young people.</p></div>
 </div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="cvwrap">
 <div><p class="eyebrow">How it works</p><h2 class="h2">From first conversation to first sign-ups</h2>
 <ol class="steps" style="margin-top:20px"><li><div><b>Get in touch</b><p>Request the kit and tell us about your group.</p></div></li><li><div><b>We agree what suits you</b><p>A kit, an event, a Space or job posting help.</p></div></li><li><div><b>We set it up</b><p>We prepare it and give you a link we can track.</p></div></li><li><div><b>You share it</b><p>Members download the app and find mentors, jobs and events.</p></div></li></ol></div>
 <div class="sq" style="margin:0"><h3 style="margin:0 0 10px">What we ask of partners</h3><ul class="bul" style="margin-top:0"><li><span>A named contact we can reach</span></li><li><span>Share it honestly: SHUN is for 16 and over, and joining is a choice</span></li><li><span>Follow the <a href="safety.html#rules" style="color:var(--teal);font-weight:600">community rules</a> in any event or Space you run</span></li><li><span>Look after your members and report anything that worries you</span></li></ul><p style="margin-top:12px">{S('Confirm with Olamide and Mr Mayowa')}</p></div>
</div></div></section>

<section id="kit" class="band" style="padding-top:0"><div class="wrap"><div class="kit">
 <div><h2>Request the partner kit</h2><p style="color:var(--ink-soft);margin:12px 0 0">Tell us about your group and we will send you the kit and talk through what could work.</p>
  <ul><li>A poster you can print or post online</li><li>A short message to send to your members</li><li>A link that opens the right store</li></ul>
  <span class="draft" style="margin:18px 0 0">Form answers go to a private sheet: set up with the developer</span></div>
 <form onsubmit="return false">
  <div class="row"><input type="text" placeholder="Organisation name"><input type="text" placeholder="Your name"></div>
  <div class="row"><input type="email" placeholder="Email address"><input type="text" placeholder="Country"></div>
  <select><option>What kind of organisation are you?</option><option>School or university</option><option>Church or youth group</option><option>Charity or community group</option><option>Employer or company</option><option>Something else</option></select>
  <input type="text" placeholder="Roughly how many young people do you serve?">
  <textarea placeholder="What would you like to do with SHUN? (optional)"></textarea>
  <label class="check"><input type="checkbox"><span>I agree to SHUN contacting me about partnering. See our <a href="#">privacy policy</a>.</span></label>
  <div><button class="btn btn-teal" type="submit">Request the kit</button></div>
 </form>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap"><p class="eyebrow">Questions</p><h2 class="h2">Before you get in touch</h2>
{FAQ([('Does it cost anything to partner?',S('Confirm with Mr Mayowa what we can say about cost')),('Where is SHUN available?','SHUN is open to young people in every country. '+S('Confirm whether we name Canada and Nigeria as the first focus')),('Who can use it?','Anyone aged 16 and over. Your members choose to join, and can leave whenever they like.'),('Do my members need to go through you?','No. They download the app like anyone else. Your link helps us see how many people joined through you.'),('Can we run our own event or Space?','Yes, where it suits. Events are free for members to join, and every Space is checked by our team before it goes live.')])}
</div></section>
'''
page('partners.html','For partners | SHUN (page mockup)','p',part)

# ================= YOUNG PEOPLE =================
ph=phone.group(0) if phone else ''
yp=f'''<section class="band" style="padding-top:28px"><div class="wrap">
 <p class="eyebrow">For young people</p><h1 style="font-size:clamp(2.4rem,5vw,4rem);max-width:16ch;margin:0 0 16px">Start here. Work out your next step.</h1>
 <p class="sub" style="max-width:42rem">Free to join, for ages 16 and over, wherever you are. Tell us what you want to do, and we will point you to the right part of SHUN.</p>
 <div class="goals">
  <a class="goal" href="mentors.html"><span class="n">01</span><h3>I want a mentor</h3><p>Browse mentors by field and country, apply to the ones you like and chat in the app.</p><span class="go2">Meet the mentors</span></a>
  <a class="goal" href="employers.html"><span class="n">02</span><h3>I want a job or internship</h3><p>Full-time, part-time, internships and volunteering, all checked by our team.</p><span class="go2">See jobs</span></a>
  <a class="goal" href="events.html"><span class="n">03</span><h3>I want to meet people</h3><p>CV clinics, webinars, workshops and campus meetups, plus Spaces to talk all week.</p><span class="go2">See events</span></a>
  <a class="goal" href="blog.html"><span class="n">04</span><h3>I want to learn</h3><p>Articles on this site, and a library of podcasts, videos and guides in the app.</p><span class="go2">Read the blog</span></a>
 </div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">This week on SHUN</p><h2 class="h2">What is new right now</h2>
 <div class="week">
  <div><h3>Upcoming events</h3><div class="it"><b>[Event title]</b><span>[Date] &middot; Online</span></div><div class="it"><b>[Event title]</b><span>[Date] &middot; Lagos</span></div><div class="it"><b>[Event title]</b><span>[Date] &middot; Online</span></div><p style="margin-top:12px"><a href="events.html" style="color:var(--teal);font-weight:700">All events</a></p></div>
  <div><h3>New jobs</h3><div class="it"><b>[Job title]</b><span>[Company] &middot; Internship</span></div><div class="it"><b>[Job title]</b><span>[Company] &middot; Full-time</span></div><div class="it"><b>[Job title]</b><span>[Company] &middot; Remote</span></div><p style="margin-top:12px"><a href="employers.html" style="color:var(--teal);font-weight:700">All jobs</a></p></div>
  <div><h3>From the blog</h3><div class="it"><b>[Article title]</b><span>Careers</span></div><div class="it"><b>[Article title]</b><span>Mentorship</span></div><div class="it"><b>[Article title]</b><span>Student life</span></div><p style="margin-top:12px"><a href="blog.html" style="color:var(--teal);font-weight:700">All articles</a></p></div>
 </div>
 <p style="margin-top:16px">{S('Sample items. In the live site these should update from real jobs, events and posts')}</p>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="cvwrap">
 <div><p class="eyebrow">Getting started</p><h2 class="h2">Three steps to your first good thing</h2>
 <ol class="steps" style="margin-top:20px"><li><div><b>Download SHUN</b><p>Free on iPhone and Android. Sign up with your email address.</p></div></li><li><div><b>Complete your profile</b><p>Tell people who you are and what you are working towards. A complete profile gets better matches.</p></div></li><li><div><b>Do one thing this week</b><p>Ask a mentor to guide you, apply for a job, register for an event or join a Space.</p></div></li></ol>
 <div style="margin-top:22px">{stores}</div></div>
 {ph}
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">Spaces and the library</p><h2 class="h2">More ways to grow</h2>
 <div class="squads" style="grid-template-columns:1fr 1fr"><div class="card"><h3>Spaces</h3><p>Join spaces around what you care about, from tech and design to careers and wellbeing. Share posts, photos and links, and talk with people on the same journey.</p></div><div class="card"><h3>Learning library</h3><p>Podcasts, videos, articles and guides, chosen and checked by the SHUN team, free for you to use.</p></div></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="sub-strip"><div><h3>A community you can trust</h3><p>Mentors, jobs, spaces and library resources are checked by people before they go live. You can report anything in two taps, and we aim to review every report within 24 hours.</p></div><div class="btnrow"><a class="btn btn-teal" href="safety.html">How we keep SHUN safe</a><a class="btn btn-line" href="safety.html#rules">Community rules</a></div></div></div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="sub-strip"><div><h3>Not ready to download yet?</h3><p>Get new mentors, jobs and events from SHUN in your inbox.</p><label class="check" style="margin-top:10px"><input type="checkbox"><span>Yes, email me new mentors, jobs and events from SHUN, and the odd career tip. I can unsubscribe at any time. See our <a href="#">privacy policy</a>.</span></label></div>{sub('Email address','Keep me posted')}</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap"><p class="eyebrow">Questions</p><h2 class="h2">Before you join</h2>
{FAQ([('Is SHUN free?','Yes, SHUN is free to join. Some events may charge for a ticket, and you will always see the price before you register.'),('Who can join?','Anyone aged 16 and over, in any country.'),('Do I need a CV to apply for jobs?','Yes, you apply with your CV. Have one ready, or come to one of our CV clinics.'),('How are mentors chosen?','Every mentor applied and was approved by our team before taking on a mentee.'),('Can I become a mentor, or an ambassador?','Yes. See <a href="mentors.html" style="color:var(--teal);font-weight:600">For mentors</a>, or <a href="ambassadors.html" style="color:var(--teal);font-weight:600">Ambassadors</a> if you are 18 or over.'),('Can I delete my account?','Yes, whenever you want, along with your data. You can do it in the app.')])}
</div></section>
'''+CTA('Your next mentor, job or friend is in here','SHUN is free to join. Get it on iPhone or Android today.')
page('youngpeople.html','For young people | SHUN (page mockup)','y',yp)

# ================= GLOBAL =================
pages={'home.html':'','youngpeople.html':'y','mentors.html':'m','employers.html':'e','partners.html':'p','about.html':'a','safety.html':'','contact.html':'c','ambassadors.html':'b','events.html':'ev','blog.html':'bl','post.html':'bl','campus.html':'cl'}
for f,ac in pages.items():
    s=open(f,encoding='utf8').read()
    s=re.sub(r'<ul class="nav-links">.*?</ul>',lambda m:navhtml(ac),s,count=1,flags=re.S)
    s=re.sub(r'<div class="foot-links">.*?(?=\s*</div>\s*<div class="copy">)',lambda m:foot_links(f=='home.html'),s,count=1,flags=re.S)
    open(f,'w',encoding='utf8').write(s)
    print(f,len(s)//1024,'KB','phone' if f=='youngpeople.html' and ph else '')
