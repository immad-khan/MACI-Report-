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
            f'<text x="{width/2}" y="42" text-anchor="middle" font-family="{FONT}" font-size="25" font-weight="700" fill="{INK}">{escape(title)}</text>',
        ]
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
        self.parts.append(f'<text x="{x+20}" y="{y+25}" font-family="{FONT}" font-size="15" font-weight="700" fill="{INK}">{escape(heading)}</text>')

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

    def save(self, stem):
        self.parts.insert(1, '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8.7" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#17191c"/></marker></defs>')
        self.parts.append("</svg>")
        svg = "\n".join(self.parts)
        svg_path = OUT / f"{stem}.svg"
        svg_path.write_text(svg, encoding="utf-8")
        print(f"wrote {svg_path.name}")


def architecture():
    s = SVG(1500, 1040, "MACI / VeriFlow — Software Architecture", "Logical component view checked against the application and experiment-runner source")
    s.band(42, 100, 1416, 145, "CLIENT / PRESENTATION")
    s.rect(75, 140, 850, 78, "React + TypeScript workbench", ["Prompt / benchmark · interface contract · test review and lock", "Code explorer · verification / repair · results, history and export"], PALE2, font=14, weight=700)
    s.rect(975, 140, 440, 78, "Browser optimizer worker", ["Pyodide / WebAssembly · AST and cost-guided search", "Differential checks · performance measurements"], WHITE, font=13, weight=700)

    s.band(42, 275, 1416, 178, "APPLICATION SERVICES — ASP.NET CORE WEB API")
    s.rect(70, 325, 300, 92, "API and orchestration", ["Controllers · request validation", "generation / repair coordination"], WHITE, font=13, weight=700)
    s.rect(405, 325, 300, 92, "LLM provider integration", ["Provider adapters and prompt builders", "generation and repair requests"], WHITE, font=13, weight=700)
    s.rect(740, 325, 300, 92, "Verification services", ["Syntax · imports · locked pytest", "runtime / resources · strict web gates"], WHITE, font=13, weight=700)
    s.rect(1075, 325, 340, 92, "Benchmark services", ["Task catalogue · run metadata", "summaries and report endpoints"], WHITE, font=13, weight=700)

    s.band(42, 485, 1416, 165, "PYTHON VERIFICATION AND RESEARCH RUNTIME")
    s.rect(70, 530, 410, 82, "Python test runtime", ["Server-managed subprocess / temporary workspace", "Pytest · Hypothesis when supported"], WHITE, font=13, weight=700)
    s.rect(545, 530, 410, 82, "Verification gates", ["Locked suite · import / runtime / resource gates", "overfitting rules · applicable PBT / metamorphic checks"], WHITE, font=13, weight=700)
    s.rect(1020, 530, 395, 82, "TIVR research runner", ["Offline benchmark cohorts · manifests · caching", "paired-run summaries and artifacts"], WHITE, font=13, weight=700)

    s.band(42, 680, 1416, 150, "PERSISTENCE, CONFIGURATION AND INPUT DATA")
    s.rect(70, 720, 410, 78, "Neon PostgreSQL / EF Core", ["Web accounts and pipeline snapshots", "verification / optimization audit records"], WHITE, font=13, weight=700)
    s.rect(545, 720, 410, 78, "SQLite experiment store", ["experiment_runs → problem_runs → problem_rounds", "Independent experiment persistence"], WHITE, font=13, weight=700)
    s.rect(1020, 720, 395, 78, "Benchmark and shared resources", ["HumanEval+ · MBPP+ · APPS+ suites", "taxonomy and JSON / JSONL configuration"], WHITE, font=13, weight=700)

    s.band(42, 860, 1416, 128, "EXTERNAL SYSTEMS")
    s.rect(75, 900, 410, 66, "Configured LLM APIs", ["Used for generation and repair"], PALE2, font=13, weight=700)
    s.rect(545, 900, 410, 66, "Identity / messaging providers", ["Google / GitHub OAuth · email / SMS OTP"], PALE2, font=13, weight=700)
    s.rect(1020, 900, 395, 66, "Hosting services", ["Vercel frontend · Render API · Neon database"], PALE2, font=13, weight=700)

    # Layer connectors stay in whitespace between the bands; subsystem links
    # are documented in the sequence and workflow figures, not drawn as guesses.
    for x in (750,):
        s.line(x, 245, x, 275)
        s.line(x, 453, x, 485)
        s.line(x, 650, x, 680)
        s.line(x, 830, x, 860)
    s.text(750, 1018, "Backend subprocess verification is not a hardened multi-tenant sandbox.", 12, MID, "middle")
    s.save("software_architecture")


