exec(open('/tmp/shunbuild/build3.py').read())
S=lambda t:draft(t)
# ---------------- AMBASSADORS ----------------
amb=f'''<section class="band" id="spotlight" style="padding-top:28px"><div class="wrap">
<div class="spot">
 <div class="photo">Photo of this month's ambassador</div>
 <div class="txt">
  <p class="eyebrow">Ambassador of the month &middot; [Month Year]</p>
  <h1>[Ambassador's name]</h1>
  <p style="margin:0">[Campus or city] &middot; Ambassador since [month]</p>
  <blockquote>"[A line in their own words about why they share SHUN.]"</blockquote>
  <div class="facts"><div><b>[00]</b>people invited</div><div><b>[00]</b>events helped run</div><div><b>[00]</b>profiles completed</div></div>
  <div class="btnrow"><a class="btn btn-amber" href="post.html">Read their story</a><a class="btn btn-line" style="color:#fff;border-color:rgba(255,255,255,.5)" href="#apply">Become an ambassador</a></div>
  <p>{S('Sample layout. Each month we replace this with the real spotlight, and ask the ambassador first.')}</p>
 </div>
</div>
<div style="display:flex;justify-content:space-between;align-items:end;margin-top:44px;gap:16px;flex-wrap:wrap"><div><p class="eyebrow">Past spotlights</p><h2 class="h2" style="margin:0">Ambassadors we have celebrated</h2></div><a class="btn btn-line" href="blog.html">See all spotlights</a></div>
<div class="mini">
 <div class="card"><div class="photo">Photo</div><h3>[Name]</h3><p>[Month], [campus]</p></div>
 <div class="card"><div class="photo">Photo</div><h3>[Name]</h3><p>[Month], [campus]</p></div>
 <div class="card"><div class="photo">Photo</div><h3>[Name]</h3><p>[Month], [campus]</p></div>
</div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
<div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center"><span class="eyebrow" style="margin:0">Jump to</span><div class="tabs"><a href="#digest">Ambassadors' Digest</a><a href="#events">Ambassador events</a><a href="#campus">Campus ambassadors</a><a href="#meet">Meet the ambassadors</a><a href="#apply">Apply</a></div></div>
</div></section>

<section class="band" id="digest" style="padding-top:8px"><div class="wrap"><div class="digest">
 <div><p class="eyebrow">The Ambassadors' Digest</p><h2 class="h2" style="max-width:14ch">One email a month, made for ambassadors.</h2>
  <p class="sub" style="margin-top:14px">News from the SHUN team, the best jobs and events of the month, what other ambassadors have been up to, and one small task to try.</p>
  <div style="margin-top:20px">{sub('Your email address','Send me the Digest')}</div>
  <p style="margin:12px 0 0;font-size:.85rem;color:var(--ink-soft)">One email a month. Unsubscribe whenever you like.</p>
  <div class="issues"><a href="#"><span>[Month] issue</span><span style="color:var(--teal)">Read</span></a><a href="#"><span>[Month] issue</span><span style="color:var(--teal)">Read</span></a></div>
  <p style="margin-top:12px">{S('Who receives it, and how it is sent, to be agreed. Could be sent from MailerLite')}</p></div>
 <div class="paper"><small>THE AMBASSADORS' DIGEST &middot; [MONTH YEAR]</small><h4>This month at SHUN</h4>
  <ol><li>Ambassador of the month</li><li>New on the app</li><li>Jobs worth sharing this month</li><li>Events coming up</li><li>Campus corner: news from Covenant, UNILAG and Babcock</li><li>Your one task for the month</li></ol></div>
</div></div></section>

<section class="band" id="events" style="padding-top:8px"><div class="wrap">
 <p class="eyebrow">Ambassador events</p><h2 class="h2">Training, meetups and hands-on days</h2>
 <p class="sub" style="max-width:42rem">Some events are just for ambassadors, such as welcome calls and training. Others are open events we need you to help run and spread.</p>
 <div style="margin-top:24px">
  <div class="row-ev"><div class="date"><b>[00]</b><small>[Mon]</small></div><div><span class="tag am">Ambassadors only</span><span class="tag">Online</span><h3>New ambassador welcome call</h3><p>Meet the team, get your kit and ask anything.</p></div><a class="btn btn-line go" href="#apply">Join as an ambassador</a></div>
  <div class="row-ev"><div class="date"><b>[00]</b><small>[Mon]</small></div><div><span class="tag am">Ambassadors only</span><span class="tag">Online</span><h3>Ambassador training: sharing SHUN the right way</h3><p>What to say, what to avoid, and how to keep it safe and honest.</p></div><a class="btn btn-line go" href="#apply">Join as an ambassador</a></div>
  <div class="row-ev"><div class="date"><b>[00]</b><small>[Mon]</small></div><div><span class="tag">Open to all</span><span class="tag">Online</span><h3>CV and LinkedIn clinic</h3><p>A free session with mentors. Ambassadors help invite people and welcome them.</p></div><a class="btn btn-teal go" href="events.html">See event</a></div>
  <div class="row-ev" style="border-bottom:1px solid var(--line)"><div class="date"><b>[00]</b><small>[Mon]</small></div><div><span class="tag">Open to all</span><span class="tag">In person</span><h3>Campus meetup</h3><p>Hosted by campus ambassadors, with SHUN support.</p></div><a class="btn btn-teal go" href="events.html">See event</a></div>
 </div>
 <p style="margin-top:14px">{S('Sample events for layout. Dates and formats to be confirmed')}</p>
</div></section>

<section class="band" id="campus" style="padding-top:8px"><div class="wrap"><div class="campus">
 <p class="eyebrow">Campus ambassadors</p><h2 class="h2" style="max-width:16ch">SHUN, on your campus.</h2>
 <p style="max-width:44rem;margin-top:14px">Campus ambassadors are students who become the face of SHUN at their university. You lead a small team, run sign-up days and meetups, and link SHUN with student clubs and departments.</p>
 <ul class="does"><li>Run sign-up and download drives with your team</li><li>Host meetups, CV clinics and career talks with SHUN's help</li><li>Connect SHUN with student groups and departments</li><li>Collect feedback from students and send it to us</li><li>Share new jobs and events on campus</li><li>Report to a SHUN contact, with training and a kit</li></ul>
 <div class="campuses">
  <div class="c"><h3>Covenant University</h3><div class="loc">Ota, Ogun State</div><p>Campus ambassador applications open. {S('Confirm status')}</p></div>
  <div class="c"><h3>University of Lagos</h3><div class="loc">Akoka, Lagos</div><p>Campus ambassador applications open. {S('Confirm status')}</p></div>
  <div class="c"><h3>Babcock University</h3><div class="loc">Ilishan-Remo, Ogun State</div><p>Campus ambassador applications open. {S('Confirm status')}</p></div>
 </div>
 <p style="margin-top:22px">Not at one of these? Tell us where you study in the form below, and we will keep you in mind for the next campus. {S('Confirm campuses and how many leads per campus')}</p>
</div></div></section>

<section class="band" id="meet" style="padding-top:8px"><div class="wrap">
 <p class="eyebrow">Meet the ambassadors</p><h2 class="h2">The people sharing SHUN</h2>
 <div class="people">
  <div><div class="photo">Photo</div><h3>[Name]</h3><p>[Campus or city]</p></div>
  <div><div class="photo">Photo</div><h3>[Name]</h3><p>[Campus or city]</p></div>
  <div><div class="photo">Photo</div><h3>[Name]</h3><p>[Campus or city]</p></div>
  <div><div class="photo">Photo</div><h3>[Name]</h3><p>[Campus or city]</p></div>
 </div>
 <p style="margin-top:14px">{S('Only show ambassadors who have agreed to be named and pictured')}</p>
</div></section>

<section class="band" id="apply" style="padding-top:8px"><div class="wrap"><div class="kit">
 <div><h2>Become an ambassador</h2><p style="color:var(--ink-soft);margin:12px 0 0">A volunteer role with small perks: a monthly spotlight, SHUN merch, a data and airtime allowance, and a private jobs group.</p>
  <ul><li>You must be 18 or over</li><li>No follower minimum</li><li>Pick general or campus ambassador in the form</li></ul>
  <p style="margin:14px 0 0">{S('Confirm perks, amounts and time commitment with Mr Mayowa')}</p>
  <span class="draft" style="margin:12px 0 0">Form answers go to a private sheet: set up with the developer</span></div>
 <form onsubmit="return false">
  <div class="row"><input type="text" placeholder="Full name"><input type="email" placeholder="Email address"></div>
  <div class="row"><input type="text" placeholder="Country"><input type="text" placeholder="City"></div>
  <select><option>Which role?</option><option>General ambassador</option><option>Campus ambassador</option><option>Not sure yet</option></select>
  <input type="text" placeholder="University or organisation (optional)">
  <div class="row"><input type="text" placeholder="Main social platform"><input type="text" placeholder="Your username"></div>
  <textarea placeholder="Why would you like to be an ambassador, and how would you share SHUN?"></textarea>
  <label class="check"><input type="checkbox"><span>I am 18 or over.</span></label>
  <label class="check"><input type="checkbox"><span>I agree to SHUN contacting me about this application. See our <a href="#">privacy policy</a>.</span></label>
  <div><button class="btn btn-teal" type="submit">Send my application</button></div>
 </form>
</div></div></section>
'''
page('ambassadors.html','Ambassadors | SHUN (page mockup)','b',amb)

