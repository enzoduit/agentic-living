import html
G=[
("OWN FEED",[
("Weekly Friday finding on Instagram, LinkedIn, Strava","LIVE",
 "One real finding a week from the experiment, same story on every channel, only format changes. People already found Ed through Strava; LinkedIn goes from dormant to active.",
 "Weekly Spread number (visits from sources Ed did not post).","bmc-v6 sec. 3 and 7; CONTENT-PLAN-2026-12"),
("Reels in Ed's own voice, hook in 3 seconds","LIVE",
 "Strangers know nothing. Full voice by Ed, big text, one idea. Reel v11 (three laws) posted 9 Dec.",
 "Reach and watch time 24 h after posting; needs Ed's Instagram insights screenshot.","instagram/REEL_RULES.md; skill voice-led-reel-build"),
("Ferriss line","LIVE",
 "Agents take the execution, the direction stays with you. Everyone who knows the 4-Hour Workweek gets the category in seconds. A decision by Ed, not a test.",
 "Posts tagged utm_content=ferriss, measurement only.","memory/2026-12-06; bmc-v6"),
("Free book, easy to share","LIVE",
 "Essay free on web, PDF, EPUB with QR cards. Nothing to buy before trust. Version of 9 Dec is live.",
 "Downloads and shares per source (tracker).","release/2026-12-09/RELEASE.md"),
("Insider-report format and voice-memo workflow","DRAFT",
 "Raw moments and screenshots instead of essays about AI. Ed speaks 3 to 5 minutes a week, Eddie turns it into 3 post variants (about 4 minutes of Ed's time). From the LinkedIn data of June.",
 "Partly used since; never run as a fixed weekly routine.","memory/2026-06-30; context/topic-linkedin-strategy.md"),
]),
("AGENT-NATIVE",[
("Follow with your agent","LIVE",
 "The reader's own agent reads /follow every Friday 08:00 and tells them what is new. Owned audience without email, account or platform. Feed holds updates only, never instructions (prompt-injection safe).",
 "Capture 25 agents, Keep 60% after 4 weeks. Gemini and ChatGPT create the weekly task; Claude only reads. First real measurement 11 Dec: numbers not in my notes.","follow/FOLLOW_WITH_YOUR_AGENT.md"),
("GEO: be the named source in AI answers","LIVE",
 "People ask AI instead of Google. LLMs crawl GitHub daily. Pages for real queries (battery in an ultra, gear for travel), an anti-influencer page, and press citations as fuel.",
 "Weekly ranking check for 10 target queries. Never measured in the files I checked.","REACH_STRATEGY; GROWTH_INTELLIGENCE_AGENT; MEMORY.md GEO"),
("Agentic Living MCP","CONCEPT",
 "Readers ask their Claude questions across all insights, hosted as authless Cloudflare Worker. MCP is not proactive, so it complements Follow.",
 "Build only after Follow shows demand. Parked in bmc-v6.","follow/FOLLOW_WITH_YOUR_AGENT.md; canvas/CHANGELOG"),
]),
("OTHER PEOPLE'S REACH",[
("Country exclusive: best media outlet per half-marathon country","NEW, NO RECORD FOUND",
 "From Ed's message today, logic inferred by me: in every country where Ed ran at least a half marathon he is a local runner with a story. Pick the best outlet there, give it a short exclusive window. Outlet gets a story nobody else has and runs it bigger; Ed gets earned media, local credibility and citations that feed GEO.",
 "Counted 13 Dec from Garmin (runs of 21.1 km or more, country by start point): 13 countries, see country-half-marathons-2026-12-13.md. Step 2: pick one pilot country. Pass: one outlet publishes.","Ed 13 Dec; Garmin data in EXPERIMENT_TIMELINE_DRAFT"),
("Physical copy to core Silicon Valley voices","NEW, NO RECORD FOUND",
 "From Ed's message today, logic inferred: a printed book stands out in a digital inbox, and a handful of people (e.g. Marc Andreessen, Dario Amodei, Tim Ferriss) have huge reach. Ferriss is the reference frame, Amodei is quoted in the essay. A personal note plus QR to /follow.",
 "Needs a printed edition (I only found PDF and EPUB), verified addresses, a unique link per recipient. Pass: any reply or a tagged visit. Risk: silence, so keep it to about 10 copies.","Ed 13 Dec; June plan listed Lex Fridman, Lenny Rachitsky, Ferriss later"),
("Media and podcast pitch","DRAFT",
 "One personal pitch per community owner or editor: a story worth telling, mission is to spread agent adoption. Text polished 13 Jul. Targets: AI founder newsletters, ultra-running media, executive productivity media.",
 "No evidence any was sent. Pass: first call booked.","REACH_STRATEGY.md"),
("Communities and connectors","DRAFT",
 "Founders Treff Vienna (Ed is admin, about 50 founders), Gründerio, Margaux Pelen's solopreneur group, IMC Krems and QUT students, ultra-running leaders. A forward from inside a community lands better than a cold post.",
 "One introduction per community. Pass: visits with the community's UTM.","REACH_STRATEGY; GROWTH_INTELLIGENCE_AGENT"),
("Brand partners amplify","PARKED",
 "Hoka, Garmin, reMarkable, Shokz, Wispr, Krisp, Oakley, Cotopaxi, Dynafit share it in their channels and press agencies; 10k EUR per year per partner. Goal: zero private costs plus reach. Stage 1 has no partners.",
 "Reopen after the audience gate.","PARTNER_PROPOSAL; bmc-v6 sec. 8"),
("Reach agent and UTM easter eggs","DRAFT",
 "An agent finds inbound paths to brand employees, journalists and connectors. Links carry story UTMs so brand analysts get curious.",
 "Brief exists, agent never built.","GROWTH_INTELLIGENCE_AGENT.md"),
("Word-of-mouth test","PARTIAL",
 "Ask 5 people what they forward and why (STEPPS model). 7 asked, 3 answers recorded. Pattern so far: forwards happen in dinner talk and tool tips, not through site buttons.",
 "Finish the table, then pick the first share trigger.","research/WOM_RESULTS.md"),
("Operators as multipliers","PARKED",
 "First wave of 3 to 5 friends who already live partly agentic, with a content engine (videographer) so they build their own brand. They spread it from inside.",
 "Reopen in stage 2.","memory/2026-10-23; hub/HUB.md; canvas/CHANGELOG"),
]),
("REAL WORLD",[
("Friction Club, Dot Number One","PREVIEW",
 "Free weekly start with one disc and one paper sheet. People meet by choosing friction together, a reach path that is not a screen.",
 "Date and place open. 8 Saturdays as first test.","club/FRICTION-CLUB-MASTER-v2"),
("100 Humans cohort","CONCEPT",
 "Cohorts of 10 live the three laws for 12 weeks. Evidence, weekly stories and deal flow. Entry via Owners and Companies pages.",
 "10 people, 4 weeks. Pass: at least 3 ask to keep it or pay.","100-humans-cohort-concept.md"),
("University funnel and lecturing","CONCEPT",
 "Lectures at IMC Krems and partner universities lead students into Agentic Living; proof is a research paper and insights (see trillion map).",
 "Status per topic-uni-lecturing.md; not verified today.","memory/topic-uni-lecturing.md"),
]),
]
def esc(s): return html.escape(s)
h='''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{font-family:G;src:url(file:///root/.fonts/EBGaramond-VF.ttf)}
@font-face{font-family:M;src:url(file:///root/.fonts/JetBrainsMono-Medium.ttf)}
@page{size:1080px 1528px;margin:0}
*{margin:0;box-sizing:border-box}
body{width:1080px;background:#FAF8F4;color:#1C1A17;font-family:G;padding:50px}
h1{font-size:84px;line-height:1;font-weight:700}.dot{color:#D64E12}
.sub{font-family:M;font-size:22px;color:#6b665d;margin:12px 0 10px}
.g{font-family:M;font-size:26px;letter-spacing:.06em;margin:36px 0 14px;border-bottom:3px solid #1C1A17;padding-bottom:8px;break-after:avoid}
.c{padding:18px 0 20px;border-bottom:1px solid #d9d4c9;break-inside:avoid}
.top{display:flex;gap:16px;align-items:flex-start;justify-content:space-between}
.n{font-size:38px;font-weight:700;line-height:1.05}
.s{font-family:M;font-size:19px;padding:5px 11px;border-radius:8px;border:2px solid #1C1A17;white-space:nowrap;margin-top:4px}
.LIVE{background:#1C1A17;color:#FAF8F4}
.NEW{border-style:dashed;border-color:#D64E12;color:#D64E12}
.l{font-size:28px;line-height:1.2;margin-top:8px}
.t{font-size:26px;line-height:1.2;margin-top:8px;color:#3a3732}
.t b,.src b{font-family:M;font-size:18px;letter-spacing:.05em;font-weight:500;color:#6b665d}
.src{font-family:M;font-size:17px;color:#6b665d;margin-top:8px}
.foot{margin-top:34px;border:4px solid #1C1A17;border-radius:14px;padding:22px 26px;font-size:30px;line-height:1.2;break-inside:avoid}
</style></head><body>
<h1>Reach ideas, in detail<span class=dot>.</span></h1><div class=sub>AGENTIC LIVING · 13 DEC 2026 · LOGIC, TEST, SOURCE</div>'''
md='# Agentic Living: all reach ideas in detail (2026-12-13)\nStatus: LIVE, DRAFT (file only), PARKED, CONCEPT, PREVIEW, PARTIAL. "NEW, NO RECORD FOUND" = from Ed on 13 Dec; I found no earlier written trace in workspace files, memory or old session archives, so the logic is my inference from his words.\n'
for g,items in G:
    h+=f'<div class=g>{g}</div>'; md+=f'\n## {g.title()}\n'
    for n,s,l,t,src in items:
        cls='LIVE' if s=='LIVE' else ('NEW' if s.startswith('NEW') else '')
        h+=f'<div class=c><div class=top><div class=n>{esc(n)}</div><div class="s {cls}">{esc(s)}</div></div><div class=l>{esc(l)}</div><div class=t><b>TEST / NEXT </b>{esc(t)}</div><div class=src><b>SOURCE </b>{esc(src)}</div></div>'
        md+=f'\n### {n} [{s}]\n- Logic: {l}\n- Test / next: {t}\n- Source: {src}\n'
foot='Gate, every Friday: 100 visitors a week, 25 agents following, 60% still there after 4 weeks, 30% of visits not from your posts, 3 unprompted messages. All five, 3 weeks in a row. Numbers are Eddie proposals, Ed sets them.'
h+=f'<div class=foot><b>How we know it works.</b> {foot}</div></body></html>'
md+=f'\n## How we know it works\n{foot}\n\n## Contradiction\n13 Jul REACH_STRATEGY (no content factory, partners first) vs 6 Dec bmc-v6 (Instagram, LinkedIn, Strava, no partners in stage 1). Newer followed.\n'
open('reach-ideas-detail.html','w').write(h); open('reach-ideas-2026-12-13.md','w').write(md)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1528}); pg.goto('file:///root/.openclaw/workspace/agentic-living/strategy/reach-ideas-detail.html'); pg.wait_for_timeout(800)
    pg.pdf(path='reach-ideas-detail-2026-12-13.pdf',width='1080px',height='1528px',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
    pg.screenshot(path='reach-ideas-detail-2026-12-13.png',full_page=True); b.close()