def sequence():
    s = SVG(1120, 1360, "System Sequence Diagram — Generate, Verify and Improve", "System boundary interactions; optional and failure paths are shown explicitly")
    # Actor / system lifelines
    s.actor(110, 108, "Developer")
    s.rect(630, 92, 350, 54, "MACI / VeriFlow system", fill=PALE2, font=18, weight=700)
    s.line(805, 146, 805, 1300, arrow=False, dashed=True, color=MID, width=1.6)
    s.line(110, 220, 110, 1290, arrow=False, dashed=True, color=MID, width=1.6)
    def msg(y, label, response=False, number=None):
        a, b = (805,110) if response else (110,805)
        s.line(a, y, b, y, arrow=True, dashed=response, width=1.8)
        s.text((a+b)/2, y-9, f"{number}. {label}" if number else label, 14, INK, "middle")
    msg(210, "Submit task / select benchmark and confirm interface", number="1")
    msg(270, "Confirm interface; bind suite while keeping benchmark oracle private", True, "2")
    msg(335, "Request code generation", number="3")
    msg(395, "Return candidate files", True, "4")
    msg(460, "Start verification with locked-suite reference", number="5")
    msg(520, "Return verdict, gate outcomes and diagnostics", True, "6")
    # Alt block
    s.rect(250, 555, 720, 285, "", fill=WHITE, stroke=BORDER, radius=0, dash="8 5")
    s.rect(250, 555, 136, 34, "alt", fill=PALE2, radius=0, font=14, weight=700)
    s.text(405, 578, "[baseline unresolved]", 14, INK, bold=True)
    msg(630, "Initiate bounded repair (up to configured iteration budget)", number="7")
    msg(690, "Return repaired candidate and re-verification evidence", True, "8")
    s.line(250, 725, 970, 725, arrow=False, dashed=True, color=MID, width=1.4)
    s.text(405, 750, "[baseline is VERIFIED]", 14, INK, bold=True)
    msg(785, "Open optional optimization", number="9")
    s.rect(250, 870, 720, 320, "", fill=WHITE, stroke=BORDER, radius=0, dash="8 5")
    s.rect(250, 870, 136, 34, "opt", fill=PALE2, radius=0, font=14, weight=700)
    s.text(405, 893, "[optimization requested for verified baseline]", 14, INK, bold=True)
    msg(955, "Run browser-worker optimization and differential checks", number="10")
    msg(1015, "Submit candidate for backend retest using same suite", number="11")
    msg(1075, "Return retest verdict; apply only if VERIFIED", True, "12")
    s.line(250, 1110, 970, 1110, arrow=False, dashed=True, color=MID, width=1.4)
    s.text(405, 1135, "[retetest fails / is incomplete]", 14, INK, bold=True)
    msg(1160, "Keep original verified source; report rejected candidate", True, "13")
    msg(1240, "Display or export final evidence and available snapshots", True, "14")
    s.text(560, 1320, "Locked tests remain server-side; the diagram does not imply every optional check runs for every task.", 12, MID, "middle")
    s.save("system_sequence")


def workflow():
    s = SVG(1200, 1350, "Generate–Verify–Repair–Optimize Workflow", "White-background monochrome workflow aligned with the current workbench and verification gates")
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
    s.text(600,1305,"A failing baseline cannot be upgraded by optimization; missing or skipped required evidence is not a pass.",12,MID,"middle")
    s.save("verification_workflow")


def persistence():
    s = SVG(1400, 900, "Persistence Model — Web Application and Research Runner", "Two independent persistence stores; relationships reflect the current EF model and SQLite DDL")
    # two stores
    s.band(45, 100, 635, 680, "WEB APPLICATION — PostgreSQL / EF CORE", fill=PALE)
    s.band(720, 100, 635, 680, "EXPERIMENT RUNNER — SQLITE", fill=PALE)
    def entity(x,y,w,title,fields,h=145):
        s.rect(x,y,w,h,"",fill=WHITE,radius=2)
        s.rect(x,y,w,34,title,fill=PALE2,radius=2,font=15,weight=700)
        for i,f in enumerate(fields): s.text(x+12,y+58+i*19,f,12,INK)
    entity(80,160,260,"users",["PK Id", "Name, Email (unique), Phone", "PasswordHash, Provider / ProviderId", "LLM settings + timestamps"],155)
    entity(380,160,260,"audit_generations",["PK Id", "Prompt, model, provider", "GeneratedFilesJson", "PipelineStateJson / stage", "UserId (logical; no FK mapped)"],175)
    entity(80,400,260,"verification_runs",["PK Id", "OverallVerdict, PassRate", "passed / failed / skipped counts", "TechniquesJson, MetricsJson", "CreatedAt"],175)
    entity(380,400,260,"optimization_runs",["PK Id", "OriginalPrompt", "IterationsJson", "RepairSuccessRate", "CreatedAt"],155)
    s.text(360,665,"No relationships are configured between these four web entities in the current EF model.",12,MID,"middle")
    entity(755,160,260,"experiment_runs",["PK run_id", "created_at, model, mode", "iterations, seed", "config_json"],155)
    entity(1055,360,260,"problem_runs",["PK problem_run_id", "FK run_id", "benchmark, problem_id", "pass / round / bug labels", "duration, completed_at"],175)
    entity(755,560,260,"problem_rounds",["PK round_id", "FK problem_run_id", "round_number, prompt / response", "code_snapshot, pass / bug data", "tokens, duration, created_at"],175)
    s.path("M 1015 238 H 1035 V 405 H 1055", label="1 → many", lx=1035, ly=320)
    s.path("M 1055 445 H 1035 V 645 H 1015", label="1 → many", lx=1035, ly=555)
    s.text(1038,745,"SQLite foreign keys are defined in SqliteExperimentStorage.cs.",11,MID,"middle")
    s.save("persistence_model")


def postgres_schema():
    s = SVG(1400, 780, "PostgreSQL Web Schema — Current EF Entities", "Field summaries from Backend/Data/Entities and AppDbContext; JSON payloads use text columns")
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
    s.text(700,630,"The EF model configures a unique index on users.Email; no cross-entity FK is configured here.",13,MID,"middle")
    s.text(700,665,"This is a field-level summary, not a migration or a claim about production schema drift.",12,MID,"middle")
    s.save("postgres_schema")


if __name__ == "__main__":
    architecture()
    sequence()
    workflow()
    persistence()
    postgres_schema()