# ---------------- EVENTS & NEWS ----------------
def evrow(d,m,tags,t,p,btn='Open in the app'):
    return f'<div class="row-ev"><div class="date"><b>{d}</b><small>{m}</small></div><div>{tags}<h3>{t}</h3><p>{p}</p></div><a class="btn btn-teal go" href="home.html#download">{btn}</a></div>'
ev=f'''<section class="band" style="padding-top:28px"><div class="wrap">
 <p class="eyebrow">Events and news</p><h1 style="font-size:clamp(2.4rem,5vw,4rem);max-width:14ch;margin:0 0 18px">What is happening at <span class="mark">SHUN</span>.</h1>
 <div class="tabs"><a href="#upcoming">Upcoming events</a><a href="#news">News</a><a href="#past">Past events</a><a href="#host">Host an event</a></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="feature">
 <div class="big"><div class="photo">Launch day artwork</div><div class="in"><span class="tag am">Featured</span><span class="tag">Online and in person</span><h2>SHUN launch day</h2><p style="color:var(--ink-soft)">Thursday 4 March 2027. Join us as SHUN goes live, with talks, mentors and the first events in the app.</p><div class="btnrow"><a class="btn btn-amber" href="home.html#download">Get the app</a><a class="btn btn-line" href="#upcoming">See the programme</a></div><p style="margin-top:14px">{S('Programme, times and venues to be confirmed')}</p></div></div>
 <div class="side">
  <div class="card"><span class="tag">Event</span><h3>CV and LinkedIn clinic</h3><p style="margin:0;color:var(--ink-soft)">Free session with mentors during launch week.</p></div>
  <div class="card"><span class="tag">Webinar</span><h3>[Webinar title]</h3><p style="margin:0;color:var(--ink-soft)">[One line on who it is for.]</p></div>
  <div class="card"><span class="tag">Workshop</span><h3>[Workshop title]</h3><p style="margin:0;color:var(--ink-soft)">[One line on what you will do.]</p></div>
 </div>
</div></div></section>

<section class="band" id="upcoming" style="padding-top:0"><div class="wrap">
 <div style="display:flex;justify-content:space-between;align-items:end;flex-wrap:wrap;gap:16px"><div><p class="eyebrow">Upcoming</p><h2 class="h2" style="margin:0">Events you can join</h2></div>
 <div class="tabs"><a class="chip on" href="#upcoming">All</a><a href="#upcoming">Online</a><a href="#upcoming">In person</a><a href="#upcoming">Webinars</a><a href="#upcoming">Workshops</a><a href="#upcoming">Careers</a></div></div>
 <div style="margin-top:24px">
 {evrow('04','MAR','<span class="tag">Online</span><span class="tag">Launch</span>','Launch day livestream','Hear from Mr Mayowa and the team, and see the app.')}
 {evrow('[00]','[MON]','<span class="tag">Online</span><span class="tag">Careers</span>','CV and LinkedIn clinic','Bring your CV and get feedback from mentors.')}
 {evrow('[00]','[MON]','<span class="tag">Online</span><span class="tag">Webinar</span>','[Webinar title]','[One line description.]')}
 {evrow('[00]','[MON]','<span class="tag">In person</span><span class="tag">Workshop</span>','[Workshop title], [city]','[One line description.]')}
 </div>
 <p style="margin-top:12px;border-top:1px solid var(--line);padding-top:14px">{S('Sample listing. Only the launch date is confirmed. Events are registered for inside the app')}</p>
</div></section>

<section class="band" id="news" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">News</p><h2 class="h2">The latest from SHUN</h2>
 <div class="news" style="margin-top:22px">
  <a href="post.html"><time>[00 Month 2027]</time><span><span class="tag">Announcement</span></span><h3>SHUN is live: how to get started</h3></a>
  <a href="post.html"><time>[00 Month 2027]</time><span><span class="tag">Product</span></span><h3>New in the app: [feature name]</h3></a>
  <a href="post.html"><time>[00 Month 2027]</time><span><span class="tag am">Community</span></span><h3>Meet our first ambassador of the month</h3></a>
  <a href="post.html"><time>[00 Month 2027]</time><span><span class="tag">Partners</span></span><h3>[Partner name] joins SHUN</h3></a>
  <a href="post.html" style="border-bottom:1px solid var(--line)"><time>[00 Month 2027]</time><span><span class="tag">Press</span></span><h3>SHUN in the news: [outlet]</h3></a>
 </div>
 <p style="margin-top:12px">{S('Sample headlines for layout')}</p>
</div></section>

<section class="band" id="past" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">Past events</p><h2 class="h2">Catch up on what you missed</h2>
 <div class="posts"><div class="post"><div class="photo">Event photo</div><h3>[Past event title]</h3><p>Short recap and a link to the recording or photos.</p></div><div class="post"><div class="photo">Event photo</div><h3>[Past event title]</h3><p>Short recap and a link to the recording or photos.</p></div><div class="post"><div class="photo">Event photo</div><h3>[Past event title]</h3><p>Short recap and a link to the recording or photos.</p></div></div>
 <p style="margin-top:14px">{S('Fills up after launch')}</p>
</div></section>

<section class="band" id="host" style="padding-top:0"><div class="wrap">
 <div class="sub-strip"><div><h3>Want to host an event on SHUN?</h3><p>Mentors, employers, schools and community groups can list an event in the app. Our team approves it before it goes live.</p></div><div class="btnrow"><a class="btn btn-teal" href="partners.html">Partner with us</a><a class="btn btn-line" href="contact.html">Contact us</a></div></div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap"><div class="sub-strip"><div><h3>Never miss an event</h3><p>One short email with upcoming events and news.</p></div>{sub()}</div></div></section>
'''
page('events.html','Events and news | SHUN (page mockup)','ev',ev)

