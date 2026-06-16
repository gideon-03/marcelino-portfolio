"""
Marcelino V Siputa — Individual Web Portfolio
Computer Programming I · Semester 1, 2026
Built with Flet Python Framework
Theme: Purple & Violet
"""

import flet as ft
import base64
import os
import math
import threading
import time

# ─── PATHS ────────────────────────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

def asset(name):
    return os.path.join(ASSETS_DIR, name)

def b64(path):
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def data_uri(path, mime="image/jpeg"):
    if not os.path.exists(path):
        return ""
    return f"data:{mime};base64,{b64(path)}"

def get_img(name, mime="image/jpeg"):
    mapping = {
        "profile.jpg":     ("PROFILE_B64", "image/jpeg"),
        "commits.png":     ("COMMITS_B64", "image/png"),
        "github_repo.png": ("REPO_B64",    "image/png"),
    }
    path = asset(name)
    if os.path.exists(path):
        return data_uri(path, mime)
    try:
        import assets_data
        if name in mapping:
            var_name, detected_mime = mapping[name]
            encoded = getattr(assets_data, var_name, "")
            if encoded:
                return f"data:{detected_mime};base64,{encoded}"
    except ImportError:
        pass
    return ""

# ─── PURPLE & VIOLET THEME ────────────────────────────────────────────────────
BG       = "#0C0A14"
SURFACE  = "#110D1E"
SURFACE2 = "#171028"
PURPLE   = "#A855F7"
PURPLE2  = "#7C3AED"
PUR_DIM  = "#1A0D30"
PUR_BDR  = "#3B1F6E"
MUTED    = "#7A6E9A"
TEXT     = "#EDE9F5"
CODE_BG  = "#090612"
CODE_FG  = "#C084FC"
PINK     = "#F472B6"
GREEN    = "#4ADE80"

# ─── HELPERS ──────────────────────────────────────────────────────────────────

def pad(h=0, v=0, l=0, r=0, t=0, b=0):
    if h or v:
        return ft.Padding(left=h, right=h, top=v, bottom=v)
    return ft.Padding(left=l, right=r, top=t, bottom=b)

def mgn(l=0, r=0, t=0, b=0):
    return ft.Margin(left=l, right=r, top=t, bottom=b)

def bdr(width, color):
    s = ft.BorderSide(width=width, color=color)
    return ft.Border(left=s, right=s, top=s, bottom=s)

def bdr_left(width, color):
    return ft.Border(
        left=ft.BorderSide(width=width, color=color),
        right=ft.BorderSide(width=0, color="transparent"),
        top=ft.BorderSide(width=0, color="transparent"),
        bottom=ft.BorderSide(width=0, color="transparent"),
    )

def br(r=12):
    return ft.BorderRadius(top_left=r, top_right=r,
                           bottom_left=r, bottom_right=r)

def lbl(text):
    return ft.Text(text.upper(), size=11, color=PURPLE,
                   weight=ft.FontWeight.W_500)

def ttl(text):
    return ft.Text(text, size=28, color=TEXT,
                   weight=ft.FontWeight.BOLD, font_family="Georgia")

def purple_bar():
    return ft.Container(
        width=40, height=3,
        bgcolor=PURPLE,
        border_radius=br(2),
        margin=mgn(b=20),
    )

def hdr(label, text):
    return ft.Column(spacing=5,
                     controls=[lbl(label), ttl(text), purple_bar()])

def chip(text):
    return ft.Container(
        content=ft.Text(text, size=10, color=PURPLE),
        padding=pad(h=8, v=3),
        border=bdr(0.5, PUR_BDR),
        border_radius=br(4),
        bgcolor=PUR_DIM,
    )

def code_blk(text):
    return ft.Container(
        content=ft.Text(text, font_family="monospace",
                        size=11, color=CODE_FG, selectable=True),
        bgcolor=CODE_BG,
        border=bdr(0.5, "#2A1050"),
        border_radius=br(8),
        padding=12,
        margin=mgn(t=7, b=7),
    )

def feat(text):
    return ft.Row(spacing=8, controls=[
        ft.Container(width=6, height=6,
                     bgcolor=PURPLE, border_radius=br(3)),
        ft.Text(text, size=12, color=MUTED),
    ])

def pbtn(text, url=None, on_click=None):
    return ft.ElevatedButton(
        content=ft.Text(text, size=13, color=BG,
                        weight=ft.FontWeight.W_500),
        bgcolor=PURPLE,
        url=url,
        on_click=on_click,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
    )

