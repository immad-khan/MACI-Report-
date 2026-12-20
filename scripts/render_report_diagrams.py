#!/usr/bin/env python3
"""Render code-checked report diagrams as white-background vector assets.

The component and data labels were checked against the Code-Gen-Verf-Opt
repository (Backend/Program.cs, Backend/Data/Entities, Maci.ExperimentRunner/
Storage/SqliteExperimentStorage.cs, src/, and tivr/). Run this script from the
report root, then `npm ci --prefix scripts/diagram_renderer` and
`node scripts/render_diagram_exports.mjs` to create PDF and PNG exports.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "figures" / "chapter4"
OUT.mkdir(parents=True, exist_ok=True)
INK = "#17191c"
MID = "#555b62"
BORDER = "#30343a"
PALE = "#f3f4f5"
PALE2 = "#e8eaec"
WHITE = "#ffffff"
FONT = "Arial, Helvetica, sans-serif"


class SVG:
    def __init__(self, width: int, height: int, title: str, subtitle: str = ""):
        self.width, self.height = width, height
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            '<rect width="100%" height="100%" fill="#fff"/>',
        ]
        if title:
            self.parts.append(f'<text x="{width/2}" y="42" text-anchor="middle" font-family="{FONT}" font-size="25" font-weight="700" fill="{INK}">{escape(title)}</text>')
        if subtitle:
            self.parts.append(f'<text x="{width/2}" y="69" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{MID}">{escape(subtitle)}</text>')

    def rect(self, x, y, w, h, label, lines=None, fill=WHITE, stroke=BORDER, radius=7, font=15, weight=400, dash=None):
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="1.7"{dash_attr}/>')
        content = ([label] if label else []) + (lines or [])
        if not content:
            return
        start = y + h/2 - (len(content)-1)*font*0.68 + font*0.34
        for i, line in enumerate(content):
            size = font + 1 if i == 0 and len(content) > 1 else font
            line_weight = weight if i == 0 else 400
            self.parts.append(f'<text x="{x+w/2}" y="{start+i*font*1.36}" text-anchor="middle" font-family="{FONT}" font-size="{size}" font-weight="{line_weight}" fill="{INK}">{escape(line)}</text>')

    def band(self, x, y, w, h, heading, fill=PALE):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{BORDER}" stroke-width="2"/>')
        self.parts.append(f'<text x="{x+24}" y="{y+42}" font-family="{FONT}" font-size="24" font-weight="700" fill="{INK}">{escape(heading)}</text>')

    def line(self, x1, y1, x2, y2, label=None, dashed=False, arrow=True, color=INK, width=2):
        dash = ' stroke-dasharray="7 6"' if dashed else ""
        marker = ' marker-end="url(#arrow)"' if arrow else ""
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{dash}{marker}/>')
        if label:
            self.parts.append(f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2-7}" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{MID}">{escape(label)}</text>')

    def path(self, d, label=None, lx=0, ly=0, dashed=False, arrow=True, color=INK, width=2):
        dash = ' stroke-dasharray="7 6"' if dashed else ""
        marker = ' marker-end="url(#arrow)"' if arrow else ""
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}{marker}/>')
        if label:
            self.parts.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{MID}">{escape(label)}</text>')

    def text(self, x, y, value, size=13, color=MID, anchor="start", bold=False):
        weight = 700 if bold else 400
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(value)}</text>')

    def actor(self, x, y, label):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="13" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        self.parts.append(f'<line x1="{x}" y1="{y+13}" x2="{x}" y2="{y+48}" stroke="{INK}" stroke-width="2"/>')
        self.parts.append(f'<line x1="{x-19}" y1="{y+26}" x2="{x+19}" y2="{y+26}" stroke="{INK}" stroke-width="2"/>')
        self.parts.append(f'<line x1="{x}" y1="{y+48}" x2="{x-17}" y2="{y+72}" stroke="{INK}" stroke-width="2"/>')
        self.parts.append(f'<line x1="{x}" y1="{y+48}" x2="{x+17}" y2="{y+72}" stroke="{INK}" stroke-width="2"/>')
        self.text(x, y+94, label, 14, INK, "middle", True)

    def save(self, stem, output_dir=OUT):
        output_dir.mkdir(parents=True, exist_ok=True)
        self.parts.insert(1, '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8.7" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#17191c"/></marker></defs>')
        self.parts.append("</svg>")
        svg = "\n".join(self.parts)
        svg_path = output_dir / f"{stem}.svg"
        svg_path.write_text(svg, encoding="utf-8")
        print(f"wrote {svg_path.name}")


def architecture():
    """Large, portrait layered architecture with legible labels and connectors."""
    s = SVG(1100, 1500, "", "")
    left, width = 55, 990
    s.band(left, 48, width, 190, "PRESENTATION")
    s.rect(95, 100, 910, 120, "React + TypeScript workbench", [
        "Prompt / benchmark · contract · test review · code",
        "verify · repair · optimize · results",
    ], WHITE, font=24, weight=700)

    s.band(left, 292, width, 290, "APPLICATION SERVICES")
    s.rect(95, 360, 430, 88, "API and orchestration", ["ASP.NET Core · validation", "Generation / repair coordination"], WHITE, font=22, weight=700)
    s.rect(575, 360, 430, 88, "LLM integration", ["Provider adapters · prompts", "Generation / repair requests"], WHITE, font=22, weight=700)
    s.rect(95, 466, 430, 88, "Benchmark services", ["Task catalogue · suites", "API endpoints · run summaries"], WHITE, font=22, weight=700)
    s.rect(575, 466, 430, 88, "Browser optimization", ["Pyodide worker · AST transforms", "Differential checks · WebAssembly"], WHITE, font=22, weight=700)

    s.band(left, 656, width, 190, "VERIFICATION")
    s.rect(95, 716, 430, 94, "Python execution runtime", ["Managed subprocess · temp workspace", "pytest · Hypothesis when supported"], WHITE, font=20, weight=700)
    s.rect(575, 716, 430, 94, "Verification gates", ["Locked-suite and resource gates", "Static / property checks when applicable"], WHITE, font=20, weight=700)

    s.band(left, 920, width, 190, "DATA")
    s.rect(95, 980, 430, 94, "PostgreSQL + Redis cache", ["EF Core · durable accounts / audit", "Redis · non-sensitive lookups"], WHITE, font=22, weight=700)
    s.rect(575, 980, 430, 94, "Benchmarks and taxonomy", ["HumanEval+ · MBPP+ · APPS+", "taxonomy and JSON configuration"], WHITE, font=22, weight=700)

    s.band(left, 1184, width, 220, "EXTERNAL SYSTEMS")
    s.rect(85, 1254, 290, 112, "LLM APIs", ["Generation and repair"], PALE2, font=20, weight=700)
    s.rect(405, 1254, 290, 112, "Identity / messaging", ["Google / GitHub OAuth", "email / SMS OTP"], PALE2, font=20, weight=700)
    s.rect(725, 1254, 290, 112, "Hosting", ["Vercel frontend", "Render API · Neon database"], PALE2, font=20, weight=700)

    # Prominent straight vertical connectors emphasize flow between every layer.
    for y1, y2 in ((238, 292), (582, 656), (846, 920), (1110, 1184)):
        s.line(550, y1, 550, y2, width=4)
    s.save("software_architecture")

def sequence():
    """Overall system-boundary sequence, with response arrows pointing left."""
    s = SVG(1120, 1360, "", "")
    s.actor(110, 108, "Developer")
    s.rect(630, 92, 350, 54, "VeriFlow system", fill=PALE2, font=18, weight=700)
    s.line(805, 146, 805, 1300, arrow=False, dashed=True, color=MID, width=1.6)
    s.line(110, 220, 110, 1290, arrow=False, dashed=True, color=MID, width=1.6)
    def msg(y, label, response=False, number=None):
        start, end = (805, 110) if response else (110, 805)
        s.line(start, y, end, y, arrow=True, dashed=response, width=1.8)
        s.text((start + end) / 2, y - 9, f"{number}. {label}" if number else label, 14, INK, "middle")
    msg(210, "Submit task / benchmark and confirm interface", number="1")
    msg(270, "Return contract and bind evaluation-suite reference", True, "2")
    msg(335, "Request code generation", number="3")
    msg(395, "Return candidate files", True, "4")
    msg(460, "Start verification with locked-suite reference", number="5")
    msg(520, "Return verdict, gate outcomes and diagnostics", True, "6")
    s.rect(80, 555, 755, 285, "", fill=WHITE, stroke=BORDER, radius=0, dash="8 5")
    s.rect(80, 555, 136, 34, "alt", fill=PALE2, radius=0, font=14, weight=700)
    s.text(230, 578, "[baseline unresolved]", 14, INK, bold=True)
    msg(630, "Initiate bounded repair within configured budget", number="7")
    msg(690, "Return repaired candidate and re-verification evidence", True, "8")
    s.line(80, 725, 835, 725, arrow=False, dashed=True, color=MID, width=1.4)
    s.text(230, 750, "[baseline is VERIFIED]", 14, INK, bold=True)
    msg(785, "Open optional optimization", number="9")
    s.rect(80, 870, 755, 320, "", fill=WHITE, stroke=BORDER, radius=0, dash="8 5")
    s.rect(80, 870, 136, 34, "opt", fill=PALE2, radius=0, font=14, weight=700)
    s.text(230, 893, "[optimization requested for verified baseline]", 14, INK, bold=True)
    msg(955, "Run browser-worker optimization and differential checks", number="10")
    msg(1015, "Submit candidate for backend retest using same suite", number="11")
    msg(1075, "Return retest verdict; apply only if VERIFIED", True, "12")
    s.line(80, 1110, 835, 1110, arrow=False, dashed=True, color=MID, width=1.4)
    s.text(230, 1135, "[retest fails / is incomplete]", 14, INK, bold=True)
    msg(1160, "Retain original verified source; reject candidate", True, "13")
    msg(1240, "Display or export final evidence and snapshots", True, "14")
    s.save("system_sequence")


def epic_sequences():
    """Create one actor-to-system SSD for each of the eight requirements epics."""
    output = Path(__file__).resolve().parents[1] / "figures" / "chapter4"
    cases = [
        ("E1", "User Authentication, Profile, and Provider Configuration",
         "Request account access", "Return available sign-in or registration flow",
         "Submit credentials, OTP, or OAuth result", "Validate identity and session state",
         "[identity valid]", "Return session state and open the workbench",
         "[invalid or expired]", "Return validation error; keep the user unauthenticated",
         "Account and provider state"),
        ("E2", "Task Specification and Interface-Contract Management",
         "Enter a task or select a benchmark", "Return task details and extracted contract",
         "Review or edit the interface contract", "Confirm the contract",
         "[contract valid]", "Save the contract and advance to test setup",
         "[contract missing or invalid]", "Return validation feedback and retain the task stage",
         "Confirmed task and contract"),
        ("E3", "Test Generation, Validation, and Locking",
         "Request independent test generation", "Return candidate tests without solution code",
         "Review tests and request validation / lock", "Validate against a stub and compute the digest",
         "[stub validation passes]", "Store the suite and SHA-256 digest",
         "[validation fails]", "Return diagnostics and do not lock the suite",
         "Locked-suite status and digest"),
        ("E4", "Code Generation and Review",
         "Request code for the confirmed task", "Return generated candidate files",
         "Inspect files or request regeneration", "Generate a replacement candidate",
         "[generation succeeds]", "Display the new candidate and its metadata",
         "[generation fails]", "Keep prior output and display the failure state",
         "Candidate files and stage state"),
        ("E5", "Code Verification and Diagnostic Review",
         "Start verification for a candidate", "Run locked tests and applicable checks",
         "Request verification evidence", "Collect verdict, metrics, logs, and diagnostics",
         "[required checks pass]", "Mark the candidate eligible for the next stage",
         "[failure, unavailable, or error]", "Preserve the non-pass state and its evidence",
         "Verification record and next action"),
        ("E6", "Bounded Taxonomy-Guided Repair",
         "Request repair for a failed baseline", "Classify findings and prepare bounded feedback",
         "Review the candidate and request re-verification", "Reapply the locked suite and record the iteration",
         "[repair budget remains]", "Record the iteration and permit the next attempt",
         "[budget exhausted or still failing]", "Keep the unresolved result; do not mark it verified",
         "Repair history and verification result"),
        ("E7", "Guarded Performance Optimization",
         "Open optimization for a verified baseline", "Show eligible baseline and optimization controls",
         "Select a transformation and start the run", "Return worker analysis and differential-check outcome",
         "[backend retest passes]", "Apply the optimized candidate and record evidence",
         "[retest fails or is incomplete]", "Retain the original verified source",
         "Candidate, measurements, and applied / rejected state"),
        ("E8", "Results, Export, and Pipeline History",
         "Open results or request session history", "Return stored snapshots and pipeline state",
         "Select a snapshot or request an export", "Generate a report or restore saved state",
         "[complete snapshot available]", "Return export or restore recorded artefacts",
         "[incomplete or failed snapshot]", "Preserve its status; do not imply completion",
         "Results, export, or resumed pipeline"),
    ]
    for epic, title, request1, response1, request2, response2, guard1, result1, guard2, result2, finish in cases:
        svg = SVG(1200, 900, "", "")
        left, right = 130, 850
        svg.actor(left, 56, "User")
        svg.rect(660, 42, 380, 54, "VeriFlow system", fill=PALE2, font=18, weight=700)
        svg.line(left, 130, left, 865, arrow=False, dashed=True, color=MID, width=1.5)
        svg.line(right, 96, right, 865, arrow=False, dashed=True, color=MID, width=1.5)
        def msg(y, text, response=False):
            x1, x2 = (right, left) if response else (left, right)
            svg.line(x1, y, x2, y, arrow=True, dashed=response, width=1.8)
            svg.text((left + right) / 2, y - 9, text, 13, INK, "middle")
        msg(175, request1)
        msg(235, response1, True)
        msg(300, request2)
        msg(360, response2, True)
        if epic == "E7":
            # Centered opt fragment followed by a centered alt fragment.
            svg.rect(90, 400, 800, 145, "", fill=WHITE, stroke=BORDER, radius=0, dash="8 5")
            svg.rect(90, 400, 90, 32, "opt", fill=PALE2, radius=0, font=14, weight=700)
            svg.text(205, 423, "[candidate passes worker-side differential checks]", 13, INK, bold=True)
            msg(475, "Submit candidate for locked backend re-verification")
            msg(520, "Return retest verdict", True)
            alt_y, alt_h = 565, 220
        else:
            alt_y, alt_h = 410, 220
        svg.rect(90, alt_y, 800, alt_h, "", fill=WHITE, stroke=BORDER, radius=0, dash="8 5")
        svg.rect(90, alt_y, 90, 32, "alt", fill=PALE2, radius=0, font=14, weight=700)
        svg.text(205, alt_y + 23, guard1, 13, INK, bold=True)
        branch1_y = alt_y + 82
        svg.line(right, branch1_y, left, branch1_y, arrow=True, dashed=True, width=1.8)
        svg.text((left + right) / 2, branch1_y - 9, result1, 13, INK, "middle")
        divider = alt_y + 115
        svg.line(90, divider, 890, divider, arrow=False, dashed=True, color=MID, width=1.3)
        svg.text(205, divider + 24, guard2, 13, INK, bold=True)
        branch2_y = alt_y + 178
        svg.line(right, branch2_y, left, branch2_y, arrow=True, dashed=True, width=1.8)
        svg.text((left + right) / 2, branch2_y - 9, result2, 13, INK, "middle")
        final_y = 830 if epic == "E7" else 715
        msg(final_y, f"Review results or continue: {finish}")
        svg.save(f"ssd_epic_{epic}", output)

def workflow():
    s = SVG(1200, 1350, "", "")
    def box(x,y,w,h,title,details=None,fill=WHITE):
        s.rect(x,y,w,h,title,details or [],fill,font=14,weight=700)
    def diamond(cx,cy,w,h,label):
        s.parts.append(f'<polygon points="{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}" fill="{PALE2}" stroke="{BORDER}" stroke-width="2"/>')
        s.text(cx,cy+5,label,15,INK,"middle",True)
    # Baseline path
    box(330,95,540,70,"Choose prompt or benchmark",["Provide task and confirm interface contract"])
    box(290,200,620,72,"Prepare evaluation suite",["Custom tests are validated / locked; benchmarks use prepared suites"],PALE)
    box(290,305,620,72,"Generate candidate",["The hidden benchmark oracle is not sent to the LLM"])
    box(290,410,620,78,"Backend verification",["Locked tests + blocking checks; applicable optional checks"] ,PALE)
    s.line(600,165,600,200); s.line(600,272,600,305); s.line(600,377,600,410); s.line(600,488,600,518)
    diamond(600,570,330,104,"Baseline VERIFIED?")

    # Failure / bounded-repair branch, placed left of the baseline path.
    box(35,635,345,72,"FAIL / ERROR / NOT VERIFIED",["Show diagnostics; do not claim success"],PALE)
    box(25,755,275,104,"Developer-requested repair",["Keep suite locked", "Enforce iteration budget", "Reverify each candidate"],PALE)
    s.path("M 435 570 H 380 V 671",label="No",lx=402,ly=558)
    s.path("M 207 707 V 730 H 170 V 755",arrow=True)
    s.text(78,748,"If budget remains",11,MID)
    s.path("M 25 807 H 12 V 449 H 290",dashed=True)

    # Verified branch and optional optimization.
    diamond(600,730,310,92,"Optimize?")
    s.path("M 600 622 V 684",label="Yes",lx=625,ly=663)
    box(830,690,330,82,"Use verified baseline",["Optimization skipped; show results", "and evidence"],PALE)
    s.path("M 755 730 H 830",label="No",lx=790,ly=714)
    box(315,830,570,82,"Browser worker",["AST transformations · differential checks · measured A/B timing"])
    s.path("M 600 776 V 830",label="Yes",lx=625,ly=810)
    box(315,940,570,78,"Backend locked-suite retest",["Reuse the same locked test reference"],PALE)
    s.line(600,912,600,940)
    diamond(600,1070,310,92,"Retest VERIFIED?")
    s.line(600,1018,600,1024)
    box(60,1175,470,82,"Retest failed / incomplete",["Retain original verified baseline; reject rewrite"],PALE)
    box(670,1175,470,82,"Apply verified optimization",["Record candidate and its verification / timing evidence"],PALE)
    s.path("M 445 1070 H 295 V 1175",label="No",lx=350,ly=1052)
    s.path("M 755 1070 H 905 V 1175",label="Yes",lx=850,ly=1052)
    s.save("verification_workflow")


def persistence():
    """ERD-style view limited to the four PostgreSQL EF entities."""
    s = SVG(900, 620, "", "")
    def entity(x, y, title, fields):
        s.rect(x, y, 350, 205, "", fill=WHITE, radius=2)
        s.rect(x, y, 350, 38, title, fill=PALE2, radius=2, font=15, weight=700)
        s.line(x + 12, y + 48, x + 338, y + 48, arrow=False, color=MID, width=1)
        for i, field in enumerate(fields):
            s.text(x + 15, y + 75 + i * 24, field, 12, INK)
    entity(65, 55, "users", ["PK Id", "Email — unique index", "Name · Phone · PasswordHash", "Provider / LLM settings · timestamps"])
    entity(485, 55, "audit_generations", ["PK Id", "Prompt · model · provider", "GeneratedFilesJson · PipelineStateJson", "PipelineStage · nullable UserId · CreatedAt"])
    entity(65, 340, "verification_runs", ["PK Id", "OverallVerdict · PassRate", "Passed / failed / skipped counts", "TechniquesJson · MetricsJson · CreatedAt"])
    entity(485, 340, "optimization_runs", ["PK Id", "OriginalPrompt", "IterationsJson · RepairSuccessRate", "CreatedAt"])
    # The EF model defines no foreign keys or navigation relationships among
    # these entities, so drawing connector lines would falsely imply relations.
    s.save("persistence_model")

def postgres_schema():
    s = SVG(1400, 780, "", "")
    cards = [
        (45,"users",["PK Id: uuid", "Name / Email (unique)", "Phone, PasswordHash", "Provider / ProviderId", "LlmProvider / LlmModel", "LlmApiKey / ApiSettingsJson", "CreatedAt / UpdatedAt"]),
        (390,"audit_generations",["PK Id: uuid", "Prompt, ModelUsed, Provider", "GeneratedFilesJson: text", "PipelineStateJson: text", "PipelineStage", "ProcessingTimeMs", "UserId: nullable uuid (no FK)", "CreatedAt"]),
        (735,"verification_runs",["PK Id: uuid", "OverallVerdict, PassRate", "TotalPassed / Failed / Skipped", "TotalDurationMs", "TechniquesJson: text", "MetricsJson: text", "CreatedAt"]),
        (1080,"optimization_runs",["PK Id: uuid", "OriginalPrompt: nullable", "IterationsJson: text", "RepairSuccessRate", "CreatedAt"]),
    ]
    for x,title,fields in cards:
        h=420
        s.rect(x,145,300,h,"",fill=WHITE,radius=2)
        s.rect(x,145,300,46,title,fill=PALE2,radius=2,font=16,weight=700)
        for i,f in enumerate(fields): s.text(x+16,225+i*42,f,13,INK)
        s.line(x+12,202,x+288,202,arrow=False,color=MID,width=1)
    s.save("postgres_schema")


def nosql_model():
    """Illustrate actual semi-structured stores without inventing DB relations."""
    s = SVG(1200, 850, "", "")
    s.text(600, 58, "NoSQL-STYLE DOCUMENT MODEL", 28, INK, "middle", True)
    cards = [
        (55, "PostgreSQL JSON", ["PipelineStateJson", "TechniquesJson · MetricsJson", "IterationsJson"]),
        (435, "Browser storage", ["vf.session · vf.users", "active pipeline draft", "provider settings"]),
        (815, "JSON / JSONL files", ["taxonomy.v1.json", "HumanEval+ · MBPP+ · APPS+", "benchmark records"]),
    ]
    for x, title, fields in cards:
        s.band(x, 110, 330, 390, title, PALE)
        s.rect(x + 25, 195, 280, 230, "", fill=WHITE, radius=5)
        for i, field in enumerate(fields):
            s.text(x + 165, 250 + i * 60, field, 18, INK, "middle")
    s.rect(110, 580, 980, 160, "No standalone NoSQL database server is deployed", [
        "These JSON documents remain in their respective PostgreSQL, browser, or file-based stores.",
        "The diagram groups data formats; it does not imply foreign keys or cross-store transactions.",
    ], PALE2, font=21, weight=700)
    s.save("nosql_semistructured_model")


def epic_workflows():
    """Generate one print-readable activity workflow for each requirements epic."""
    output = Path(__file__).resolve().parents[1] / "figures" / "chapter4"
    workflows = [
        ("E1", "Authentication, Profile, and Provider Configuration", [
            ("Choose access path", "Email/password or Google / GitHub OAuth"),
            ("Validate identity", "Check credentials and provider response"),
            ("Complete OTP when required", "Validate code, expiry, and attempt limit"),
            ("Load or create account", "Synchronize applicable profile and provider settings"),
            ("Create authenticated session", "Invalid identity returns to the access form without a session"),
        ]),
        ("E2", "Task Specification and Interface-Contract Management", [
            ("Select task source", "Choose benchmark task or enter a freeform prompt"),
            ("Load task or extract contract", "Benchmark metadata or proposed function / CLI interface"),
            ("Review and edit contract", "Keep incomplete or inconsistent contracts in review"),
            ("Validate confirmed interface", "Require the task and target contract to be usable"),
            ("Confirm task", "Advance with the task and interface bound to the session"),
        ]),
        ("E3", "Test Generation, Validation, and Locking", [
            ("Prepare suite", "Generate custom tests independently or load benchmark suite"),
            ("Review candidate tests", "Edit the freeform suite before validation"),
            ("Check syntax and collection", "Return errors to review; do not lock invalid tests"),
            ("Run against non-implemented stub", "Identify vacuous passes and validation failures"),
            ("Lock validated suite", "Normalize and store suite with its SHA-256 digest"),
        ]),
        ("E4", "Code Generation and Review", [
            ("Confirm task and interface", "Do not include the hidden locked benchmark tests"),
            ("Request code synthesis", "Send the task context to the selected model provider"),
            ("Parse and validate generated files", "Reject unsafe paths or malformed output"),
            ("Review candidate", "Inspect generated files and request regeneration if needed"),
            ("Proceed or retain prior output", "On generation failure, keep previous output and show status"),
        ]),
        ("E5", "Code Verification and Diagnostic Review", [
            ("Select candidate and locked suite", "Use the server-held test reference"),
            ("Run mandatory verification gates", "Execute the configured test and runtime checks"),
            ("Run applicable supplementary checks", "Collect static, property, and metric evidence"),
            ("Aggregate evidence and verdict", "Preserve errors, unavailable checks, and incomplete states"),
            ("Present next action", "Only a required passing verdict is eligible to continue"),
        ]),
        ("E6", "Bounded Taxonomy-Guided Repair", [
            ("Verify baseline", "Restore the locked test context and inspect confirmed failures"),
            ("Classify findings", "Build bounded taxonomy-oriented feedback"),
            ("Generate repair candidate", "Apply the configured iteration budget; maximum two cycles"),
            ("Protect tests and re-verify", "Reject protected-suite changes and rerun checks"),
            ("Record iteration outcome", "Accept eligible candidate or retain unresolved evidence"),
        ]),
        ("E7", "Guarded Performance Optimization", [
            ("Check verified baseline eligibility", "Skip optimization when requirements are not met"),
            ("Analyze and transform in worker", "Use supported AST transformations and bounded search"),
            ("Run differential and timing checks", "Reject worker-side failures or unreliable candidates"),
            ("Submit candidate for backend retest", "Reapply the same locked verification suite"),
            ("Apply only after passing retest", "Otherwise retain the original verified source"),
        ]),
        ("E8", "Results, Export, and Pipeline History", [
            ("Load results or search history", "Retrieve available snapshots and pipeline state"),
            ("Compare candidate snapshots", "Show Original and available repair / optimization states"),
            ("Resume or choose export", "Restore saved state or select Markdown, PDF, or JSON"),
            ("Prepare output", "Include available evidence and exclude provider secrets"),
            ("Preserve status and provenance", "Incomplete or failed stages remain explicitly identified"),
        ]),
    ]
    for epic, title, stages in workflows:
        s = SVG(1200, 1220, "", "")
        s.text(600, 48, f"{epic} · {title}", 25, INK, "middle", True)
        x, w, h = 160, 880, 150
        ys = [80, 305, 530, 755, 980]
        for index, ((heading, detail), y) in enumerate(zip(stages, ys), 1):
            s.rect(x, y, w, h, f"{index}. {heading}", [detail],
                   PALE2 if index in (1, 5) else WHITE, font=20, weight=700)
            if index < len(ys):
                s.line(600, y + h, 600, ys[index] - 10, width=3)
        s.save(f"workflow_epic_{epic}", output)


if __name__ == "__main__":
    architecture()
    sequence()
    workflow()
    persistence()
    postgres_schema()
    epic_sequences()
    nosql_model()
    epic_workflows()