# ---------------- BLOG ----------------
def post(cat,t,p,who='SHUN team',d='[00 Month 2027]'):
    return f'<a class="post" href="post.html" style="text-decoration:none;color:inherit"><div class="photo">Cover image</div><span class="tag">{cat}</span><h3>{t}</h3><p>{p}</p><div class="by">{who} &middot; {d}</div></a>'
bl=f'''<section class="band" style="padding-top:28px"><div class="wrap">
 <p class="eyebrow">The SHUN blog</p><h1 style="font-size:clamp(2.4rem,5vw,4rem);max-width:15ch;margin:0 0 20px">Advice, stories and news for <span class="mark">young people</span>.</h1>
 <div class="tabs"><a class="chip on" href="#">All</a><a href="#">Careers</a><a href="#">Mentorship</a><a href="#">Jobs</a><a href="#">Student life</a><a href="#">Ambassador stories</a><a href="#">Product updates</a></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="feature">
 <a class="big" href="post.html" style="text-decoration:none;color:inherit"><div class="photo">Cover image</div><div class="in"><span class="tag am">Featured</span><span class="tag">Careers</span><h2>[Headline of the featured article goes here]</h2><p style="color:var(--ink-soft);margin:0">[Two lines that make you want to read it.]</p><div style="font-size:.85rem;color:var(--ink-soft);margin-top:14px">[Author] &middot; [00 Month 2027] &middot; 6 min read</div></div></a>
 <div class="side">
  <a class="card" href="post.html" style="text-decoration:none;color:inherit"><span class="tag">Mentorship</span><h3>[How to get the most from your first mentor call]</h3><div style="font-size:.82rem;color:var(--ink-soft)">[Author] &middot; 4 min read</div></a>
  <a class="card" href="post.html" style="text-decoration:none;color:inherit"><span class="tag am">Ambassador stories</span><h3>[Meet this month's ambassador]</h3><div style="font-size:.82rem;color:var(--ink-soft)">[Author] &middot; 5 min read</div></a>
  <a class="card" href="post.html" style="text-decoration:none;color:inherit"><span class="tag">Jobs</span><h3>[Five signs a job advert is a scam]</h3><div style="font-size:.82rem;color:var(--ink-soft)">[Author] &middot; 4 min read</div></a>
 </div>
</div></div></section>

<section class="band" style="padding-top:0"><div class="wrap">
 <p class="eyebrow">Latest</p><h2 class="h2">Fresh from the blog</h2>
 <div class="posts">
 {post('Careers','[How to write a CV when you have no experience]','[One-line summary of the article.]')}
 {post('Student life','[Balancing school, side projects and job hunting]','[One-line summary of the article.]')}
 {post('Mentorship','[What a mentor actually does, and does not do]','[One-line summary of the article.]')}
 {post('Jobs','[Where to find remote work from Nigeria]','[One-line summary of the article.]')}
 {post('Product updates','[What is new in SHUN this month]','[One-line summary of the article.]')}
 {post('Ambassador stories','[A day in the life of a campus ambassador]','[One-line summary of the article.]')}
 </div>
 <p style="margin-top:16px">{S('Sample titles and categories for layout. Olamide to plan the real editorial calendar')}</p>
 <div class="btnrow" style="margin-top:20px"><a class="btn btn-line" href="#">Load more articles</a></div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap"><div class="sub-strip"><div><h3>Get new articles by email</h3><p>Career advice, stories and news from SHUN, once or twice a month.</p></div>{sub()}</div>
<p style="margin-top:18px;color:var(--ink-soft)">Would you like to write for us? Mentors and ambassadors are welcome to pitch an article. <a href="contact.html" style="color:var(--teal);font-weight:600">Get in touch</a>. {S('Confirm we want guest posts')}</p></div></section>
'''
page('blog.html','Blog | SHUN (page mockup)','bl',bl)