def obtn(text, url=None, on_click=None):
    return ft.OutlinedButton(
        content=ft.Text(text, size=13, color=PURPLE),
        url=url,
        on_click=on_click,
        style=ft.ButtonStyle(
            side=ft.BorderSide(0.5, PURPLE),
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
    )

def crow(icon, label, val, url=None):
    return ft.Container(
        content=ft.Row(spacing=10, controls=[
            ft.Text(icon, size=18),
            ft.Column(spacing=1, controls=[
                ft.Text(label.upper(), size=9, color=MUTED),
                ft.Text(val, size=13, color=TEXT, selectable=True),
            ]),
        ]),
        bgcolor=SURFACE,
        border=bdr(0.5, "#1E1035"),
        border_radius=br(10),
        padding=12,
        url=url,
    )

# ═══════════════════════════════════════════════════════════════════════════════
# SPINNING RING
# ═══════════════════════════════════════════════════════════════════════════════

def make_photo(profile_uri, page):
    SIZE   = 250
    RADIUS = 125

    ring = ft.Container(
        width=SIZE, height=SIZE,
        border=bdr(1.5, PUR_BDR),
        border_radius=br(RADIUS),
        rotate=ft.Rotate(angle=0),
        animate_rotation=ft.Animation(10000, ft.AnimationCurve.LINEAR),
    )

    # Three dots spinning — purple, pink, violet
    dot1 = ft.Container(width=10, height=10, bgcolor=PURPLE,
                        border_radius=br(5),
                        left=RADIUS - 5, top=0)
    dot2 = ft.Container(width=7, height=7, bgcolor=PINK,
                        border_radius=br(4),
                        left=RADIUS - 3, top=0)
    dot3 = ft.Container(width=6, height=6, bgcolor=PURPLE2,
                        border_radius=br(3),
                        left=RADIUS - 3, top=0)

    img_size = SIZE - 20
    photo = ft.Container(
        content=ft.Image(
            src=profile_uri,
            width=img_size, height=img_size,
            fit=ft.BoxFit.COVER,
            border_radius=br(img_size // 2),
        ),
        border=bdr(3, PURPLE),
        border_radius=br(img_size // 2 + 2),
        top=10, left=10,
    )

    stack = ft.Stack(width=SIZE, height=SIZE,
                     controls=[ring, dot1, dot2, dot3, photo])

    angle = [0.0]

    def spin():
        while True:
            angle[0] += 0.012
            if angle[0] > math.pi * 2:
                angle[0] -= math.pi * 2
            ring.rotate = ft.Rotate(angle=angle[0])
            # 3 dots evenly spaced
            for i, (dot, offset) in enumerate(
                    zip([dot1, dot2, dot3], [0, 2.09, 4.19])):
                a = angle[0] + offset
                dot.left = RADIUS + RADIUS * math.sin(a) - 5
                dot.top  = RADIUS - RADIUS * math.cos(a) - 5
            try:
                ring.update()
                dot1.update()
                dot2.update()
                dot3.update()
            except Exception:
                break
            time.sleep(0.04)

    threading.Thread(target=spin, daemon=True).start()
    return stack

# ═══════════════════════════════════════════════════════════════════════════════
# VIDEO
# ═══════════════════════════════════════════════════════════════════════════════

def open_video(page):
    launcher = ft.UrlLauncher()
    page.overlay.append(launcher)
    page.update()
    launcher.launch_url(
        "/assets/video_player.html",
        web_only_window_name="_self",
    )

# ═══════════════════════════════════════════════════════════════════════════════
# SECTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def build_home(profile_uri, page):
    contact_box = ft.Container(
        content=ft.Column(spacing=7, controls=[
            ft.Row(spacing=8, controls=[
                ft.Text("📧", size=13),
                ft.Text("marcelinovilly6@gmail.com",
                        color=TEXT, size=12, selectable=True),
            ]),
            ft.Row(spacing=8, controls=[
                ft.Text("📍", size=13),
                ft.Text("Namibia", color=TEXT, size=12),
            ]),
            ft.Row(spacing=8, controls=[
                ft.Text("🎓", size=13),
                ft.Text("UNAM · Mining Engineering Extended · Year 3",
                        color=TEXT, size=12),
            ]),
            ft.Row(spacing=8, controls=[
                ft.Text("⎇", size=13),
                ft.Text("github.com/marcelinovilly6-bit",
                        color=TEXT, size=12, selectable=True),
            ]),
        ]),
        bgcolor="#0A0714",
        border=bdr(0.5, "#1E1035"),
        border_radius=br(10),
        padding=14,
        margin=mgn(b=16),
    )

    hero_text = ft.Column(spacing=0, controls=[
        ft.Container(
            content=ft.Text(
                "✦  Mining Engineer · Developer · Namibia",
                size=11, color=PURPLE),
            bgcolor=PUR_DIM,
            border=bdr(0.5, PUR_BDR),
            border_radius=br(50),
            padding=pad(h=14, v=6),
            margin=mgn(b=16),
        ),
        ft.Text("MARCELINO", size=38, color=TEXT,
                weight=ft.FontWeight.BOLD, font_family="Georgia"),
        ft.Text("V Siputa", size=38, color=PURPLE,
                italic=True, font_family="Georgia",
                weight=ft.FontWeight.BOLD),
        ft.Container(height=12),
        ft.Container(
            content=ft.Text(
                "Mining Engineering Extended · MATLAB Developer · MechTek Contributor",
                size=12, color=MUTED,
            ),
            border=bdr_left(2, PURPLE),
            padding=pad(l=12),
            margin=mgn(b=14),
        ),
        ft.Text(
            "Third-year Mining Engineering Extended student at UNAM — contributor "
            "to the MechTek app, building the Worker Dashboard feature that allows "
            "mine workers to upload shift reports and media directly from the field.",
            size=13, color=MUTED,
        ),
        ft.Container(height=18),
        contact_box,
        ft.Row(spacing=10, wrap=True, controls=[
            pbtn("MATLAB Certificates"),
            obtn("GitHub Profile",
                 url="https://github.com/marcelinovilly6-bit"),
        ]),
    ])

    photo_col = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=10,
        controls=[
            ft.Container(height=10),
            ft.Container(
                content=ft.Text("UNAM · Year 3", size=11, color=PURPLE),
                bgcolor=SURFACE2,
                border=bdr(0.5, PUR_BDR),
                border_radius=br(8),
                padding=pad(h=10, v=5),
                margin=mgn(b=10),
            ),
            make_photo(profile_uri, page),
            ft.Container(height=6),
            ft.Container(
                content=ft.Text("Mining Eng. & Developer",
                                size=11, color=BG,
                                text_align=ft.TextAlign.CENTER),
                bgcolor=PURPLE,
                border_radius=br(8),
                padding=pad(h=12, v=6),
            ),
        ],
    )

    return ft.Container(
        bgcolor=BG,
        padding=pad(h=24, v=40),
        content=ft.ResponsiveRow(columns=12, controls=[
            ft.Column(col={"xs": 12, "md": 7}, controls=[hero_text]),
            ft.Column(col={"xs": 12, "md": 5},
                      horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                      controls=[photo_col]),
        ]),
    )


def build_timeline():
    ITEMS = [
        ("Week 1 · Onboarding", "Joining the MechTek Team",
         "Joined the 20-person MechTek development team as a third-year Mining "
         "Engineering Extended student. Studied the project architecture, set up "
         "the development environment, and was assigned the Worker Dashboard feature.",
         ["Onboarding", "Planning", "React Native"]),
        ("Week 2 · Setup", "Firebase & Repository Access",
         "Gained access to the shared GitHub repository (224032909/MechTek) and "
         "Firebase project. Cloned the repo, installed dependencies, and verified "
         "the app ran locally. Made first test commits to confirm write access.",
         ["GitHub", "Firebase", "Setup"]),
        ("Week 3 · UI Design", "Worker Dashboard Layout",
         "Designed and implemented the base layout of the Worker Dashboard screen — "
         "the main hub where mine workers view their assigned tasks, shift status, "
         "and submit reports. Used React Native components for cross-platform support.",
         ["UI Design", "Dashboard", "React Native"]),
        ("Week 4 · Media Upload", "WorkerDashboard.jsx — Media Upload Feature",
         "Built the media upload section of WorkerDashboard.jsx (commit: 99e250e). "
         "Implemented image and document picker integration so workers can attach "
         "site photos and PDF reports directly to their shift submissions.",
         ["Media Upload", "File Picker", "Firebase Storage"]),
        ("Week 5 · Integration", "Connecting Dashboard to Firebase",
         "Integrated the Worker Dashboard with Firestore to save and retrieve shift "
         "reports in real time. Implemented Firebase Storage upload for media files "
         "with progress tracking and error handling for poor network conditions.",
         ["Firebase", "Firestore", "Integration"]),
        ("Week 6 · MATLAB", "MATLAB Self-Paced Courses",
         "Completed 5 self-paced MATLAB courses on the MathWorks Learning Center "
         "covering Onramp, Fundamentals, Data Analysis, Signal Processing, and "
         "Machine Learning — applying concepts to mining data analysis scenarios.",
         ["MATLAB", "MathWorks", "Learning"]),
        ("Week 7 · Testing", "Cross-Platform Testing & Bug Fixes",
         "Tested the Worker Dashboard on Android devices available in the team. "
         "Fixed layout overflow issues on smaller screens and resolved a Firebase "
         "Storage permission error that prevented media uploads on some devices.",
         ["Testing", "Bug Fix", "Android"]),
        ("Week 8 · Final", "Code Review, Documentation & Demo",
         "Participated in the final code review cycle. Documented the Worker Dashboard "
         "component in the project README. Contributed to the app demo presented "
         "to the class cohort at the end of semester.",
         ["Code Review", "Documentation", "Demo"]),
    ]

    items = [
        ft.Container(
            content=ft.Column(spacing=7, controls=[
                ft.Row(spacing=8, controls=[
                    ft.Container(width=10, height=10,
                                 bgcolor=PURPLE, border_radius=br(5)),
                    ft.Text(w, size=10, color=PURPLE,
                            weight=ft.FontWeight.W_500),
                ]),
                ft.Text(t, size=14, color=TEXT,
                        weight=ft.FontWeight.W_500),
                ft.Text(b, size=12, color=MUTED),
                ft.Row(spacing=5, wrap=True,
                       controls=[chip(x) for x in tags]),
            ]),
            bgcolor=SURFACE,
            border=bdr(0.5, "#1E1035"),
            border_radius=br(10),
            padding=16,
            margin=mgn(b=10, l=14),
        )
        for w, t, b, tags in ITEMS
    ]

    return ft.Container(
        bgcolor=SURFACE,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=0, controls=[
            hdr("Assessment 1 of 4", "Project Timeline"),
            ft.Text(
                "Weekly log of Marcelino's contributions to MechTek — "
                "focused on the Worker Dashboard feature for mine field reporting.",
                size=13, color=MUTED,
            ),
            ft.Container(height=22),
            ft.Column(spacing=0, controls=items),
        ]),
    )


def build_github(commits_uri, repo_uri):
    COMMITS = [
        ("99e250e", "Jun 6, 2026",
         "Update (media upload part) WorkerDashboard.jsx",
         "Implemented the media upload section — image and document picker integration "
         "so workers can attach site photos and PDF reports to shift submissions."),
    ]

    commit_cards = [
        ft.Container(
            content=ft.Column(spacing=7, controls=[
                ft.Row(spacing=6, controls=[
                    ft.Container(width=7, height=7,
                                 bgcolor=PURPLE, border_radius=br(4)),
                    ft.Text(h, size=11, color=PURPLE,
                            font_family="monospace"),
                    ft.Text("·", color=MUTED, size=11),
                    ft.Text(d, size=10, color=MUTED),
                    ft.Container(
                        content=ft.Text("✓ Verified", size=8, color=GREEN),
                        bgcolor="#0A200A",
                        border=bdr(0.5, GREEN),
                        border_radius=br(3),
                        padding=pad(h=4, v=1),
                    ),
                ]),
                ft.Text(m, size=14, color=TEXT,
                        weight=ft.FontWeight.W_500),
                ft.Text(det, size=12, color=MUTED),
            ]),
            bgcolor=BG,
            border=bdr(0.5, "#1E1035"),
            border_radius=br(10),
            padding=16,
        )
        for h, d, m, det in COMMITS
    ]

    return ft.Container(
        bgcolor=BG,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=14, controls=[
            hdr("Assessment 2 of 4", "GitHub Evidence"),
            ft.Text(
                "Commit verified under marcelinovilly6-bit on the MechTek repository "
                "(224032909/MechTek). Screenshot confirms the contribution.",
                size=13, color=MUTED,
            ),
            ft.Container(height=4),
            # Screenshots
            ft.ResponsiveRow(columns=12, controls=[
                ft.Column(col={"xs": 12, "md": 8}, controls=[
                    ft.Text("Commit History", size=11, color=MUTED,
                            weight=ft.FontWeight.W_500),
                    ft.Container(height=6),
                    ft.Container(
                        content=ft.Image(src=commits_uri,
                                         fit=ft.BoxFit.CONTAIN,
                                         border_radius=br(8)),
                        border=bdr(0.5, PUR_BDR),
                        border_radius=br(8),
                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                        bgcolor=SURFACE2,
                    ),
                ]),
                ft.Column(col={"xs": 12, "md": 4}, controls=[
                    ft.Text("Repository", size=11, color=MUTED,
                            weight=ft.FontWeight.W_500),
                    ft.Container(height=6),
                    ft.Container(
                        content=ft.Image(src=repo_uri,
                                         fit=ft.BoxFit.CONTAIN,
                                         border_radius=br(8)),
                        border=bdr(0.5, PUR_BDR),
                        border_radius=br(8),
                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                        bgcolor=SURFACE2,
                    ),
                ]),
            ]),
            ft.Container(height=4),
            ft.Text("COMMIT LOG", size=10, color=PURPLE,
                    weight=ft.FontWeight.W_500),
            ft.Column(spacing=0, controls=commit_cards),
            ft.Container(
                content=ft.Column(spacing=8, controls=[
                    ft.Text("IMPACT SUMMARY", size=10, color=PURPLE,
                            weight=ft.FontWeight.W_500),
                    ft.Text(
                        "Marcelino's key contribution is the media upload feature in "
                        "WorkerDashboard.jsx — enabling mine workers to attach photos and "
                        "PDF reports to their shift submissions directly from the field. "
                        "This feature is essential for the MechTek app's goal of digitising "
                        "on-site reporting in the mining industry. The implementation uses "
                        "Firebase Storage with progress tracking and graceful error handling "
                        "for poor network conditions common in remote mining areas.",
                        size=12, color=MUTED,
                    ),
                    pbtn("⎇  View GitHub Profile",
                         url="https://github.com/marcelinovilly6-bit"),
                ]),
                bgcolor=SURFACE2,
                border=bdr_left(3, PURPLE),
                border_radius=br(10),
                padding=18,
            ),
        ]),
    )


