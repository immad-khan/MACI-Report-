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
import textwrap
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
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="18" fill="#fff" stroke="{INK}" stroke-width="3"/>')
        self.parts.append(f'<line x1="{x}" y1="{y+18}" x2="{x}" y2="{y+66}" stroke="{INK}" stroke-width="3"/>')
        self.parts.append(f'<line x1="{x-27}" y1="{y+35}" x2="{x+27}" y2="{y+35}" stroke="{INK}" stroke-width="3"/>')
        self.parts.append(f'<line x1="{x}" y1="{y+66}" x2="{x-24}" y2="{y+100}" stroke="{INK}" stroke-width="3"/>')
        self.parts.append(f'<line x1="{x}" y1="{y+66}" x2="{x+24}" y2="{y+100}" stroke="{INK}" stroke-width="3"/>')
        self.text(x, y+128, label, 20, INK, "middle", True)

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

def epic_sequences():
    """Create print-sized, portrait SSDs for the eight requirements epics."""
    output = Path(__file__).resolve().parents[1] / "figures" / "chapter4"
    cases = [
        ("E1", "Request account access", "Return available sign-in or registration flow",
         "Submit credentials, OTP, or OAuth result", "Validate identity and session state",
         "[identity valid]", "Return session state and open the workbench",
         "[invalid or expired]", "Return validation error; keep the user unauthenticated",
         "Account and provider state"),
        ("E2", "Enter a task or select a benchmark", "Return task details and extracted contract",
         "Review or edit the interface contract", "Confirm the contract",
         "[contract valid]", "Save the contract and advance to test setup",
         "[contract missing or invalid]", "Return validation feedback and retain the task stage",
         "Confirmed task and contract"),
        ("E3", "Request independent test generation", "Return candidate tests without solution code",
         "Review tests and request validation / lock", "Validate against a stub and compute the digest",
         "[stub validation passes]", "Store the suite and SHA-256 digest",
         "[validation fails]", "Return diagnostics and do not lock the suite",
         "Locked-suite status and digest"),
        ("E4", "Request code for the confirmed task", "Return generated candidate files",
         "Inspect files or request regeneration", "Generate a replacement candidate",
         "[generation succeeds]", "Display the new candidate and its metadata",
         "[generation fails]", "Keep prior output and display the failure state",
         "Candidate files and stage state"),
        ("E5", "Start verification for a candidate", "Run locked tests and applicable checks",
         "Request verification evidence", "Collect verdict, metrics, logs, and diagnostics",
         "[required checks pass]", "Mark the candidate eligible for the next stage",
         "[failure, unavailable, or error]", "Preserve the non-pass state and its evidence",
         "Verification record and next action"),
        ("E6", "Request repair for a failed baseline", "Classify findings and prepare bounded feedback",
         "Review the candidate and request re-verification", "Reapply the locked suite and record the iteration",
         "[repair budget remains]", "Record the iteration and permit the next attempt",
         "[budget exhausted or still failing]", "Keep the unresolved result; do not mark it verified",
         "Repair history and verification result"),
        ("E7", "Open optimization for a verified baseline", "Show eligible baseline and optimization controls",
         "Select a transformation and start the run", "Return worker analysis and differential-check outcome",
         "[backend retest passes]", "Apply the optimized candidate and record evidence",
         "[retest fails or is incomplete]", "Retain the original verified source",
         "Candidate, measurements, and applied / rejected state"),
        ("E8", "Open results or request session history", "Return stored snapshots and pipeline state",
         "Select a snapshot or request an export", "Generate a report or restore saved state",
         "[complete snapshot available]", "Return export or restore recorded artefacts",
         "[incomplete or failed snapshot]", "Preserve its status; do not imply completion",
         "Results, export, or resumed pipeline"),
    ]
    for epic, request1, response1, request2, response2, guard1, result1, guard2, result2, finish in cases:
        svg = SVG(1400, 1600, "", "")
        left, right = 160, 1240
        svg.actor(left, 58, "User")
        svg.rect(970, 55, 350, 72, "VeriFlow system", fill=PALE2, font=24, weight=700)
        svg.line(left, 190, left, 1560, arrow=False, dashed=True, color=MID, width=2)
        svg.line(right, 127, right, 1560, arrow=False, dashed=True, color=MID, width=2)
        def msg(y, text, response=False):
            x1, x2 = (right, left) if response else (left, right)
            svg.line(x1, y, x2, y, arrow=True, dashed=response, width=3)
            svg.text((left + right) / 2, y - 15, text, 23, INK, "middle")
        msg(235, request1)
        msg(335, response1, True)
        msg(435, request2)
        msg(535, response2, True)
        if epic == "E7":
            svg.rect(90, 580, 1220, 275, "", fill=WHITE, stroke=BORDER, radius=0, dash="10 7")
            svg.rect(90, 580, 110, 48, "opt", fill=PALE2, radius=0, font=21, weight=700)
            svg.text(235, 613, "[worker-side differential checks pass]", 20, INK, bold=True)
            msg(700, "Submit candidate for locked backend re-verification")
            msg(790, "Return backend retest verdict", True)
            alt_y, alt_h = 920, 500
            branch1_y, divider, branch2_y = 1085, 1170, 1310
            final_y = 1510
        else:
            alt_y, alt_h = 610, 570
            branch1_y, divider, branch2_y = 785, 895, 1045
            final_y = 1325
        svg.rect(90, alt_y, 1220, alt_h, "", fill=WHITE, stroke=BORDER, radius=0, dash="10 7")
        svg.rect(90, alt_y, 110, 48, "alt", fill=PALE2, radius=0, font=21, weight=700)
        svg.text(235, alt_y + 34, guard1, 20, INK, bold=True)
        svg.line(right, branch1_y, left, branch1_y, arrow=True, dashed=True, width=3)
        svg.text((left + right) / 2, branch1_y - 15, result1, 21, INK, "middle")
        svg.line(90, divider, 1310, divider, arrow=False, dashed=True, color=MID, width=2)
        svg.text(235, divider + 34, guard2, 20, INK, bold=True)
        svg.line(right, branch2_y, left, branch2_y, arrow=True, dashed=True, width=3)
        svg.text((left + right) / 2, branch2_y - 15, result2, 21, INK, "middle")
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
    """Decision-based landscape workflow diagrams for each epic."""
    output = Path(__file__).resolve().parents[1] / "figures" / "chapter4"
    # Each epic has a left-to-right happy path, two explicit validation gates,
    # and visible exception outcomes. Text is concise so it remains legible on
    # an A4 landscape page.
    specs = [
      ("E1", "Account, Profile, Session and Provider Configuration",
       [("start","terminal","Open workbench",[]),
        ("path","decision","Choose access path",["email / password", "Google / GitHub / recovery"]),
        ("identity","process","Submit account or provider data",["Google profile fields; GitHub code exchange", "or local account form"]),
        ("otp","decision","OTP required and valid?",["six-digit code; expiry", "attempt limit"]),
        ("account","process","Load or create user",["create session; load profile", "save supported settings"]),
        ("provider","decision","Provider setup usable?",["test connection; keep secrets private"]),
        ("ready","terminal","Workbench ready",[])],
       [("otp","Invalid / expired",790,"Reject code",["safe error; retry if allowed"]),
        ("provider","No",1250,"Show provider error",["correct settings and retest"])]),
      ("E2", "Task Selection and Interface Contract",
       [("start","terminal","Start task setup",[]),
        ("source","decision","Choose task source",["custom prompt or benchmark"]),
        ("select","process","Enter prompt or select problem",["search HumanEval+, MBPP+", "or APPS+; outputs stay hidden"]),
        ("selected","decision","Task usable?",["non-empty / selected"]),
        ("contract","process","Extract and review interface",["function name, signature, docs", "or stdin/stdout contract"]),
        ("valid","decision","Contract complete?",["required fields valid and clear"]),
        ("done","terminal","Confirm; proceed to E3",[])],
       [("selected","No",790,"Keep task picker open",["show prompt error or refine search"]),
        ("valid","No",1250,"Return to contract review",["identify missing fields; do not advance"])]),
      ("E3", "Independent Test Generation, Stub Validation and Locking",
       [("start","terminal","Confirmed task + contract",[]),
        ("generate","process","Generate test draft",["task and contract only", "no solution code"]),
        ("parse","decision","Tests parse and are usable?",["syntax / structure check"]),
        ("stub","process","Run stub validation",["non-implemented stub; collect", "execution and vacuity evidence"]),
        ("approve","decision","Review and checks pass?",["user approves suite"]),
        ("lock","store","Normalize and hash suite",["SHA-256 digest; immutable", "locked test reference"]),
        ("done","terminal","Suite locked",["reused downstream"] )],
       [("parse","No",560,"Return parse feedback",["edit or regenerate; parse again"]),
        ("approve","Revise / error",1020,"Review and revalidate",["tool errors are not passes"])]),
      ("E4", "Candidate Code Generation and Inspection",
       [("start","terminal","Start code generation",[]),
        ("ready","decision","Task + provider ready?",["confirmed interface; settings"]),
        ("context","process","Build request and call provider",["prompt + interface only", "never locked tests"]),
        ("response","decision","Usable response and files?",["parse; validate paths"]),
        ("inspect","process","Store snapshot and inspect",["file tree, metadata, source", "copy / download available"]),
        ("action","decision","Proceed or regenerate?",["new code invalidates stale evidence"]),
        ("done","terminal","Proceed to E5",[])],
       [("ready","No",330,"Complete prerequisites",["task, contract or provider setup"]),
        ("response","No",790,"Show sanitized failure",["retain prior output; retry"]),
        ("action","Regenerate",1250,"Replace candidate",["clear dependent verification,", "repair and optimization state"])]),
      ("E5", "Verification and Diagnostic Review",
       [("start","terminal","Select candidate",[]),
        ("ready","decision","Candidate + locked suite ready?",["snapshot and digest match"]),
        ("prepare","process","Prepare isolated run",["configured environment and limits"]),
        ("execute","process","Execute configured checks",["mandatory gates and applicable", "supplementary checks"]),
        ("complete","decision","Run complete within limits?",["capture status for every check"]),
        ("aggregate","process","Aggregate verdict and evidence",["tests, metrics, logs, diagnostics"]),
        ("pass","decision","Required gates pass?",["only this outcome permits VERIFIED"] )],
       [("ready","No",330,"Return to prerequisite",["identify missing candidate / lock"]),
        ("complete","No",1020,"Record unresolved run",["timeout / crash / runner error", "is not a pass"]),
        ("pass","Yes",1340,"Record VERIFIED evidence",["tie to snapshot and digest"]),
        ("pass","No",1200,"Record FAIL / unresolved",["retain evidence; inspect or repair"])]),
      ("E6", "Taxonomy-Guided Bounded Repair",
       [("start","terminal","Failed baseline available",[]),
        ("ready","decision","Actionable findings + budget?",["maximum two iterations"]),
        ("feedback","process","Map taxonomy; build feedback",["task + interface + diagnostics", "locked tests read-only"]),
        ("candidate","process","Request and parse repair",["preserve original baseline"]),
        ("protected","decision","Protected tests unchanged?",["reject test-file edits"]),
        ("verify","process","Reverify complete candidate",["same locked suite; record snapshot"]),
        ("pass","decision","Required gates pass?",["accept or retain unresolved"] )],
       [("ready","No",330,"Stop repair",["no third attempt; retain evidence"]),
        ("protected","No",1020,"Reject candidate",["explain protected-test change"]),
        ("pass","Yes",1340,"Keep verified snapshot",["preserve original + repair"]),
        ("pass","No",1200,"Record non-pass result",["retry only if budget remains"])]),
      ("E7", "Optimization, Revalidation, Cancel and Revert",
       [("start","terminal","Open optimizer",[]),
        ("eligible","decision","Verified baseline + lock?",["eligible starting state"]),
        ("capture","store","Capture exact baseline",["preserve code and evidence"]),
        ("worker","process","Run worker transformations",["AST search; differential + timing", "checks; show progress"]),
        ("gates","decision","Worker gates pass?",["candidate is not yet VERIFIED"]),
        ("backend","process","Run locked-suite backend retest",["same protected test reference"]),
        ("pass","decision","Backend verdict VERIFIED?",["only then apply candidate"] )],
       [("eligible","No",330,"Skip / block",["explain unmet baseline requirement"]),
        ("gates","No / cancel",1020,"Reject or terminate worker",["retain baseline; mark cancelled", "or failed, never success"]),
        ("pass","Yes",1340,"Apply verified candidate",["revert restores exact baseline"]),
        ("pass","No",1200,"Retain original baseline",["record retest evidence"])]),
      ("E8", "Compare, Export, Save, Search and Resume",
       [("start","terminal","Open results / history",[]),
        ("action","decision","Choose compare, export or history",["select available action"]),
        ("load","process","Load actual snapshots",["Original and available Repair 1 / 2"]),
        ("available","decision","Requested data available?",["snapshot / export / record"]),
        ("prepare","process","Compare, export or restore",["actual evidence only; remove secrets"]),
        ("state","decision","State complete and readable?",["keep incomplete stages explicit"]),
        ("done","terminal","Display or resume selected state",["no unearned success claims"] )],
       [("available","No",790,"Explain unavailable item",["refine history search or export"]),
        ("state","No",1250,"Flag unfinished / failed stages",["restore available evidence only"])]),
    ]
    # Portrait flowchart geometry, following conventional activity-diagram
    # reading order: start at the top, follow the central path downward, and
    # use side branches for exceptions and revisions.
    center_x = 500
    main_y = [150, 340, 530, 720, 910, 1100, 1290]
    dims = {"terminal": (360, 130), "process": (420, 136),
            "decision": (300, 166), "store": (390, 136)}

    def draw_node(svg, node, cx, cy, branch=False):
        ident, kind, title, detail = node
        w, h = dims[kind]
        if branch:
            w, h = 220, 138
        if kind == "terminal" and not branch:
            svg.parts.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2}" ry="{h/2}" fill="{PALE2}" stroke="{BORDER}" stroke-width="2.4"/>')
        elif kind == "decision" and not branch:
            points = f'{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}'
            svg.parts.append(f'<polygon points="{points}" fill="{PALE2}" stroke="{BORDER}" stroke-width="2.4"/>')
        elif kind == "store" and not branch:
            x, y = cx-w/2, cy-h/2
            svg.parts.append(f'<path d="M {x} {y+13} C {x} {y-5} {x+w} {y-5} {x+w} {y+13} L {x+w} {y+h-13} C {x+w} {y+h+5} {x} {y+h+5} {x} {y+h-13} Z" fill="{PALE2}" stroke="{BORDER}" stroke-width="2.4"/>')
            svg.parts.append(f'<path d="M {x} {y+13} C {x} {y+32} {x+w} {y+32} {x+w} {y+13}" fill="none" stroke="{BORDER}" stroke-width="1.8"/>')
        else:
            svg.parts.append(f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="12" fill="{WHITE}" stroke="{BORDER}" stroke-width="2.4"/>')
        limit = 18 if branch else (24 if kind == "decision" else (24 if kind == "terminal" else 36))
        lines = []
        for value in [title] + detail:
            lines.extend(textwrap.wrap(value, width=limit, break_long_words=False,
                                        break_on_hyphens=False) or [""])
        font = 19 if branch else (20 if kind == "decision" else 22)
        step = 25
        y0 = cy-(len(lines)-1)*step/2+5
        for i, line in enumerate(lines):
            svg.text(cx, y0+i*step, line, font, INK, "middle", i == 0)

    for epic, title, main, branches in specs:
        svg = SVG(1000, 1400, "", "")
        svg.text(center_x, 48, f"{epic} — {title}", 25, INK, "middle", True)
        svg.text(center_x, 77, "Main path flows downward • labeled side paths show exceptions and recovery", 13, MID, "middle")

        # Downward primary route with explicit continuation labels at gates.
        for i in range(len(main)-1):
            src, dst = main[i], main[i+1]
            sh = dims[src[1]][1]
            dh = dims[dst[1]][1]
            label = "Yes" if src[1] == "decision" else None
            svg.line(center_x, main_y[i]+sh/2, center_x,
                     main_y[i+1]-dh/2, label=label, width=2.5)

        # Side outcomes attach to the decision that emits them. Retry/review
        # outcomes loop back around the outside edge, as in the supplied sample.
        branch_layout = []
        per_gate = {}
        for i, (srcid, label, _old_x, btitle, bdetail) in enumerate(branches):
            idx = next(j for j, n in enumerate(main) if n[0] == srcid)
            side_index = per_gate.get(srcid, 0)
            per_gate[srcid] = side_index + 1
            side = -1 if side_index == 0 else 1
            cx = 120 if side < 0 else 880
            cy = main_y[idx]
            source = main[idx]
            edge_x = center_x + side * dims[source[1]][0]/2
            box_edge = cx - side * 110
            svg.line(edge_x, cy, box_edge, cy, label=label, width=2.2)
            branch_node = ((f"{srcid}-{i}", "process", btitle, bdetail), cx, cy)
            branch_layout.append((branch_node, srcid, idx, side, cy))

        for i, node in enumerate(main):
            draw_node(svg, node, center_x, main_y[i])

        for (branch_item, srcid, idx, side, cy) in branch_layout:
            node, branch_cx, _ = branch_item
            draw_node(svg, node, branch_cx, cy, branch=True)
            details = " ".join(node[3]).lower()
            retry_words = ("retry", "refine", "edit", "review", "correct",
                           "revalidate", "reapply", "regenerate", "retest")
            if any(word in details for word in retry_words):
                rail_x = 4 if side < 0 else 996
                start_x = branch_cx + side * 110
                target_idx = max(idx - 1, 0)
                target_node = main[target_idx]
                target_y = main_y[target_idx]
                target_x = center_x + side * dims[target_node[1]][0]/2
                svg.path(f'M {start_x} {cy} L {rail_x} {cy} L {rail_x} {target_y} L {target_x} {target_y}',
                         width=1.8)

        svg.save(f"workflow_epic_{epic}", output)


if __name__ == "__main__":
    architecture()
    workflow()
    persistence()
    postgres_schema()
    epic_sequences()
    nosql_model()
    epic_workflows()
