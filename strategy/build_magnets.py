import html
# (name, what the reader gets, why it is worth it, format, status)
G=[
("LAW 1 · ATTENTION: what creates value",
 "Everything scales except your attention. Value here = hours and focus given back.",[
("Attention rules for your agent","One file your agent obeys. When to interrupt, when to batch, max messages a day, quiet hours, result first, max 3 decisions.","Your agent stops wasting your day. The reader feels it within 24 hours.","Copy-paste file","EXISTS in Ed's setup (KERNREGEL). Needs cleaning for others"),
("The interrupt budget","Three lanes: now, today, this week. The agent sorts everything into a lane and sends only lane 1 at once.","Ends the constant ping. One decision, three lanes.","Prompt","NEW"),
("The 30-second report format","A template for every agent report. Result first, max 6 lines, one picture, 3 yes/no decisions at the end.","Reports you actually read. Fixes the 14-page PDF problem.","Template","EXISTS as Ed's rule"),
("7-day attention audit","The agent reads your calendar and screen time export. It returns where your hours went and the 3 things to cut.","A mirror in 10 minutes. Read-only, so it is safe.","Prompt + sheet","NEW"),
("Decision inbox","Agent collects all open decisions into one daily list. Yes, no, or later.","One place to decide, once a day.","Prompt","NEW"),
("Notification kill list","20 items to switch off today, ranked by attention they cost.","Quick win. Shareable.","One page","NEW"),
("Your autonomy curve","Count messages to your agent per week. Compare with Ed's real curve: a message every 3.3 minutes in March, 96% of sessions autonomous by July.","Real data to benchmark against. Nobody else has it.","Sheet + chart","DATA EXISTS in the book"),
("Attention price tag","Calculator: hours a week an agent can take over, what they are worth, what they cost.","Makes the case to a boss or a partner.","Web page","NEW"),
("Meeting to notes in one step","Agent turns a transcript into decisions, owners, dates.","Saves an hour a day. Ed has a working skill.","Prompt","SKILL EXISTS"),
]),
("LAW 2 · FRICTION: what creates value",
 "When everything is easy, people lose the ability to judge. Value here = skills kept, body used.",[
("Can you still judge?","Monthly 10-minute quiz. Your agent asks you 5 hard questions in your own field, you answer first, then it scores you.","Early warning against fading skill. Judging the agent's work stays possible.","Prompt","NEW (lead magnet candidate, ties to the B2B skill check)"),
("Keep one by hand","A card with the question: which one task stays manual this quarter? Includes a pick list per profession.","Simple. Remembered. Spreads.","One page","NEW (line is in Ch. 5)"),
("Your view first","Habit card: write your answer before you ask the AI. 3 lines of template.","Stops the silent hand-over of thinking.","Card","EXISTS as habit"),
("The friction menu","20 chosen frictions (run, hike, write by hand, cold, cook, carry) with time, effort, and what each trains.","Practical, visual, personal. Photos from Ed's runs.","Poster","NEW"),
("The break calculator","More intense work needs longer breaks. Enter your hours of deep work, get a break plan.","Ed's rule from Ch. 6 as a tool.","Web page","NEW"),
("Output review checklist","5 questions to judge anything an agent hands you, even outside your field.","Directly useful on day 1. Needs the judgment skill.","Checklist","NEW"),
("The deskilling study, one page","What the 2025 PNAS trial found with pupils, in plain words, and what to do.","Credible. Source named. Do not claim more than it shows.","One page","SOURCE EXISTS (Bastani et al. 2025)"),
("Friction Club host kit","How to start a Saturday dot in your city. Route, welcome line, after-coffee rule.","Turns readers into hosts. This is the community.","PDF","DRAFT in club/"),
("Trail day for a team","One page: plan a day of chosen friction for your team. Agenda, route, debrief questions.","Doubles as the company lead.","PDF","NEW"),
]),
("LAW 3 · DIRECTION: what creates value",
 "Machines bring the wind. You name the port. Value here = clarity, decisions, a destination.",[
("Place your dot (First 10)","10 minutes offline, one thing, one decision, then brief your agent. 7-day challenge.","The simplest magnet. A daily practice with a symbol.","Challenge + card","DRAFT, untested on others"),
("The port brief","One page. What do I want by when, what would make it wrong, what is the first move. The agent gets the brief, not the question.","Better results from any agent, immediately.","Template","NEW"),
("2035 press release","Write the future as news. The agent then attacks it. Book Step 1.","Already built. Strong in the first 10 minutes.","Prompt","EXISTS in the book"),
("Decision log","A simple log: date, decision, why, what I expect. Reviewed every Sunday.","Builds the habit and the proof.","Sheet","NEW (maps to the ladders)"),
("Invert it","Munger prompt: what guarantees this plan fails? The agent lists it, you rank it.","Direct quality check on any plan.","Prompt","NEW"),
("Quarterly direction interview","The agent interviews you for 20 minutes, then writes your next-quarter port in one page.","A coach in a prompt.","Prompt","NEW"),
("OKR to agent briefs","Paste your OKRs. The agent turns each KR into a brief for a role.","Connects strategy with agents.","Prompt","NEW"),
("30 direction questions","A deck of cards. One per day.","Retellable. Printable. Good for events.","Card deck","NEW"),
]),
("THE PAPER AND BOOK: what creates value across the six steps",
 "The book already has six hands-on steps. Each can stand alone.",[
("The Six Steps pack","Each step as its own prompt card with the result you get. Awareness to Translation.","The book becomes a path. Each card is a reason to come back.","Six cards","EXISTS inside the book, extract"),
("A.G.E.N.T. self-check","12 questions, 3 minutes. Shows where you stand on each letter, and the next step.","Personalized. Highest share-value.","Quiz page","NEW"),
("The book as your coach","Give the book to your agent. It interviews you, picks the chapter you need, and walks you through it.","Unique. The book becomes an agent skill.","File + prompt","NEW (agent-readable book is a strong GEO asset)"),
("Data perimeter checklist","One page: what goes in, what comes out, what stays read-only. From Chapter 3.","Removes the main fear. Useful for security teams.","One page","EXISTS in Ch. 3, extract"),
("Read-only first experiments","Five safe first experiments with permissions listed. Step 3.","Gets the reader started without risk.","PDF","EXISTS in Step 3, extract"),
("Quality gate library","10 ready quality gates. Agent checks its own work before you see it.","Fewer back-and-forths. Ch. 4 tip.","Prompt pack","NEW"),
("Role brief template","Responsibility holder, not task executor. One page per role.","The core of Nomination. Useful for companies.","Template","EXISTS in Ch. 5, extract"),
("Cost sheet","What agents cost per month. Guard rails. Ch. 3 cost layer.","Answers the first question every boss asks.","Sheet","EXISTS in Ch. 3, extract"),
("Ed's real setup, copyable","The starter files: agent persona, skill list, cron ideas. Marked what to change.","Highest value of all. The reader copies a working system.","Files","SETUP PAGE EXISTS (/setup), needs packaging"),
("The 30-day field log","Ed's 281-day experiment as a daily template for the first 30 days.","Evidence for the reader and for us.","Sheet","NEW"),
("One-page picture","Laws as ground truth, AGENT as path. Poster.","Shareable. Fits the reel.","Image","IN DRAFT"),
("Weekly idea via your agent (Follow)","Reader's agent fetches one new idea every Friday and messages the reader.","The owned audience without email.","Feed","DESIGN EXISTS (follow/)"),
]),
]
RANK=[
("1","Attention rules for your agent","Ed uses it every day. Fastest proof."),
("2","Can you still judge?","Unique. Feeds the B2B lead."),
("3","Place your dot (First 10)","Simple, 7-day challenge, symbol."),
("4","A.G.E.N.T. self-check","Personal, shareable."),
("5","The book as your coach","Turns the book into a tool."),
]
def e(s): return html.escape(s)
h='''<!doctype html><html><head><meta charset=utf-8><style>
@font-face{font-family:G;src:url(file:///root/.fonts/EBGaramond-VF.ttf)}
@font-face{font-family:M;src:url(file:///root/.fonts/JetBrainsMono-Medium.ttf)}
@page{size:1080px 1528px;margin:0}
*{margin:0;box-sizing:border-box}
body{width:1080px;background:#FAF8F4;color:#1C1A17;font-family:G;padding:50px}
h1{font-size:76px;line-height:1;font-weight:700}.dot{color:#D64E12}
.sub{font-family:M;font-size:21px;color:#6b665d;margin:12px 0 18px}
.rule{font-size:30px;line-height:1.2;border:4px solid #1C1A17;border-radius:14px;padding:20px 24px;margin:10px 0}
.rk{display:flex;gap:16px;font-size:29px;line-height:1.2;margin:10px 0;break-inside:avoid}.rk b{font-family:M;color:#D64E12;font-size:30px}
.g{font-family:M;font-size:23px;letter-spacing:.04em;margin:34px 0 8px;border-bottom:3px solid #1C1A17;padding-bottom:8px;break-after:avoid}
.gl{font-size:26px;line-height:1.2;margin-bottom:6px;color:#3a3732;break-after:avoid}
.c{padding:14px 0 16px;border-bottom:1px solid #d9d4c9;break-inside:avoid}
.top{display:flex;gap:14px;align-items:flex-start;justify-content:space-between}
.n{font-size:34px;font-weight:700;line-height:1.05}
.f{font-family:M;font-size:16px;padding:4px 10px;border-radius:8px;border:2px solid #1C1A17;white-space:nowrap;margin-top:4px}
.l{font-size:26px;line-height:1.2;margin-top:6px}
.v{font-size:26px;line-height:1.2;margin-top:6px}.v b,.st b{font-family:M;font-size:16px;font-weight:500;color:#6b665d;letter-spacing:.05em}
.st{font-family:M;font-size:16px;color:#6b665d;margin-top:6px}
</style></head><body>
<h1>Lead magnets<span class=dot>.</span></h1><div class=sub>AGENTIC LIVING · PAPER, BOOK AND THE THREE LAWS · 13 DEC 2026</div>
<div class=rule><b>The test for every magnet:</b> the reader's agent can use it in under 10 minutes and the reader sees a result. Then the page says: have your agent follow us.</div>
<div class=g>START WITH THESE FIVE (cheapest test first)</div>'''
md='# Agentic Living: lead magnets for the paper, book and the three laws (2026-12-13)\nTest for every magnet: the reader\'s agent can use it in under 10 minutes and the reader sees a result. Then: have your agent follow us. Status words: EXISTS (in a file or the book), NEW (idea only), DRAFT.\n\n## Start with these five\n'
for n,t,w in RANK:
    h+=f'<div class=rk><b>{n}</b><div><b style="color:#1C1A17;font-family:G;font-size:31px">{e(t)}.</b> {e(w)}</div></div>'
    md+=f'{n}. {t}. {w}\n'