def build_blog(page):
    POSTS = [
        ("Variables & Data Types",
         "Types in Mining Field Reports",
         "When building the Worker Dashboard, data types matter critically. "
         "A shift duration stored as a string instead of a number breaks all "
         "calculations. In JavaScript, always parse user inputs explicitly.",
         "const duration = parseFloat(inputValue);  // never trust raw input\n"
         "const timestamp = new Date().toISOString(); // string for storage\n"
         "const fileSize = parseInt(file.size, 10);   // int for comparisons",
         "Type errors in field reporting apps can cause lost data. Always validate and parse."),
        ("Functions & Scope",
         "Reusable Upload Functions",
         "The media upload feature in WorkerDashboard.jsx uses a single reusable "
         "uploadFile() function. Any worker document — photo, PDF, or video — "
         "passes through the same function, keeping the code DRY and testable.",
         "async function uploadFile(file, workerId, shiftId) {\n"
         "  const path = `shifts/${workerId}/${shiftId}/${file.name}`;\n"
         "  const ref = storageRef(storage, path);\n"
         "  await uploadBytes(ref, file);\n"
         "  return getDownloadURL(ref);\n}",
         "One function, any file type — the shift context is passed in, not hardcoded."),
        ("Loops & Iteration",
         "Processing Multiple File Uploads",
         "Workers often need to upload multiple photos per shift. A loop processes "
         "each file sequentially and collects the download URLs into an array "
         "that gets saved to Firestore alongside the shift report.",
         "const urls = [];\nfor (const file of selectedFiles) {\n"
         "  const url = await uploadFile(file, workerId, shiftId);\n"
         "  urls.push(url);\n  setProgress(prev => prev + 1);\n}\n"
         "await saveShiftReport({ ...reportData, mediaUrls: urls });",
         "Tracking progress inside the loop gives workers real-time upload feedback."),
        ("OOP & Classes",
         "Modelling a Shift Report",
         "A ShiftReport class bundles all the data a mine worker submits — worker ID, "
         "shift date, tasks completed, hazards noted, and media URLs. "
         "Methods handle validation before saving to Firestore.",
         "class ShiftReport {\n  constructor(workerId, shiftDate, tasks) {\n"
         "    this.workerId  = workerId;\n    this.shiftDate = shiftDate;\n"
         "    this.tasks     = tasks;\n    this.mediaUrls = [];\n  }\n"
         "  isValid() {\n    return this.tasks.length > 0 && this.workerId;\n  }\n}",
         "Encapsulating validation in the class prevents invalid reports from reaching the database."),
        ("APIs & Firebase",
         "Firebase Storage for Mine Field Media",
         "Firebase Storage handles the media files while Firestore stores the "
         "report metadata and download URLs. The two services work together — "
         "Storage for large files, Firestore for structured data.",
         "// Upload to Storage, save URL to Firestore\nconst url = await uploadFile(photo);\nawait addDoc(\n"
         "  collection(db, 'shiftReports'),\n  { workerId, date, mediaUrls: [url] }\n);",
         "Separating storage from metadata is the correct Firebase architecture pattern."),
        ("Mathematical Notation",
         "Shift Productivity: Σ Tasks Completed",
         "In mining, a worker's daily productivity is the sum of completed tasks "
         "across their shift. This is a direct application of sigma notation — "
         "and in code it becomes a simple reduce or sum call.",
         "# Total productivity = Σᵢ(task_weightᵢ × completedᵢ)\n"
         "productivity = sum(\n    task['weight'] for task in shift_tasks\n"
         "    if task['completed']\n)\nprint(f'Shift productivity score: {productivity}')",
         "Sigma notation in a mining context — the same maths that appears in MATLAB applies in Python."),
    ]

    cards = [
        ft.Column(col={"xs": 12, "md": 6}, controls=[
            ft.Container(
                content=ft.Column(spacing=0, controls=[
                    ft.Text(cat.upper(), size=9, color=PURPLE,
                            weight=ft.FontWeight.W_500),
                    ft.Container(height=4),
                    ft.Text(t, size=14, color=TEXT,
                            font_family="Georgia",
                            weight=ft.FontWeight.BOLD),
                    ft.Container(height=8),
                    ft.Text(b, size=12, color=MUTED),
                    code_blk(code),
                    ft.Text(b2, size=12, color=MUTED),
                ]),
                bgcolor=SURFACE,
                border=bdr(0.5, "#1E1035"),
                border_radius=br(12),
                padding=18,
            )
        ])
        for cat, t, b, code, b2 in POSTS
    ]

    return ft.Container(
        bgcolor=SURFACE,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=14, controls=[
            hdr("Assessment 3 of 4", "Technical Blog"),
            ft.Text(
                "Six 'Confidence in Concepts' posts — core programming concepts "
                "explained through the Worker Dashboard feature of MechTek.",
                size=13, color=MUTED,
            ),
            ft.Container(height=6),
            ft.ResponsiveRow(columns=12, spacing=14,
                             run_spacing=14, controls=cards),
            ft.Container(height=8),
            ft.Container(
                content=ft.Column(spacing=10, controls=[
                    ft.Row(spacing=10, controls=[
                        ft.Text("🎬", size=22),
                        ft.Column(spacing=2, controls=[
                            ft.Text("MechTek App Demo", size=15,
                                    color=TEXT,
                                    weight=ft.FontWeight.BOLD),
                            ft.Text(
                                "1-minute walkthrough of MechTek — "
                                "click below to watch it right here.",
                                size=12, color=MUTED,
                            ),
                        ]),
                    ]),
                    ft.Container(height=4),
                    ft.ElevatedButton(
                        content=ft.Text("▶  Watch Demo (plays here)",
                                        size=13, color=BG,
                                        weight=ft.FontWeight.W_500),
                        bgcolor=PURPLE,
                        on_click=lambda e: open_video(e.page),
                        style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=8),
                        ),
                    ),
                ]),
                bgcolor=SURFACE2,
                border=bdr(0.5, PUR_BDR),
                border_radius=br(12),
                padding=20,
            ),
        ]),
    )


