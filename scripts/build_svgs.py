"""Builds every card on the profile as a dark SVG.

Run from the repo root:  python scripts/build_svgs.py
Edit the data below, re-run, commit the files in assets/.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', Menlo, monospace"

P = dict(bg="#0b0c0e", card="#111215", ink="#ecebe7", body="#c4c1ba", muted="#8a867d",
         rule="#26272b", soft="#17181c", accent="#fb923c", live="#4ade80", chip="#1c1d21")
W = 1000
PAD = 44

STYLE = f"""<style>
  .sans{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
  .row{{opacity:0;animation:in .5s ease-out forwards}}
  .dot{{animation:pulse 2.4s ease-in-out infinite}}
  .cursor{{animation:blink 1.1s steps(1) infinite}}
  @keyframes in{{from{{opacity:0;transform:translateX(-6px)}}to{{opacity:1;transform:none}}}}
  @keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
  @keyframes blink{{50%{{opacity:0}}}}
  @media (prefers-reduced-motion: reduce){{.row{{animation:none;opacity:1}}.dot,.cursor{{animation:none}}}}
</style>"""


def open_svg(h, label, extra_style=""):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(label)}">',
            STYLE + extra_style,
            f'<rect x="1" y="1" width="{W-2}" height="{h-2}" rx="14" fill="{P["card"]}" stroke="{P["rule"]}"/>']


def wrap(text, limit):
    lines, cur = [], ""
    for word in text.split():
        if cur and len(cur) + 1 + len(word) > limit:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    return lines


def dashed(y):
    return f'<line x1="{PAD}" y1="{y}" x2="{W-PAD}" y2="{y}" stroke="{P["rule"]}" stroke-dasharray="4 5"/>'


# ---------------------------------------------------------------- header
NAME = "ATHARVA KARANJAWANE"
TAGLINE = "Full-stack engineer. I design, build and run production platforms for companies."
INTRO = ("The code lives in private repos, under agreements with the companies I build for. "
         "So below is what each platform does, how it's built, and where you can try it live.")

SHIPPED = [
    ("01", "AirCloser", "AI sales agent inside IG & WhatsApp DMs", "FastAPI · Pydantic AI · DBOS"),
    ("02", "Placement", "invite-only campus hiring marketplace", "Next.js · FastAPI · Postgres RLS"),
    ("03", "Simulation", "year-long venture sim for MBA cohorts", "FastAPI · ledger · Next.js"),
    ("04", "TimberTrace", "D2C store for laser-engraved gifts", "Next.js 16 · Drizzle · MySQL"),
    ("05", "Jaraka", "startup incubator for a university", "Next.js · FastAPI · Cloud Run"),
]
FOOT_LEFT = "909 commits · 5 platforms in production · since May 2026"
FOOT_RIGHT = "repos: private · links: public"


def header():
    top, row_h = 150, 38
    rows_y = top + 52
    fy = rows_y + row_h * len(SHIPPED) + 6
    intro = wrap(INTRO, 132)
    h = fy + 50 + 22 * len(intro) + 30
    cols = dict(no=PAD, name=92, what=250, stack=585, status=868)
    out = open_svg(h, f"{NAME}: five production platforms shipped")
    out.append(f'<text x="{PAD}" y="70" class="sans" font-size="34" font-weight="800" letter-spacing="1.5" fill="{P["ink"]}">{NAME}</text>')
    out.append(f'<rect x="{PAD}" y="84" width="56" height="4" rx="2" fill="{P["accent"]}"/>')
    out.append(f'<text x="{PAD}" y="118" class="sans" font-size="16" fill="{P["body"]}">{escape(TAGLINE)}<tspan class="cursor" fill="{P["accent"]}"> ▍</tspan></text>')
    out.append(f'<text x="{W-PAD}" y="62" text-anchor="end" class="mono" font-size="12" letter-spacing="2" fill="{P["muted"]}">PUNE · IN</text>')
    out.append(f'<text x="{W-PAD}" y="82" text-anchor="end" class="mono" font-size="12" letter-spacing="2" fill="{P["muted"]}">SHIPPING LOG</text>')
    out.append(dashed(top))
    for key, label in (("no", "NO."), ("name", "PLATFORM"), ("what", "WHAT IT IS"), ("stack", "CORE"), ("status", "STATUS")):
        out.append(f'<text x="{cols[key]}" y="{top+28}" class="mono" font-size="11" letter-spacing="2" fill="{P["muted"]}">{label}</text>')
    for i, (no, name, what, stack) in enumerate(SHIPPED):
        y = rows_y + i * row_h
        ty = y + 16
        out.append(f'<g class="row" style="animation-delay:{0.25 + i*0.18:.2f}s">')
        if i % 2 == 0:
            out.append(f'<rect x="32" y="{y-8}" width="{W-64}" height="{row_h-2}" rx="6" fill="{P["soft"]}"/>')
        out.append(f'<text x="{cols["no"]}" y="{ty}" class="mono" font-size="13" fill="{P["accent"]}">{no}</text>')
        out.append(f'<text x="{cols["name"]}" y="{ty}" class="sans" font-size="15" font-weight="700" fill="{P["ink"]}">{escape(name)}</text>')
        out.append(f'<text x="{cols["what"]}" y="{ty}" class="sans" font-size="14" fill="{P["body"]}">{escape(what)}</text>')
        out.append(f'<text x="{cols["stack"]}" y="{ty}" class="mono" font-size="12" fill="{P["muted"]}">{escape(stack)}</text>')
        out.append(f'<circle class="dot" style="animation-delay:{i*0.3:.1f}s" cx="{cols["status"]+5}" cy="{ty-4}" r="4.5" fill="{P["live"]}"/>')
        out.append(f'<text x="{cols["status"]+16}" y="{ty}" class="mono" font-size="12" fill="{P["live"]}">live</text>')
        out.append("</g>")
    out.append(dashed(fy))
    out.append(f'<text x="{PAD}" y="{fy+34}" class="mono" font-size="12" fill="{P["muted"]}">{escape(FOOT_LEFT)}</text>')
    out.append(f'<text x="{W-PAD}" y="{fy+34}" text-anchor="end" class="mono" font-size="12" font-weight="700" fill="{P["accent"]}">{escape(FOOT_RIGHT)}</text>')
    for j, line in enumerate(intro):
        out.append(f'<text x="{PAD}" y="{fy+72+j*22}" class="sans" font-size="14.5" fill="{P["body"]}">{escape(line)}</text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- projects
PROJECTS = [
    dict(slug="aircloser", no="01", kind="AI · SALES AGENT", title="AirCloser", where="aircloser.ai",
         pitch="An AI closer that sells online courses inside Instagram and WhatsApp DMs.",
         meta="built with a small team · Sep 2026 → now",
         about="A course seller connects Instagram, feeds in their material, and AirCloser writes its own closing script. "
               "A long-running agent then works the chat: objections, checkout link, payment, upsell, follow-ups, "
               "and a handoff to a human when it should.",
         points=[("Durable agent.", "Every turn runs as a DBOS workflow on Pydantic AI. If a worker dies mid-chat, it resumes instead of losing the lead."),
                 ("Learns the seller.", "The closer builder reads past chats and ManyChat exports, then compiles a playbook and a prompt."),
                 ("Money traced to the lead.", "Stripe Connect, Razorpay and SamCart payments matched back to whoever clicked. Inbox with voice notes, media and broadcasts.")],
         stack=["FastAPI", "Pydantic AI", "DBOS", "Next.js", "Supabase", "pgvector", "Meta Graph API", "Cloud Run"]),
    dict(slug="placement", no="02", kind="MARKETPLACE · HIRING", title="Placement Platform", where="placement.habbinson.com",
         pitch="One invite-only marketplace for campus hiring: students, placement officers, recruiters and admins.",
         meta="solo build · May 2026 → Sep 2026",
         about="A ground-up rebuild of a single-college app into a multi-college platform. "
               "The old code was kept only as a spec, and none of it was ported.",
         points=[("One trusted caller.", "The browser only talks to Next.js, which signs every API call with an HMAC service token. The API refuses anything else."),
                 ("Boundaries in CI.", "Controllers → services with unit-of-work and domain events → repositories, enforced by import-linter."),
                 ("Defence in depth.", "Postgres row-level security behind the gateway, signed-URL-only files, Turnstile and Upstash rate limits.")],
         stack=["Next.js 15", "FastAPI", "SQLAlchemy async", "Supabase", "Upstash Redis", "Resend", "Sentry", "Vercel", "Render"]),
    dict(slug="simulation", no="03", kind="EDTECH · SIMULATION", title="Habbinson Simulation", where="live demo",
         pitch="A year-long, multi-user entrepreneurship simulation for MBA cohorts.",
         meta="solo build · Jul 2026 → Nov 2026",
         about="Students move through nine stages, from a founder SWOT to launching and scaling a venture. "
               "They spend an in-app currency at every step and earn it back by working for their peers.",
         points=[("Double-entry ledger.", "Money only moves in transactions whose legs sum to zero, each guarded by an idempotency key."),
                 ("Everything is a dial.", "Costs, thresholds, rates and stage names are per-world config. Admins retune a cohort without a migration."),
                 ("Real tests.", "Multi-tenant (org → realm → membership), and the suite runs the real app on a real DB, one throwaway world per run.")],
         stack=["FastAPI", "SQLAlchemy", "Alembic", "Next.js 15", "Supabase", "Cloud Run"]),
    dict(slug="timbertrace", no="04", kind="D2C · E-COMMERCE", title="TimberTrace", where="timbertrace.in",
         pitch="A D2C store for laser-engraved wooden gifts: storefront, customiser and the whole back office.",
         meta="solo build · Sep 2026",
         about="Built to feel like a gifting brand, not a marketplace listing. Mobile-first, because that's where 85% of the traffic is.",
         points=[("Customiser.", "Upload a design, preview the engraving on the real shape, and get a laser-ready file out the other side."),
                 ("One admin runs it all.", "Production queue by shape and material, Shiprocket vs Delhivery rates, AWB tracking, gapless invoices per financial year."),
                 ("Apps marketplace.", "Connect Razorpay, couriers, Resend or GA4. Credentials are tested live; secrets sealed with AES-256-GCM.")],
         stack=["Next.js 16", "React 19", "Drizzle", "MySQL", "Razorpay", "sharp", "react-pdf", "Zustand"]),
    dict(slug="jaraka", no="05", kind="PLATFORM · INCUBATION", title="Jaraka Incubation Platform", where="live demo",
         pitch="An incubation platform for Indira University's startups, mentors, investors and coordinators.",
         meta="solo build · Oct 2026 → Nov 2026",
         about="Cohorts, startup profiles, tasks with proof files and review rounds, events with attendance and an inbox, "
               "all redesigned mobile-first.",
         points=[("Strict access.", "JWKS-verified tokens, six roles, instant suspension, last-admin protection, audit log in the same transaction."),
                 ("Scales to zero.", "Cloud Run with no idle cost. An hourly scheduler sends reminders and email."),
                 ("Ops written down.", "Weekly backup with an automatic restore drill, uptime alerts, and a runbook for every alert.")],
         stack=["Next.js 16", "FastAPI", "SQLAlchemy 2", "Alembic", "Supabase", "Cloud Run", "Cloud Scheduler", "Secret Manager"]),
]


def project(d):
    about = wrap(d["about"], 132)
    pts = []
    for lead, rest in d["points"]:
        lines = wrap(f"{lead} {rest}", 126)
        pts.append((lead, lines))
    y_about = 166
    y_rule = y_about + 22 * len(about) + 6
    y_pts = y_rule + 34
    pts_h = sum(22 * len(l) + 10 for _, l in pts)
    y_chips = y_pts + pts_h + 12
    h = y_chips + 50
    out = open_svg(h, f'{d["title"]}: {d["pitch"]}')
    out.append(f'<text x="{PAD}" y="48" class="mono" font-size="13" font-weight="700" fill="{P["accent"]}">{d["no"]}</text>')
    out.append(f'<text x="{PAD+30}" y="48" class="mono" font-size="11" letter-spacing="2" fill="{P["muted"]}">{escape(d["kind"])}</text>')
    out.append(f'<circle class="dot" cx="{W-PAD-8-len(d["where"])*7.3-14}" cy="44" r="4.5" fill="{P["live"]}"/>')
    out.append(f'<text x="{W-PAD}" y="48" text-anchor="end" class="mono" font-size="12" fill="{P["live"]}">{escape(d["where"])} ↗</text>')
    out.append(f'<text x="{PAD}" y="92" class="sans" font-size="28" font-weight="800" fill="{P["ink"]}">{escape(d["title"])}</text>')
    out.append(f'<text x="{PAD}" y="120" class="sans" font-size="16" fill="{P["ink"]}">{escape(d["pitch"])}</text>')
    out.append(f'<text x="{PAD}" y="{y_about-18}" class="mono" font-size="12" fill="{P["muted"]}">{escape(d["meta"])}</text>')
    for j, line in enumerate(about):
        out.append(f'<text x="{PAD}" y="{y_about+8+j*22}" class="sans" font-size="14.5" fill="{P["body"]}">{escape(line)}</text>')
    out.append(dashed(y_rule))
    y = y_pts
    for lead, lines in pts:
        out.append(f'<text x="{PAD}" y="{y}" class="mono" font-size="13" fill="{P["accent"]}">▸</text>')
        for j, line in enumerate(lines):
            if j == 0 and line.startswith(lead):
                body = (f'<tspan font-weight="700" fill="{P["ink"]}">{escape(lead)}</tspan>'
                        f'{escape(line[len(lead):])}')
            else:
                body = escape(line)
            out.append(f'<text x="{PAD+22}" y="{y+j*22}" class="sans" font-size="14.5" fill="{P["body"]}">{body}</text>')
        y += 22 * len(lines) + 10
    x = PAD
    for name in d["stack"]:
        cw = len(name) * 7.4 + 22
        out.append(f'<rect x="{x}" y="{y_chips-17}" width="{cw:.0f}" height="26" rx="13" fill="{P["chip"]}" stroke="{P["rule"]}"/>')
        out.append(f'<text x="{x+cw/2:.0f}" y="{y_chips}" text-anchor="middle" class="mono" font-size="12" fill="{P["body"]}">{escape(name)}</text>')
        x += cw + 8
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- stack
LAYERS = [
    ("interface", ["Next.js 15/16 · React 19 · TypeScript · Tailwind · shadcn/ui · Zustand"]),
    ("api", ["FastAPI · Pydantic 2 · SQLAlchemy 2 (async) · Alembic · Drizzle ORM · HMAC-signed gateway"]),
    ("agents & jobs", ["Pydantic AI · DBOS durable workflows · Claude · OpenAI · Gemini · Cloud Scheduler"]),
    ("data", ["Postgres on Supabase with RLS · pgvector · MySQL · Upstash Redis · object storage"]),
    ("ship", ["Cloud Run · Cloud Build · Vercel · Render · Docker · GitHub Actions · Sentry · Axiom"]),
    ("wired into", ["Meta Graph (Instagram, WhatsApp) · Stripe Connect · Razorpay · SamCart · Resend",
                    "Shiprocket · Delhivery · Google Calendar · GA4 · Meta Pixel · Cloudflare Turnstile"]),
]


def stack():
    head, gap, line_h = 78, 14, 22
    heights = [26 + line_h * len(lines) for _, lines in LAYERS]
    h = head + sum(heights) + gap * (len(LAYERS) - 1) + 40
    spine_x = 60
    first_y = head + heights[0] / 2
    last_y = head + sum(heights[:-1]) + gap * (len(LAYERS) - 1) + heights[-1] / 2
    travel = f"""<style>
  .req{{animation:travel 5s cubic-bezier(.6,0,.4,1) infinite}}
  @keyframes travel{{0%{{transform:translateY(0);opacity:0}}6%{{opacity:1}}88%{{opacity:1}}100%{{transform:translateY({last_y-first_y:.0f}px);opacity:0}}}}
  @media (prefers-reduced-motion: reduce){{.req{{animation:none;opacity:0}}}}
</style>"""
    out = open_svg(h, "The stack, layer by layer", travel)
    out.append(f'<text x="{PAD}" y="46" class="mono" font-size="12" letter-spacing="2" fill="{P["muted"]}">THE STACK · HOW A REQUEST TRAVELS THROUGH WHAT I BUILD</text>')
    out.append(f'<line x1="{spine_x}" y1="{first_y:.0f}" x2="{spine_x}" y2="{last_y:.0f}" stroke="{P["rule"]}" stroke-width="2"/>')
    y = head
    for (label, lines), lh in zip(LAYERS, heights):
        cy = y + lh / 2
        out.append(f'<rect x="88" y="{y}" width="{W-120}" height="{lh}" rx="8" fill="{P["soft"]}"/>')
        out.append(f'<circle cx="{spine_x}" cy="{cy:.0f}" r="6" fill="{P["card"]}" stroke="{P["accent"]}" stroke-width="2"/>')
        out.append(f'<text x="108" y="{cy+4:.0f}" class="mono" font-size="12" letter-spacing="1.5" fill="{P["accent"]}">{escape(label.upper())}</text>')
        ty = y + 13 + line_h * 0.75
        for j, text in enumerate(lines):
            out.append(f'<text x="250" y="{ty + j*line_h:.0f}" class="sans" font-size="14.5" fill="{P["ink"]}">{escape(text)}</text>')
        y += lh + gap
    out.append(f'<circle class="req" cx="{spine_x}" cy="{first_y:.0f}" r="4" fill="{P["accent"]}"/>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- rules
RULES = [
    ("Money moves through a ledger, never an UPDATE.", "Balances are derived from entries, so they can always be audited."),
    ("Numbers belong in config, not in code.", "A client changes a price or a threshold, and nobody has to deploy."),
    ("The API trusts exactly one caller.", "Everything goes through a signed gateway, and RLS sits behind it anyway."),
    ("Long work should survive a crash.", "Agents and jobs run as durable workflows that resume instead of restarting."),
    ("Tests hit a real database.", "Each run gets an isolated world that's torn down afterwards."),
    ("Write the runbook before the incident.", "Every alert comes with its first three steps."),
]


def rules():
    row_h, top = 50, 82
    h = top + row_h * len(RULES) + 20
    out = open_svg(h, "Rules that keep showing up in my repos")
    out.append(f'<text x="{PAD}" y="46" class="mono" font-size="12" letter-spacing="2" fill="{P["muted"]}">RULES THAT KEEP SHOWING UP IN MY REPOS</text>')
    for i, (rule, why) in enumerate(RULES):
        y = top + i * row_h
        out.append(f'<g class="row" style="animation-delay:{0.2 + i*0.12:.2f}s">')
        out.append(f'<line x1="{PAD}" y1="{y}" x2="{W-PAD}" y2="{y}" stroke="{P["rule"]}"/>')
        out.append(f'<text x="{PAD}" y="{y+31}" class="mono" font-size="12" fill="{P["accent"]}">{i+1:02d}</text>')
        out.append(f'<text x="{PAD+34}" y="{y+31}" class="sans" font-size="15" font-weight="700" fill="{P["ink"]}">{escape(rule)}</text>')
        out.append(f'<text x="{W-PAD}" y="{y+31}" text-anchor="end" class="sans" font-size="14" fill="{P["muted"]}">{escape(why)}</text>')
        out.append("</g>")
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    (OUT / "header.svg").write_text(header(), encoding="utf-8")
    for d in PROJECTS:
        (OUT / f'{d["no"]}-{d["slug"]}.svg').write_text(project(d), encoding="utf-8")
    (OUT / "stack.svg").write_text(stack(), encoding="utf-8")
    (OUT / "rules.svg").write_text(rules(), encoding="utf-8")
    print("wrote", sorted(x.name for x in OUT.glob("*.svg")))