# ---------------- POST ----------------
pt=f'''<section class="band" style="padding-top:28px"><div class="wrap"><div class="art">
 <p style="margin:0;font-size:.9rem"><a href="blog.html" style="color:var(--teal);font-weight:600">&larr; Blog</a></p>
 <p style="margin:18px 0 0"><span class="tag">Careers</span><span style="color:var(--ink-soft);font-size:.9rem">6 min read</span></p>
 <h1>[Article headline goes here, in plain words]</h1>
 <p style="font-size:1.25rem;color:var(--ink-soft)">[A one or two sentence introduction that tells the reader what they will get from the article.]</p>
 <p style="font-size:.92rem;color:var(--ink-soft)">By [Author name] &middot; [00 Month 2027]</p>
 <div class="photo">Cover image</div>
 <p>[Article body. Short paragraphs, plain language, written as one person talking to another.]</p>
 <h2>[A clear subheading]</h2>
 <p>[More body text. Add examples from real SHUN mentors and users, with their permission.]</p>
 <blockquote>"[A pull quote from a mentor or young person.]"</blockquote>
 <h2>[Another subheading]</h2>
 <p>[Closing paragraph with one clear next step, such as finding a mentor in the app.]</p>
 <div class="btnrow"><a class="btn btn-amber" href="home.html#download">Find your mentor in the app</a></div>
 <div class="author"><div class="photo">Photo</div><div><b>[Author name]</b><br><span style="color:var(--ink-soft);font-size:.92rem">[One line about the author.]</span></div></div>
 <p style="margin-top:18px">{S('Sample article layout. Real articles need an author, a cover image and a quick fact check')}</p>
</div></div></section>
<section class="band" style="padding-top:0"><div class="wrap"><p class="eyebrow">Keep reading</p><h2 class="h2">More from the blog</h2>
 <div class="posts">{post('Mentorship','[Related article title]','[One-line summary.]')}{post('Jobs','[Related article title]','[One-line summary.]')}{post('Careers','[Related article title]','[One-line summary.]')}</div></div></section>
<section class="band" style="padding-top:0"><div class="wrap"><div class="sub-strip"><div><h3>Get new articles by email</h3><p>Career advice, stories and news from SHUN.</p></div>{sub()}</div></div></section>
'''
page('post.html','Article | SHUN (page mockup)','bl',pt)

# ---------------- GLOBAL NAV/FOOTER ----------------
pages={'home.html':'','youngpeople.html':'y','mentors.html':'m','employers.html':'e','partners.html':'p','about.html':'a','safety.html':'','contact.html':'c','ambassadors.html':'b','events.html':'ev','blog.html':'bl','post.html':'bl'}
for f,a in pages.items():
    s=apply_global(f,a)
    home=(f=='home.html')
    s=re.sub(r'<div class="foot-links">.*?(?=\s*</div>\s*<div class="copy">)',lambda m:foot_links(home),s,count=1,flags=re.S)
    open(f,'w',encoding='utf8').write(s)
    print(f,len(s)//1024,'KB')