def build_matlab():
    CERTS = [
        ("📊", "MATLAB Onramp",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=235933ee-1e98-43a8-8d44-f821c8b24d5a"),
        ("📈", "MATLAB Fundamentals",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=4afa3884-f742-4526-b637-c867314747d1"),
        ("🔢", "MATLAB Data Analysis",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=1c10cf57-4cb9-45e3-ac56-759e8dc75b39"),
        ("📐", "Signal Processing Onramp",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=241d548c-2101-4051-92f5-c2d226832d25"),
        ("🤖", "Machine Learning Onramp",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=f89c5e7b-d1dd-4bed-adc9-803e0db7b86b"),
    ]

    cert_cards = [
        ft.Column(col={"xs": 12, "md": 6, "lg": 4}, controls=[
            ft.Container(
                content=ft.Row(
                    spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        ft.Container(
                            content=ft.Text(ico, size=18),
                            width=40, height=40,
                            bgcolor=PUR_DIM,
                            border=bdr(0.5, PUR_BDR),
                            border_radius=br(8),
                            alignment=ft.Alignment(x=0, y=0),
                        ),
                        ft.Column(spacing=5, controls=[
                            ft.Text(nm, size=13, color=TEXT,
                                    weight=ft.FontWeight.W_500),
                            ft.Text("MathWorks · 2026",
                                    size=10, color=MUTED),
                            ft.Container(
                                content=ft.Text("Completed ✓",
                                                size=9, color=GREEN),
                                bgcolor="#0A200A",
                                border=bdr(0.5, GREEN),
                                border_radius=br(3),
                                padding=pad(h=5, v=2),
                            ),
                            ft.ElevatedButton(
                                content=ft.Text("View Certificate ↗",
                                                size=10, color=BG),
                                bgcolor=PURPLE,
                                url=url,
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=6),
                                    padding=ft.Padding(
                                        left=8, right=8, top=3, bottom=3),
                                ),
                            ),
                        ]),
                    ],
                ),
                bgcolor=BG,
                border=bdr(0.5, "#1E1035"),
                border_radius=br(10),
                padding=12,
            )
        ])
        for ico, nm, url in CERTS
    ]

    return ft.Container(
        bgcolor=BG,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=14, controls=[
            hdr("Assessment 4 of 4", "MATLAB Achievement Hub"),
            ft.Text(
                "Completed 5 self-paced courses on the MathWorks Learning Center — "
                "covering Onramp, Fundamentals, Data Analysis, Signal Processing, "
                "and Machine Learning. Each certificate is directly verifiable.",
                size=13, color=MUTED,
            ),
            ft.Container(height=6),
            ft.ResponsiveRow(columns=12, spacing=10,
                             run_spacing=10, controls=cert_cards),
        ]),
    )


def build_app():
    phone = ft.Container(
        width=190, height=340,
        bgcolor=SURFACE2,
        border=bdr(2, PUR_BDR),
        border_radius=br(30),
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        padding=pad(h=10, v=14),
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
            controls=[
                ft.Container(width=55, height=14, bgcolor=BG,
                             border_radius=ft.BorderRadius(0, 0, 7, 7)),
                ft.Container(height=10),
                ft.Container(
                    width=52, height=52,
                    content=ft.Text("⚙️", size=26,
                                    text_align=ft.TextAlign.CENTER),
                    bgcolor=PURPLE,
                    border_radius=br(12),
                    alignment=ft.Alignment(x=0, y=0),
                ),
                ft.Text("MechTek", size=13, color=TEXT,
                        weight=ft.FontWeight.W_500),
                ft.Text("Worker Dashboard\nField Reporting",
                        size=10, color=MUTED,
                        text_align=ft.TextAlign.CENTER),
            ],
        ),
    )

    info = ft.Column(spacing=10, controls=[
        ft.Text("MechTek — Worker Dashboard",
                size=22, color=TEXT,
                font_family="Georgia", weight=ft.FontWeight.BOLD),
        ft.Text(
            "MechTek is a cross-disciplinary engineering app serving "
            "Metallurgical, Mining, and Civil Engineering modules. "
            "Marcelino's contribution is the Worker Dashboard — the field "
            "reporting hub that allows mine workers to submit shift reports "
            "with photos and documents directly from the mine site.",
            size=12, color=MUTED,
        ),
        ft.Column(spacing=5, controls=[
            feat("Worker Dashboard with shift task overview"),
            feat("Media upload — photos and PDF reports from the field"),
            feat("Firebase Storage integration with progress tracking"),
            feat("Offline-resilient error handling for poor connectivity"),
            feat("Real-time Firestore sync for shift report submission"),
        ]),
        ft.Container(height=6),
        obtn("⎇  View on GitHub",
             url="https://github.com/marcelinovilly6-bit"),
    ])

    return ft.Container(
        bgcolor=SURFACE,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=20, controls=[
            hdr("The Project", "MechTek App"),
            ft.ResponsiveRow(columns=12, spacing=28, controls=[
                ft.Column(col={"xs": 12, "md": 7}, controls=[info]),
                ft.Column(col={"xs": 12, "md": 5},
                          horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                          controls=[phone]),
            ]),
        ]),
    )


