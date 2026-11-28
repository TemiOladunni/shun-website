# SHUN website

Multi-page marketing and content website for the SHUN app (youth mentorship, jobs, events and community). Launch: Thursday 4 March 2027. Built as clickable HTML mockups for AxiaDev to replicate and connect.

## Pages (in `site/`)

| File | Page | Status |
|---|---|---|
| home.html | Home | Mockup done |
| youngpeople.html | Start here: goal-based guide, this week on SHUN | Reworked as content page |
| mentors.html | Mentors: directory preview, categories, stories, how to mentor | Reworked as content page |
| employers.html | Jobs and hiring: jobs of the week plus how to post | Reworked as content page |
| partners.html | Partners: logos, stories, ways to partner, kit form | Reworked as content page |
| ambassadors.html | Ambassadors hub: spotlight, Digest, events, apply | Mockup done |
| campus.html | Campus ambassadors and Campus Leads: semester programme for students (18+), public campuses first | Mockup done, needs sign-off on perks and pilot campuses |
| events.html | Events and news | Mockup done |
| blog.html | Blog index | Mockup done |
| post.html | Blog article template | Mockup done |
| about.html | About | Mockup done |
| safety.html | Safety and community rules | Mockup done, needs legal review |
| contact.html | Contact and support (includes quick FAQ) | Mockup done |

Still to build: full FAQ, Privacy policy, Terms, thank-you pages, Press, Pitch challenge (held until budget and rules are agreed).

## Navigation

Top nav: For young people, Get involved (dropdown: For mentors, For employers, For partners, Ambassadors, Campus Leads), Events and news, Blog, About, Contact, plus the Get the app button. Everything else is in the footer.

## Design tokens

Teal `#0C5D56`, deep teal `#083F3A`, amber `#FFB000`, paper `#F6F8F7`, ink `#12201D`. Rubik 700/800 for headings, Inter for body. 22px cards, amber pill buttons.

## Draft tags

Yellow "draft" tags mark content that is not confirmed. Search `class="draft"` to list them. Remove each tag once the content is approved. Main open items: support email, partner and job-post cost (no pricing on the site until agreed), founder text and team photos, ambassador perks and amounts, campus list, sample events, blog titles, legal review of the community rules.

## Rules for copy

British/Nigerian English. Plain, human wording. No pricing, ownership or money-making claims. Never invent quotes for Mr Mayowa. Ambassadors and pitch contest entrants must be 18 or over. The app is for ages 16 and over.

## Developer notes

- Forms (partner kit, ambassador application, contact, newsletter and Digest sign-up) are visual only and need connecting. Responses should go to a private sheet or the mailing tool.
- Events are registered for inside the app. The site only lists them.
- The nav dropdown uses CSS only (hover and focus).
- `tools/` holds the scripts used to generate the newer pages and screenshot them. They are for reference and are not needed to run the site.

## Ambassador roles (draft decisions)

Three roles: general ambassadors (18+, in or out of school, anywhere); campus ambassadors (students, campus-focused, members of a campus team); Campus Leads (2 to 3 per campus, lead the campus team). Campus programme: semester cohorts of 4 to 6 months, students 18+ enrolled. Returning people confirm with a short form and get first choice of their place; each campus has a set number of places, with at least one kept for a new applicant; Leads move to an alumni role after two semesters (all draft). , three squads (Community and Spaces, Campus events, Content and social), at least one event per campus each semester, tracked invite codes, monthly masterclasses and a Demo Day. Public universities and polytechnics only at first; private universities later. Perks, amounts, pilot campuses and who signs references are all marked draft.

## Hosting on Netlify

No build step. `netlify.toml` publishes the `site` folder. `site/_redirects` makes the main address open `home.html`. The config also sends a noindex header so the drafts stay out of search engines; remove it at launch. When the developer builds the real site, rename `home.html` to `index.html`.

## Navigation behaviour

The header is sticky on every page and never scrolls away. Below 960px it becomes a menu button with a full-width panel. A back-to-the-top button appears after scrolling about 500px. Anchor links leave room for the sticky header.
