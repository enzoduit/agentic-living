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
("The quarterly lock-away kit (2 days, one friend)","Ed's ritual since Q1 2019: 2-3 days offline with one trusted person, only OKRs, end with a signed page. The kit: agenda in 5 steps (draft together, final OKRs, one line on the driver behind each objective, archive, template), the questions, the signing page. Built from Ed's real first OKR pages (handwritten, St. Gallen, Q1 2019). Friend stays anonymous.","Strongest story in Direction. Anyone can copy it this quarter. Needs no agent, but the agent can prepare the pages and the archive.","Kit + story","STORY CONFIRMED (2019 file, Ed 1 and 11 Dec); kit NEW"),
("The lock-away map: 9 places in 7 years","A one-page timeline of where Ed and his friend locked themselves away: St. Gallen (Jul 2019), Innsbruck (Oct 2019, Mar 2020), Berlin (Jul 2022), Zell (Oct 2022, Jul 2025), Klosterneuburg (Dec 2022), Zollikon (Oct 2023, Oct 2026). Readers add their own place. Folder names from Ed's Drive; Ed's location list sheet could not be read (check).","Proof of a habit, not a claim. Shows that the place is a choice and the rhythm is what counts. Shareable, and readers copy the idea: pick a place for next quarter.","One page (map or timeline)","DATA FROM DRIVE FOLDERS; Ed to confirm list"),
("Seven years of objectives, one page","Ed's own objectives from the 2019 handwritten page to the Q3 2026 deck, side by side: the identity objectives stay (Early Adopter, Global Personality), the key results change. Only Ed's own objectives, no third parties.","Shows compounding better than any argument: 'from get a new gadget (2022) to an agent operating system (2026)'. Readers see what a 10-year north star looks like in quarters.","One page","DATA EXISTS (decks 2022-2026); Ed OK for his own objectives given 13 Dec"),
("From gadget to agent OS: the Early Adopter ladder","Ed's one objective across 8 years, quarter by quarter: new gadget, data decisions, 5 agent services, Trillion Plan Q1 of 40, OpenClaw operating system. Reader fills the same ladder for their own objective.","A concrete example that an objective is a direction and key results are steps. Directly copyable.","Template + example","DATA EXISTS (decks)"),
("The OKR review page (look back first)","Every quarter starts with a review of the last one: what worked, what we learned, what we change, then the next OKRs. From Ed's Q4 2025 and Q3 2026 decks: review slide first, then objectives.","The step most people skip. Makes OKRs a learning loop. Agent can prefill it from your notes.","Template + prompt","DATA EXISTS (decks)"),
("Guiding question per year","One question that steers the year, e.g. Ed's Q2 2024: How can I leverage technology to speed up my progress and impact? Pick yours, test every OKR against it.","Simple, quotable, 5 minutes. Good Law 3 magnet.","Card","DATA EXISTS (2024 decks)"),
("OKR Club starter (circle of trusted people)","Ed's own brainstorm: start with your own circle, share with trusted parties for accountability, standard OKR format, auto-generated quarter report to share with friends, planned retreats, matching people with similar ambition. A one-page how-to to start a 3-person circle.","Turns the lock-away from one pair into a community. Fits Friction Club and Law 3.","PDF + prompt","BRAINSTORM EXISTS (OKR Club doc); product NEW"),
("OKRs for a team: the leader version","How Ed sets OKRs for the leaders he supports: foundational OKRs for each, a CFR check-in based on past completed commitments, a Telegram topic per person with the agent tracking. No names.","Answers how do I do this with my team. Links to the agent as tracker.","Template + prompt","DATA EXISTS (okrs/2026-Q4-ed.md); no names"),
("10-year north star to this quarter","One page. North star (2035 press release), then this year, then this quarter, then one number. Example: 100 people in 8 years = 3 per quarter.","Takes the 2035 exercise one step further to action.","Template","NEW (from Ed's Trillion example)"),
("OKR starter with your agent","Tell your agent your objective in one story. It proposes 3-7 key results. You pick and sharpen. Ed: AI is good at framing OKRs because it knows the context.","Result in 15 minutes, a real OKR page.","Prompt","NEW"),
("The CFR check-in card","Weekly or bi-weekly, 5 minutes: what is done, what holds you back, do we change anything. The agent runs it and logs it.","Keeps OKRs alive after the planning day.","Card + prompt","NEW"),
("Write it, share it, sign it","One-page pledge: objective, key results, name of the witness, signature line.","Ed: probability rises with each step. Printable and shareable.","Printable","NEW"),
("Objectives with no end date","Pick 3-7 identity objectives (who I want to be). Only the key results change each quarter. Ed's six as an example.","A different way to set direction. Pulls for years: Ed's 'global personality' took seven years to show up.","Template + example","NEW"),
("Team-size time machine","Compare building something with 10 developers in 2018 against 1 person and an agent today. What would you build with the saved capacity? Ed's story: 1 developer does the work of about 10 to 40.","Makes Law 3 concrete: when building is cheap, deciding what to build is the value.","Story + prompt","STORY EXISTS (Ed, June 2026 calls); details to confirm"),
("2035 press release (10-year vision)","Write the future as news dated 14 Dec 2035: headline a 12-year-old gets, dateline, summary, the dark ages before, the quote. The agent then attacks it. Amazon Working Backwards method.","Strong in the first 10 minutes. Gives a 10-year direction in one page. Course students used it.","Template + prompt","EXISTS: live method page with example, plus book Step 1"),
("Decision log","A simple log: date, decision, why, what I expect. Reviewed every Sunday.","Builds the habit and the proof.","Sheet","NEW (maps to the ladders)"),
("Invert it","Munger prompt: what guarantees this plan fails? The agent lists it, you rank it.","Direct quality check on any plan.","Prompt","NEW"),
("Quarterly direction interview","The agent interviews you for 20 minutes, then writes your next-quarter port in one page.","A coach in a prompt.","Prompt","NEW"),
("OKR to agent briefs","Paste your OKRs. The agent turns each KR into a brief for a role.","Connects strategy with agents.","Prompt","NEW"),
("30 direction questions","A deck of cards. One per day.","Retellable. Printable. Good for events.","Card deck","NEW"),
]),
("FROM THE UNIVERSITY COURSE (IMC Krems 2025 and 2026, QUT Brisbane 2026)",
 "Tested with real students. Each piece already has a page, a prompt or a slide. Most only need to be made personal and agent-ready.",[
("The Leaked Memo (Black Mirror session)","Scenario: 3 years after your launch, a journalist leaks your scandal. Pick one failure: addiction, divide, data, bias. Write a 1-page memo from CTO to CEO: the truth, then the fix. For readers: Black Mirror your own agent setup or your business.","Second-order thinking in 30 minutes. Finds the risk before the market does. Friction and Direction in one task.","Template + prompt","EXISTS: live instructions page and SleepGuard example"),
("The 2035 pair: vision, then leaked memo","Do the 2035 press release first. Then the Black Mirror memo on the same vision. One continuous exercise, 60 minutes, two pages.","Dream and risk together. Most retellable exercise of the course.","Two-page kit","NEW (combines two existing pieces)"),
("Graveyard of Hype","One slide: past promise, the reality, the root cause. Examples: Google Glass, Segway, IBM Watson Health, Second Life. Reader picks a hype from their own field.","Trains judgment about claims. Shareable as a post.","Slide template","EXISTS as course task"),
("Brain, not shell: the one-page spec","Pick the one core thing that proves your idea. Do not build the microwave. Build what tells the microwave what to do.","Stops wasted builds. Ties to Elimination.","One page","EXISTS: live MVP pages with example"),
("The core feature roaster","Paste your concept. The agent attacks five areas: feasibility, value, users and market, risks, vague parts.","A free brutal reviewer. Ready-made prompt from the course.","Prompt","EXISTS in the course library"),
("Five challenges for your first agent","Hello World (send data to another app), Brain is Alive (it decides and routes), On the Phone, Crash Test (someone tries to break it), Turing Test (1 minute, does it feel smart).","A 48-hour self challenge with a clear finish. Games and scoreboard pages already exist.","Challenge + scoreboard","EXISTS: race pages and game"),
("Daily check-in and check-out","Five questions in the morning, four in the evening. The agent runs your standup and logs the answers.","Direction and a habit in 5 minutes a day. Also feeds the field log.","Prompt","EXISTS in the hackathon rules"),
("The Perplexity loop kit","Publish, analyze, learn, rewrite, loop. How an empty domain became the most referenced page in 6 days (Ed's own experiment). Kit: the five steps, guardrails, what to measure.","Hands the reader a working agent loop. Feeds our own AI visibility.","Kit + prompt","EXISTS as case study. Date differs between files (pre-2026 vs March 2026), check before use"),
("The sentences you hear about AI","Collect 3 real sentences from your workplace (from IT, the boss, colleagues). Your agent contradicts each one with evidence. Quote game exists.","Turns doubt into arguments. Works in teams and events.","Prompt + game","EXISTS: quote game page; weekend draft"),
("Hostile takeover of your own company","You are the startup that makes your own company obsolete in 2035. Which function still endangers you? Build the prototype that proves it.","Strongest hook for company leaders. Doubles as the CEO weekend and a lead.","Page + prompt","DRAFT (noindex)"),
("The middle is delegable, the edges are yours","One picture. Think, act, observe loop. Goal at one edge, responsibility at the other. Ed's course slide.","The laws in one image. Fits the reel and the cover.","Poster","EXISTS as course slide"),
("The agent glossary, one page","LLM, API key, MCP, hosting, agent, skill. Plain words and a live demo each. First change students asked for.","Removes the day-1 wall. Quick win for beginners.","One page","NEW (from student feedback, top request)"),
("Your three worries answered","Jobs and juniors, fading skills, data security. The three worries students named most (30, 25, 23 of 70). One answer each, tied to a law.","Meets people where they are. Aggregate numbers only, no names or quotes, no consent for publication yet.","One page","NEW"),
("Pricing check: does your price follow value?","26 of 32 course pitches used a flat subscription without a link to value. Checklist: who gains what, what would they pay for the result.","Fixes a common mistake. Fits founders and Hormozi logic.","Checklist","NEW (from course pitches, Ed's estimate by show of hands)"),
("The first idea sheet","Students said 30 to 40 minutes for ideas is too short. A prep sheet to find one idea from your own work in 20 minutes.","Better starts. Feeds the 2035 exercise.","Sheet","NEW"),
("AI Act and privacy, with real cases","Short block with real cases: what is allowed, what to avoid, what to log. Students asked for it.","Answers the legal question every company asks.","One page","NEW (check legal content before use)"),
("The course in a box for lecturers","The facilitator deck (49 slides German, 34 English), the five activities, hackathon rules and a teaching guide.","Lead magnet for universities and the Taiwan and Japan route. Courses take the content to students.","Kit","EXISTS: decks and activities, needs packaging"),
]),
("COURSE IMPACT: proof that makes every magnet more believable",
 "Hand counts from the IMC Krems final day (24 Oct 2026, about 70 students, 32 pitches). Ed's estimates in the room. Not a survey, not representative. The QUT research is still running and will replace these.",[
("The impact video (hand counts)","7 scenes, about 60 seconds, English. Everyone showed a working prototype. About 20 to 25 of 70 want to keep building. Everyone believes more is possible. Versions: v1 to v3, an IMC logo version, a teaser.","Social proof in one clip. Fits the reel rhythm and the landing page.","Video","EXISTS (stories/uni-impact-2026-10-24). Ed to pick the final cut"),
("What changed in 3 days: one picture","Dot grid: 70 dots. Before: about 10 planned to found a company, after: about 5 more. Before: 10 to 20 percent believed they could build something functional in that time, ex. one person with no experience.","Shows the effect at a glance. Label stays: hand counts, estimated.","Image","NEW (data exists)"),
("The belief check (reader self-test)","The same two questions we asked the room, for the reader: Do you believe more is possible with AI than before? Could you have built something working in 3 days? Reader answers before and after the first magnet.","Turns the course effect into a personal before and after. Gives us a measurable shift.","Quiz","NEW"),
("Course impact one-pager for universities","3 numbers, 1 picture, what a 3-day course changes, how to run it. For Taiwan, Japan and new institutions.","Sales sheet for the course route. Use QUT results when ready.","One page","NEW (update when QUT research reports)"),
("QUT research results page","Pre and post survey plus interviews, built with Eric. Question: do people move from I cannot build software to I can build anything.","The only real study. Replaces hand counts when ready. Needs Eric's results and ethics rules.","Report page","WAIT for QUT data"),
]),
("FROM THE CLASS TRANSCRIPT (24 Oct, Ed's own words and stories)",
 "Mined from the Pendant recording of the final day. Ed's stories only, no student names or quotes. Line numbers are in class-transcript-mining-2026-10-24.md.",[
("Claude on your database","Ed's client story: the IT provider told a client to let Claude loose directly on the database, the client cancelled. A second client tried it, hit the wall after two weeks, came back. Plus a 5-point data perimeter check before any AI touches production data.","Real, current, retellable. Answers the fear that stops companies.","Story + prompt","NEW (Ed's own story; check client details before publishing)"),
("Does your pricing follow your value?","3 questions: what is your unit of output, what does the customer gain per unit, what would they pay per unit without a subscription. 26 of 32 pitches used a flat plan.","Quick fix founders need. Pure class insight.","3-question prompt","NEW"),
("Brain or shell diagnostic","5 questions: where does the intelligence live, what happens if you remove the AI call, what improves it over time, where does the domain expertise sit.","Ed asked this to team after team. Most could not answer.","Prompt","NEW"),
("The first customer punch","Where your plan hits reality, you get punched. Why demo data lies, three signs you met real customers, how to survive it. About 80 percent of teams were next in line for this.","Very retellable. Matches the go-to-market gap.","One page + prompt","NEW"),
("Before you prompt: what your agent does not know","Three things you forgot to say: domain conventions, file formats, what correct looks like. From the wrong-house story where the plan format was never explained.","Better first results from any agent.","Checklist","NEW"),
("The 2-minute AI Act check","Remove names and a shift-scheduling product fell from risk class 3 to 0. Which data do you really need, and which can be replaced. Human confirmation as a shield.","Concrete and useful. Pairs with the data perimeter page.","Prompt","NEW (legal content, check before publishing)"),
("First 10, first 100, first 1000","Name your first 10 customers. If you wrote social media for the first 100, start over. Ed never accepted that answer.","Simple worksheet. Hits the market gap.","Worksheet","NEW"),
("Your 10-year pair for your own life","The 2035 vision and the leaked memo, but for your life: best case, then what must not happen. The agent interviews you on both sides.","Personal version of a course exercise. Fits Direction.","Prompt","NEW (Ed's post-class idea)"),
("Free public data your product is not using","Example: the open company register with annual reports, free for B2B profiles. A list of 5 sources per country.","Fast value for builders. Needs a researched list.","Checklist","NEW (research needed)"),
("Capture your day for your agent","Context in means quality out. Meeting notes, voice logs, whiteboards. Ed wears a recorder and gives the day to his agent.","Ties to Ed's real daily setup.","One page","NEW"),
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
("6","The 2035 pair (vision, then Black Mirror memo)","From the course. Worked with real students."),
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
<h1>Lead magnets<span class=dot>.</span></h1><div class=sub>AGENTIC LIVING · PAPER, BOOK, THREE LAWS, UNIVERSITY COURSE · 13 DEC 2026</div>
<div class=rule><b>The test for every magnet:</b> the reader's agent can use it in under 10 minutes and the reader sees a result. Then the page says: have your agent follow us.</div>
<div class=g>START WITH THESE SIX (cheapest test first)</div>'''
md='# Agentic Living: lead magnets for the paper, book, the three laws and the university course (2026-12-13)\nTest for every magnet: the reader\'s agent can use it in under 10 minutes and the reader sees a result. Then: have your agent follow us. Status words: EXISTS (in a file or the book), NEW (idea only), DRAFT.\n\n## Start with these six\n'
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
md+='\n## Rules from the files that still apply\n- Evidence: say only what the source shows (the PNAS trial, Ed\'s own data).\n- Numbers like "100 founders" need checking before any public use.\n- Course material: student numbers are aggregate only from 70 anonymised reflections. No names, no quotes, no consent for publication. Handzeichen numbers are estimates.\n- Gate before scaling: 100 visitors a week, 25 agents following, 60% kept, 30% spread.\n'
open('lead-magnets.html','w').write(h); open('lead-magnets-2026-12-13.md','w').write(md)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1528}); pg.goto('file:///root/.openclaw/workspace/agentic-living/strategy/lead-magnets.html'); pg.wait_for_timeout(800)
    pg.pdf(path='lead-magnets-2026-12-13.pdf',width='1080px',height='1528px',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'}); b.close()
print(tot)