tot=0
for g,intro,items in G:
    h+=f'<div class=g>{e(g)}</div><div class=gl>{e(intro)}</div>'; md+=f'\n## {g}\n{intro}\n'
    for n,l,v,f,st in items:
        tot+=1
        h+=f'<div class=c><div class=top><div class=n>{e(n)}</div><div class=f>{e(f)}</div></div><div class=l>{e(l)}</div><div class=v><b>VALUE </b>{e(v)}</div><div class=st><b>STATUS </b>{e(st)}</div></div>'
        md+=f'\n### {n} ({f})\n- You get: {l}\n- Value: {v}\n- Status: {st}\n'
h+='</body></html>'
md+='\n## Rules from the files that still apply\n- Evidence: say only what the source shows (the PNAS trial, Ed\'s own data).\n- Numbers like "100 founders" need checking before any public use.\n- Gate before scaling: 100 visitors a week, 25 agents following, 60% kept, 30% spread.\n'
open('lead-magnets.html','w').write(h); open('lead-magnets-2026-12-13.md','w').write(md)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1528}); pg.goto('file:///root/.openclaw/workspace/agentic-living/strategy/lead-magnets.html'); pg.wait_for_timeout(800)
    pg.pdf(path='lead-magnets-2026-12-13.pdf',width='1080px',height='1528px',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'}); b.close()
print(tot)