def build_contact():
    def stat(label, val):
        return ft.Column(spacing=0, controls=[
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text(label, size=12, color=MUTED),
                    ft.Text(val, size=12, color=PURPLE,
                            weight=ft.FontWeight.W_500),
                ],
            ),
            ft.Divider(color="#1E1035", height=1),
        ])

    facts = ft.Container(
        content=ft.Column(spacing=8, controls=[
            ft.Text("Quick Facts", size=15, color=TEXT,
                    font_family="Georgia", weight=ft.FontWeight.BOLD),
            ft.Divider(color="#1E1035", height=1),
            stat("MATLAB Courses",   "5 completed"),
            stat("GitHub Commits",   "1 verified"),
            stat("Feature Built",    "Worker Dashboard"),
            stat("Languages",        "Python · JS · MATLAB"),
            stat("Blog Posts",       "6 concepts"),
        ]),
        bgcolor=SURFACE,
        border=bdr(0.5, "#1E1035"),
        border_radius=br(12),
        padding=18,
    )

    left = ft.Column(spacing=12, controls=[
        ft.Text("Let's Connect", size=22, color=TEXT,
                font_family="Georgia", weight=ft.FontWeight.BOLD),
        ft.Text(
            "Whether it's about MechTek, MATLAB, or mining software — reach out.",
            size=12, color=MUTED,
        ),
        crow("📧", "Email", "marcelinovilly6@gmail.com",
             "mailto:marcelinovilly6@gmail.com"),
        crow("⎇",  "GitHub", "marcelinovilly6-bit",
             "https://github.com/marcelinovilly6-bit"),
        crow("📍", "Location", "Namibia"),
        crow("🎓", "Institution",
             "UNAM · Mining Engineering Extended · Year 3"),
    ])

    return ft.Container(
        bgcolor=BG,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=14, controls=[
            hdr("Get in Touch", "Contact"),
            ft.ResponsiveRow(columns=12, spacing=28, controls=[
                ft.Column(col={"xs": 12, "md": 7}, controls=[left]),
                ft.Column(col={"xs": 12, "md": 5}, controls=[facts]),
            ]),
            ft.Container(height=16),
            ft.Text(
                "© 2026  Marcelino V Siputa · UNAM Mining Engineering",
                size=11, color=MUTED,
                text_align=ft.TextAlign.CENTER,
            ),
        ]),
    )

# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════

LABELS    = ["Home","Timeline","GitHub","Blog","MATLAB","App","Contact"]
ICONS_OFF = [
    ft.Icons.HOME_OUTLINED,   ft.Icons.TIMELINE_OUTLINED,
    ft.Icons.CODE_OUTLINED,   ft.Icons.ARTICLE_OUTLINED,
    ft.Icons.SCHOOL_OUTLINED, ft.Icons.PHONE_ANDROID_OUTLINED,
    ft.Icons.MAIL_OUTLINED,
]
ICONS_ON = [
    ft.Icons.HOME,   ft.Icons.TIMELINE,
    ft.Icons.CODE,   ft.Icons.ARTICLE,
    ft.Icons.SCHOOL, ft.Icons.PHONE_ANDROID,
    ft.Icons.MAIL,
]


def main(page: ft.Page):
    page.title      = "Marcelino V Siputa | Portfolio"
    page.bgcolor    = BG
    page.theme_mode = ft.ThemeMode.DARK
    page.padding    = 0
    page.scroll     = None

    profile_uri = get_img("profile.jpg",     "image/jpeg")
    commits_uri = get_img("commits.png",     "image/png")
    repo_uri    = get_img("github_repo.png", "image/png")

    # Colour-cycling blob — purple theme
    blob = ft.Container(
        width=500, height=500,
        border_radius=br(250),
        bgcolor=PURPLE,
        opacity=0.04,
        blur=ft.Blur(sigma_x=80, sigma_y=80),
        right=-100, top=-100,
    )
    COLOURS = [PURPLE, PINK, PURPLE2, "#6366F1", "#A855F7"]
    idx = [0]

    def cycle():
        while True:
            time.sleep(3)
            idx[0] = (idx[0] + 1) % len(COLOURS)
            blob.bgcolor = COLOURS[idx[0]]
            try:
                blob.update()
            except Exception:
                break

    threading.Thread(target=cycle, daemon=True).start()

    def wrap(section):
        return ft.Column(
            scroll=ft.ScrollMode.AUTO,
            expand=True,
            spacing=0,
            controls=[ft.Stack(expand=True,
                               controls=[blob, section])],
        )

    pages = [
        wrap(build_home(profile_uri, page)),
        wrap(build_timeline()),
        wrap(build_github(commits_uri, repo_uri)),
        wrap(build_blog(page)),
        wrap(build_matlab()),
        wrap(build_app()),
        wrap(build_contact()),
    ]

    current_idx = [0]
    content_area = ft.Container(
        content=pages[0],
        expand=True,
        bgcolor=BG,
    )

    def make_rail(selected=0):
        return ft.NavigationRail(
            selected_index=selected,
            label_type=ft.NavigationRailLabelType.ALL,
            bgcolor=SURFACE,
            indicator_color=PUR_DIM,
            indicator_shape=ft.RoundedRectangleBorder(radius=8),
            selected_label_text_style=ft.TextStyle(color=PURPLE, size=10),
            unselected_label_text_style=ft.TextStyle(color=MUTED, size=10),
            min_width=80,
            destinations=[
                ft.NavigationRailDestination(
                    icon=ICONS_OFF[i], selected_icon=ICONS_ON[i],
                    label=LABELS[i],
                )
                for i in range(7)
            ],
            leading=ft.Container(
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=1,
                    controls=[
                        ft.Text("M.", size=20, color=PURPLE,
                                font_family="Georgia",
                                weight=ft.FontWeight.BOLD),
                        ft.Text("FOLIO", size=8, color=MUTED),
                    ],
                ),
                margin=mgn(b=4),
            ),
            on_change=lambda e: go(e.control.selected_index),
        )

    def make_bottom_nav(selected=0):
        return ft.NavigationBar(
            selected_index=selected,
            bgcolor=SURFACE,
            indicator_color=PUR_DIM,
            destinations=[
                ft.NavigationBarDestination(
                    icon=ICONS_OFF[i], selected_icon=ICONS_ON[i],
                    label=LABELS[i],
                )
                for i in range(7)
            ],
            on_change=lambda e: go(e.control.selected_index),
        )

    def go(idx_val):
        current_idx[0]       = idx_val
        content_area.content = pages[idx_val]
        content_area.update()
        build_layout()

    def build_layout():
        idx_val = current_idx[0]
        w = page.width or 800
        page.controls.clear()
        if w < 620:
            page.add(ft.Column(
                expand=True, spacing=0,
                controls=[content_area, make_bottom_nav(idx_val)],
            ))
        else:
            page.add(ft.Row(
                expand=True, spacing=0,
                controls=[
                    make_rail(idx_val),
                    ft.VerticalDivider(width=1, color="#1E1035"),
                    content_area,
                ],
            ))
        page.update()

    page.on_resize = lambda e: build_layout()
    build_layout()


if __name__ == "__main__":
    ft.app(
        target=main,
        assets_dir=ASSETS_DIR,
        view=ft.AppView.WEB_BROWSER,
        port=int(os.environ.get("PORT", 8550)),
    )