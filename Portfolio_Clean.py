import flet
from flet import (
    AppBar, Page, Container, Column, Row, Text, TextField, Button,
    ButtonStyle, TextStyle,
    Tab, Tabs, TabBar, TabBarView, TabAlignment, ListView, IconButton,
    Card, Icon, Divider, Checkbox, Image,
    icons, Colors, border_radius, Padding, Border, MainAxisAlignment, CrossAxisAlignment,
    ClipBehavior
)
import json
import os
from datetime import datetime
from flet_video import Video, VideoMedia
 
# ============================================================================
# BRIGHT COLOR SCHEME - Modern & Attractive
# ============================================================================
BG_MAIN = "#A32274"
BG_SECONDARY = "#DC1A98"
ACCENT_PRIMARY = "#480937"
ACCENT_SECONDARY = "#AC3570"
SUCCESS = "#1DDA72"
TEXT_PRIMARY = "#FFFFFF"
TEXT_SECONDARY = "#F7C7E8"
TEXT_LIGHT = "#E7B7D5"
CARD_BG = "#FFFFFF"
BORDER_COLOR = "#35013F"
ACCENT_CYAN = "#F7C7E8"
FOOTER_BG = "#440529"
 
VIEW_ONLY = False
EDITOR_EMAIL = "pennyhamunyela006@gmail.com"
REQUEST_SUBJECT = "Request Edit Access to Portfolio"
REQUEST_BODY = "Hello,%0D%0A%0D%0APlease grant me edit access to the portfolio.%0D%0A%0D%0AThanks.%0D%0A"

def is_mobile(page: Page) -> bool:
    return (page.width or page.window_width or 1200) < 760
 
# ============================================================================
# LANDING PAGE
# ============================================================================
def build_landing_page(on_nav, page: Page):
    """Beautiful landing page with profile, quote, and CTA"""
    image_src = "profile_optimized.jpg"
    mobile = is_mobile(page)
    hero_text_width = None if mobile else 650
    hero_image_width = None if mobile else 400
    hero_height = None if mobile else 390
    
    return Container(
        bgcolor=BG_MAIN,
        content=Column(
            spacing=0,
            controls=[
                Row(
                    alignment="center" if mobile else "space_between",
                    vertical_alignment="center",
                    spacing=20,
                    wrap=mobile,
                    controls=[
                        Container(
                            height=hero_height,
                            width=hero_text_width,
                            expand=mobile,
                            bgcolor=ACCENT_PRIMARY,
                            content=Column(
                                alignment="center",
                                horizontal_alignment="center",
                                spacing=10,
                                controls=[
                                    Text(
                                        "Ms. Penny P. Hamunyela",
                                        size=38,
                                        weight="bold",
                                        color=Colors.WHITE,
                                        text_align="center",
                                    ),
                                    Text(
                                        "Civil Engineer • UI/UX Designer • Frontend Developer",
                                        size=22,
                                        color=Colors.WHITE70,
                                        text_align="center",
                                    ),
                                    Container(
                                        margin=20,
                                        padding=20,
                                        border_radius=12,
                                        bgcolor=Colors.WHITE10,
                                        border=Border.all(2, Colors.WHITE24),
                                        content=Text(
                                            "This semester project portfolio showcases my work as a Frontend Designer and Developer. "
                                            "I led the UI/UX design efforts, created wireframes and mockups, and coded multiple responsive screens "
                                            "using Flet and modern design principles. Every detail reflects my commitment to creating beautiful, "
                                            "functional interfaces that solve real problems.",
                                            size=14,
                                            italic=True,
                                            color=Colors.WHITE,
                                            text_align="center",
                                        ),
                                    ),
                                    Button(
                                        "Explore My Work",
                                        width=250,
                                        height=50,
                                        bgcolor=ACCENT_SECONDARY,
                                        color=Colors.WHITE,
                                        style=ButtonStyle(
                                            text_style=TextStyle(size=16),
                                        ),
                                        on_click=lambda e: on_nav(1),
                                    ),
                                ],
                                expand=True,
                            ),
                        ),
                        Container(
                            width=hero_image_width,
                            height=320 if mobile else 390,
                            expand=mobile,
                            border_radius=20,
                            bgcolor=Colors.WHITE12,
                            padding=0,
                            margin=Padding.only(left=16),
                            content=Image(
                                src=image_src,
                                fit="cover",
                                expand=True,
                            )
                        ),
                    ]
                ),
                Container(
                    bgcolor=BG_SECONDARY,
                    padding=26,
                    content=Row(
                        alignment="space_around",
                        controls=[
                            Column(
                                horizontal_alignment="center",
                                spacing=8,
                                controls=[
                                    Text("4", size=36, weight="bold", color=ACCENT_PRIMARY),
                                    Text("Semester Weeks", size=14, color=ACCENT_PRIMARY, weight="bold")
                                ]
                            ),
                            Column(
                                horizontal_alignment="center",
                                spacing=8,
                                controls=[
                                    Text("5+", size=36, weight="bold", color=ACCENT_PRIMARY),
                                    Text("UI Screens", size=14, color=ACCENT_PRIMARY, weight="bold")
                                ]
                            ),
                            Column(
                                horizontal_alignment="center",
                                spacing=8,
                                controls=[
                                    Text("1", size=36, weight="bold", color=ACCENT_PRIMARY),
                                    Text("Team Logo", size=14, color=ACCENT_PRIMARY, weight="bold")
                                ]
                            ),
                            Column(
                                horizontal_alignment="center",
                                spacing=8,
                                controls=[
                                    Text("100%", size=36, weight="bold", color=SUCCESS),
                                    Text("Commitment", size=14, color=ACCENT_PRIMARY, weight="bold")
                                ]
                            ),
                        ]
                    )
                ),
                build_footer(),
            ]
        ),
        expand=True
    )
 
# ============================================================================
# FOOTER COMPONENT
# ============================================================================
def build_footer():
    """Reusable footer for all pages"""
    return Container(
        bgcolor=FOOTER_BG,
        padding=25,
        content=Column(
            spacing=12,
            controls=[
                Divider(color=Colors.WHITE10, height=1),
                Row(
                    alignment="space_between",
                    controls=[
                        Column(
                            spacing=8,
                            controls=[
                                Text("Penny Hamunyela Portfolio", size=12, weight="bold", color=Colors.WHITE),
                                Text("Civil Engineering and Interface Design", size=11, color=Colors.WHITE60),
                            ]
                        ),
                        Column(
                            spacing=8,
                            horizontal_alignment="end",
                            controls=[
                                Text(f"© {datetime.now().year} Penny Hamunyela. All rights reserved.", 
                                     size=11, color=Colors.WHITE60),
                                Text("Email: pennyhamunyela006@gmail.com", size=11, color=ACCENT_CYAN),
                            ]
                        ),
                    ]
                ),
            ]
        )
    )
 
def status_badge(is_complete: bool, label: str = ""):
    if is_complete:
        return Row(
            spacing=4,
            controls=[
                Icon(icons.CHECK_CIRCLE, color=SUCCESS, size=18),
                Text("Complete", size=12, color=SUCCESS, weight="bold")
            ]
        )
    else:
        status_text = label or "View Details"
        return Row(
            spacing=4,
            controls=[
                Icon(icons.INFO, color=ACCENT_PRIMARY, size=18),
                Text(status_text, size=12, color=ACCENT_PRIMARY, weight="bold")
            ]
        )
 
# ============================================================================
# SECTION 1: PROJECT TIMELINE
# ============================================================================
def build_timeline_section():
    """Frontend work timeline - Logo & UI Screens"""
    
    default_entries = [
        {
            "week": "1",
            "milestone": "UI/UX Design Phase - Created initial wireframes and user flow diagrams",
            "details": "Designed wireframes for 5 main screens using Figma. Created user personas and journey maps to understand customer needs.",
            "type": "Design"
        },
        {
            "week": "2",
            "milestone": "Logo Design & Brand Identity - Designed team logo and color palette",
            "details": "Created professional team logo with 3 variations. Established brand guidelines with primary (Indigo), secondary (Pink), and accent colors. Designed in Adobe Illustrator.",
            "type": "Branding"
        },
        {
            "week": "3",
            "milestone": "High-Fidelity Mockups - Dashboard and Profile screens",
            "details": "Developed high-fidelity prototypes for Dashboard and User Profile screens. Implemented responsive design patterns. Created interactive Figma prototypes with smooth transitions.",
            "type": "Design"
        },
        {
            "week": "4",
            "milestone": "Frontend Development - Coded UI screens in Flet",
            "details": "Implemented Dashboard, Timeline, GitHub Evidence, and Settings screens. Used Flet components (Cards, DataTable, Row/Column layouts). Applied custom styling and animations for smooth UX.",
            "type": "Development"
        },
        {
            "week": "5",
            "milestone": "Responsive Design & Polish - Mobile and tablet compatibility",
            "details": "Optimized all screens for mobile, tablet, and desktop views. Fine-tuned spacing, typography, and color contrast. Added loading states and error handling.",
            "type": "Development"
        },
        {
            "week": "6",
            "milestone": "Interactive Features - Form validation and navigation",
            "details": "Implemented form validation for data entry. Created smooth page transitions. Added interactive feedback for user actions. Built navigation menu with active states.",
            "type": "Development"
        },
    ]
    
    timeline_file = os.path.join(os.path.dirname(__file__), "timeline.json")
    
    def load_timeline():
        if os.path.exists(timeline_file):
            try:
                with open(timeline_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except:
                return default_entries
        return default_entries
    
    def save_timeline(entries):
        try:
            with open(timeline_file, "w", encoding="utf-8") as f:
                json.dump(entries, f, ensure_ascii=False, indent=2)
        except:
            pass
    
    entries = load_timeline()
    timeline_list = ListView(expand=True, spacing=12)
    
    def refresh_list():
        timeline_list.controls.clear()
        for i, entry in enumerate(entries):
            week_num = entry.get("week")
            milestone = entry.get("milestone")
            details = entry.get("details", "")
            work_type = entry.get("type", "Work")
            
            type_color = {
                "Design": ACCENT_SECONDARY,
                "Branding": ACCENT_PRIMARY,
                "Development": SUCCESS,
                "Work": ACCENT_PRIMARY
            }.get(work_type, ACCENT_PRIMARY)
            
            timeline_list.controls.append(
                Card(
                    elevation=2,
                    content=Container(
                        padding=20,
                        bgcolor=ACCENT_PRIMARY,
                        border_radius=8,
                        content=Column(
                            spacing=12,
                            controls=[
                                Row(
                                    alignment="space_between",
                                    controls=[
                                        Row(
                                            spacing=12,
                                            controls=[
                                                Container(
                                                    width=60,
                                                    height=60,
                                                    border_radius=30,
                                                    bgcolor=type_color,
                                                    content=Column(
                                                        alignment="center",
                                                        horizontal_alignment="center",
                                                        controls=[
                                                            Text("Week", size=9, color=Colors.WHITE, weight="bold"),
                                                            Text(week_num, size=20, color=Colors.WHITE, weight="bold"),
                                                        ]
                                                    )
                                                ),
                                                Column(
                                                    expand=True,
                                                    spacing=4,
                                                    controls=[
                                                        Row(
                                                            spacing=8,
                                                            controls=[
                                                                Text(
                                                                    milestone,
                                                                    size=14,
                                                                    weight="bold",
                                                                    color=TEXT_PRIMARY,
                                                                    expand=True
                                                                ),
                                                                Container(
                                                                    padding=Padding.symmetric(vertical=4, horizontal=8),
                                                                    border_radius=4,
                                                                    bgcolor=type_color,
                                                                    content=Text(work_type, size=10, color=Colors.WHITE, weight="bold")
                                                                )
                                                            ]
                                                        ),
                                                        Text(
                                                            details,
                                                            size=12,
                                                            color=TEXT_SECONDARY,
                                                            height=50
                                                        ),
                                                    ]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                            ]
                        )
                    )
                )
            )
    
    refresh_list()
    
    return Container(
        content=Column(
            spacing=20,
            scroll="auto",
            controls=[
                Container(
                    padding=20,
                    content=Column(
                        spacing=8,
                        controls=[
                            Text("Project Timeline", size=28, weight="bold", color=TEXT_PRIMARY),
                            Text("My frontend design and development contributions across 6 weeks",
                                 size=14, color=TEXT_SECONDARY),
                        ]
                    )
                ),
                Container(
                    padding=Padding.symmetric(vertical=0, horizontal=20),
                    content=timeline_list,
                    expand=True
                ),
                build_footer(),
            ]
        ),
        expand=True,
        bgcolor=BG_MAIN
    )
 
# ============================================================================
# SECTION 2: GITHUB EVIDENCE
# ============================================================================
def build_github_section(page: Page):
    """GitHub Evidence - Simplified"""
    github_file = os.path.join(os.path.dirname(__file__), "github_evidence.json")
    
    def load_data():
        if os.path.exists(github_file):
            try:
                with open(github_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except:
                return {"repo": "", "notes": ""}
        return {"repo": "", "notes": ""}
    
    data = load_data()
    github_profile = data.get("repo_url", "https://github.com/hjtpenny66")
    repo_value = data.get("repo", "github.com/hjtpenny66")
    notes_value = data.get("notes", "")
    impact_value = data.get("impact_summary", "")
    figma_screenshots = [
        "Screenshot_3-6-2026_75553_www.figma.com.jpeg",
        "Screenshot_3-6-2026_75657_www.figma.com.jpeg",
    ]

    figma_cards = []
    for index, screenshot in enumerate(figma_screenshots, start=1):
        figma_cards.append(
            Container(
                expand=True,
                height=230,
                border_radius=8,
                clip_behavior=ClipBehavior.HARD_EDGE,
                bgcolor=BG_MAIN,
                border=Border.all(1, ACCENT_SECONDARY),
                content=Column(
                    spacing=0,
                    controls=[
                        Container(
                            height=190,
                            bgcolor=Colors.BLACK,
                            content=Image(
                                src=screenshot,
                                fit="cover",
                                expand=True,
                            )
                        ),
                        Container(
                            height=40,
                            padding=Padding.symmetric(vertical=8, horizontal=12),
                            bgcolor=ACCENT_PRIMARY,
                            content=Text(
                                f"Figma screenshot {index}",
                                size=12,
                                weight="bold",
                                color=TEXT_PRIMARY,
                            )
                        ),
                    ]
                )
            )
        )

    def build_evidence_rows(items, icon_color=SUCCESS):
        rows = []
        for item in items:
            if isinstance(item, dict):
                title = item.get("title", "Contribution evidence")
                details = item.get("details", "")
            else:
                title = str(item)
                details = ""

            rows.append(
                Container(
                    padding=18,
                    border_radius=8,
                    bgcolor=BG_MAIN,
                    border=Border.all(1, ACCENT_SECONDARY),
                    content=Row(
                        spacing=14,
                        vertical_alignment=CrossAxisAlignment.START,
                        controls=[
                            Icon(flet.Icons.CHECK_CIRCLE, color=icon_color, size=24),
                            Column(
                                expand=True,
                                spacing=8,
                                controls=[
                                    Text(title, size=15, weight="bold", color=TEXT_PRIMARY),
                                    Text(details, size=13, color=TEXT_SECONDARY),
                                ]
                            )
                        ]
                    )
                )
            )
        return rows

    commit_rows = build_evidence_rows(data.get("commits", []), SUCCESS)
    pr_rows = build_evidence_rows(data.get("pull_requests", []), ACCENT_SECONDARY)

    def evidence_section(title, rows):
        return Container(
            padding=18,
            border_radius=8,
            bgcolor=ACCENT_PRIMARY,
            border=Border.all(1, ACCENT_SECONDARY),
            content=Column(
                spacing=12,
                controls=[
                    Text(title, size=17, weight="bold", color=TEXT_PRIMARY),
                    Column(controls=rows, spacing=10),
                ]
            )
        )

    if not commit_rows:
        commit_rows = [
            Container(
                padding=18,
                border_radius=8,
                bgcolor=BG_MAIN,
                border=Border.all(1, ACCENT_SECONDARY),
                content=Text("Add screenshots or direct API pulls of your commits here.", size=13, color=TEXT_SECONDARY)
            )
        ]
    
    return Container(
        content=Column(
            spacing=20,
            scroll="auto",
            controls=[
                Container(
                    padding=20,
                    content=Column(
                        spacing=8,
                        controls=[
                            Text("GitHub Evidence & Design Documentation", size=28, weight="bold", color=TEXT_PRIMARY),
                            Text(
                                "CoroCheck group project - Metallurgical Engineering corrosion assessment app",
                                size=14,
                                color=TEXT_SECONDARY,
                            ),
                        ]
                    )
                ),
                Container(
                    padding=Padding.symmetric(vertical=0, horizontal=20),
                    content=Column(
                        spacing=16,
                        controls=[
                            Card(
                                elevation=2,
                                content=Container(
                                    padding=24,
                                    bgcolor=ACCENT_PRIMARY,
                                    border_radius=8,
                                    content=Column(
                                        spacing=18,
                                        controls=[
                                            Container(
                                                padding=18,
                                                border_radius=8,
                                                bgcolor=CARD_BG,
                                                border=Border.all(1, ACCENT_SECONDARY),
                                                content=Column(
                                                    spacing=10,
                                                    controls=[
                                                        Text("GitHub Profile", size=13, weight="bold", color=ACCENT_PRIMARY),
                                                        Row(
                                                            spacing=12,
                                                            vertical_alignment=CrossAxisAlignment.CENTER,
                                                            controls=[
                                                                Text(repo_value, size=16, color=ACCENT_PRIMARY, expand=True),
                                                                Button(
                                                                    "Open GitHub",
                                                                    icon=flet.Icons.OPEN_IN_NEW,
                                                                    url=github_profile,
                                                                    bgcolor=ACCENT_PRIMARY,
                                                                    color=Colors.WHITE,
                                                                    height=42,
                                                                ),
                                                            ]
                                                        ),
                                                    ]
                                                )
                                            ),
                                            Container(
                                                padding=18,
                                                border_radius=8,
                                                bgcolor=BG_MAIN,
                                                border=Border.all(1, ACCENT_SECONDARY),
                                                content=Column(
                                                    spacing=10,
                                                    controls=[
                                                        Text("CoroCheck Role Summary", size=15, weight="bold", color=TEXT_PRIMARY),
                                                        Text(notes_value, size=14, color=TEXT_SECONDARY),
                                                    ]
                                                )
                                            ),
                                            Container(
                                                padding=18,
                                                border_radius=8,
                                                bgcolor=BG_MAIN,
                                                border=Border.all(1, ACCENT_SECONDARY),
                                                content=Column(
                                                    spacing=12,
                                                    controls=[
                                                        Text("Figma Work Screenshots", size=17, weight="bold", color=TEXT_PRIMARY),
                                                        Row(spacing=14, controls=figma_cards),
                                                    ]
                                                )
                                            ),
                                            evidence_section("Design Evidence / Commit History", commit_rows),
                                            evidence_section("Design Review & Handoff Notes", pr_rows),
                                            Container(
                                                padding=18,
                                                border_radius=8,
                                                bgcolor=BG_MAIN,
                                                border=Border.all(1, ACCENT_SECONDARY),
                                                content=Column(
                                                    spacing=10,
                                                    controls=[
                                                        Text("Impact Summary", size=17, weight="bold", color=TEXT_PRIMARY),
                                                        Text(impact_value, size=14, color=TEXT_SECONDARY),
                                                    ]
                                                )
                                            ),
                                        ]
                                    )
                                )
                            ),
                        ]
                    ),
                    expand=True
                ),
                build_footer(),
            ]
        ),
        expand=True,
        bgcolor=BG_MAIN
    )
 
# ============================================================================
# SECTION 3: TECHNICAL BLOG
# ============================================================================
def build_blog_section(page: Page):
    """Technical Blog - Video playback using native support"""
    mobile = is_mobile(page)
    
    blog_file = os.path.join(os.path.dirname(__file__), "blog_posts.json")
    
    def load_posts():
        if os.path.exists(blog_file):
            try:
                with open(blog_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except:
                return []
        return []
    
    posts = load_posts()
    posts_list = Column(spacing=20, scroll="auto")
    
    def refresh_posts():
        posts_list.controls.clear()
        if not posts:
            posts_list.controls.append(
                Container(
                    padding=20,
                    content=Text(
                        "No blog posts yet.",
                        size=14, color=TEXT_SECONDARY, italic=True
                    )
                )
            )
        else:
            for post in posts:
                title = post.get("title", "Frontend Development Journey")
                video_file = post.get("video_file", "")
                description = post.get("description", "")
                
                card_controls = [
                    Container(
                        padding=Padding.symmetric(vertical=0, horizontal=10),
                        content=Text(title, size=22, weight="bold", color=TEXT_PRIMARY)
                    ),
                ]
                
                if description:
                    card_controls.append(
                        Container(
                            padding=Padding.symmetric(vertical=0, horizontal=10),
                            content=Text(description, size=14, color=TEXT_SECONDARY, italic=True)
                        )
                    )
                
                if video_file:
                    video_path = os.path.join(os.path.dirname(__file__), "assets", video_file)
                    
                    if os.path.exists(video_path):
                        video_resource = video_file.replace(os.sep, "/")
                        card_controls.append(
                            Container(
                                height=260 if mobile else 460,
                                border_radius=15,
                                clip_behavior=ClipBehavior.HARD_EDGE,
                                bgcolor=Colors.BLACK,
                                border=Border.all(3, ACCENT_SECONDARY),
                                content=Video(
                                    playlist=[VideoMedia(video_resource)],
                                    title=title,
                                    fit=flet.BoxFit.CONTAIN,
                                    fill_color=Colors.BLACK,
                                    autoplay=True,
                                    muted=False,
                                    wakelock=True,
                                    expand=True,
                                )
                            )
                        )
                    else:
                        card_controls.append(
                            Container(
                                height=200,
                                border_radius=10,
                                bgcolor=BG_SECONDARY,
                                border=Border.all(2, BORDER_COLOR),
                                padding=20,
                                content=Column(
                                    alignment="center",
                                    horizontal_alignment="center",
                                    spacing=8,
                                    controls=[
                                        Icon(icons.VIDEO_FILE, size=48, color=TEXT_SECONDARY),
                                        Text(
                                            "Video Not Found",
                                            size=14,
                                            weight="bold",
                                            color=TEXT_PRIMARY
                                        ),
                                        Text(
                                            f"File: {video_file}",
                                            size=12,
                                            color=TEXT_SECONDARY
                                        ),
                                        Text(
                                            f"Place video in: assets/{video_file}",
                                            size=11,
                                            color=TEXT_LIGHT
                                        ),
                                    ]
                                )
                            )
                        )
                else:
                    card_controls.append(
                        Container(
                            height=200,
                            border_radius=10,
                            bgcolor=BG_SECONDARY,
                            border=Border.all(2, BORDER_COLOR),
                            padding=20,
                            content=Column(
                                alignment="center",
                                horizontal_alignment="center",
                                spacing=8,
                                controls=[
                                    Icon(icons.VIDEO_LIBRARY, size=48, color=TEXT_SECONDARY),
                                    Text(
                                        "Video Coming Soon",
                                        size=14,
                                        weight="bold",
                                        color=TEXT_PRIMARY
                                    ),
                                    Text(
                                        "My frontend development video will be added here",
                                        size=12,
                                        color=TEXT_SECONDARY
                                    ),
                                ]
                            )
                        )
                    )
                
                posts_list.controls.append(
                    Card(
                        elevation=4,
                        content=Container(
                            padding=20,
                            bgcolor=ACCENT_PRIMARY,
                            border_radius=8,
                            content=Column(
                                spacing=20,
                                controls=card_controls
                            )
                        )
                    )
                )
    
    refresh_posts()
    
    return Container(
        content=Column(
            spacing=20,
            controls=[
                Container(
                    padding=20,
                    content=Column(
                        spacing=8,
                        controls=[
                            Text("Technical Blog", size=32, weight="bold", color=TEXT_PRIMARY),
                            Text("My frontend development work and video presentations",
                                 size=16, color=TEXT_SECONDARY),
                            Container(
                                width=100,
                                content=Divider(color=ACCENT_SECONDARY, thickness=2),
                            ),
                        ]
                    )
                ),
                Container(
                    padding=Padding.symmetric(vertical=0, horizontal=20),
                    content=posts_list,
                    expand=True,
                ),
                build_footer(),
            ]
        ),
        expand=True,
        bgcolor=BG_MAIN
    )
 
# ============================================================================
# SECTION 4: MATLAB
# ============================================================================
def build_matlab_section():
    """MATLAB Achievement Hub"""
    matlab_file = os.path.join(os.path.dirname(__file__), "matlab_courses.json")
    
    def load_data():
        if os.path.exists(matlab_file):
            try:
                with open(matlab_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_data(data):
        try:
            with open(matlab_file, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except:
            pass
    
    courses = [
        "MATLAB Onramp",
        "Data Visualization",
        "Make and manipulate matrices",
        "Optimization Onramp",
        "Statistics Onramp",
        "Explore data with MATLAB Plots",
        "SIMULINK Onramp"
    ]
    
    data = load_data()
    course_rows = []
    
    for course in courses:
        is_done = data.get(course, False)
        certificate_link = data.get(f"{course}_link", "").strip()
        checkbox = Checkbox(label="", value=is_done, disabled=VIEW_ONLY)
        
        def make_save(course_name, check_box):
            def on_change(e):
                data[course_name] = check_box.value
                save_data(data)
            return on_change
 
        checkbox.on_change = make_save(course, checkbox)

        certificate_button = Button(
            "Open Certificate" if certificate_link else "No Certificate",
            icon=flet.Icons.OPEN_IN_NEW if certificate_link else flet.Icons.LINK_OFF,
            width=190,
            height=42,
            bgcolor=ACCENT_PRIMARY if certificate_link else BG_SECONDARY,
            color=Colors.WHITE if certificate_link else TEXT_LIGHT,
            url=certificate_link or None,
            disabled=not bool(certificate_link),
        )
 
        course_rows.append(
            Container(
                padding=12,
                border_radius=8,
                bgcolor=BG_SECONDARY if is_done else Colors.WHITE,
                border=Border.all(1, SUCCESS if is_done else BORDER_COLOR),
                content=Row(
                    spacing=12,
                    vertical_alignment=CrossAxisAlignment.CENTER,
                    controls=[
                        checkbox,
                        Text(
                            course,
                            size=12,
                            expand=True,
                            color=TEXT_PRIMARY if is_done else ACCENT_PRIMARY,
                        ),
                        certificate_button,
                    ]
                )
            )
        )
    
    completed = sum(1 for c in courses if data.get(c, False))
    
    return Container(
        content=Column(
            spacing=20,
            controls=[
                Container(
                    padding=20,
                    content=Column(
                        spacing=8,
                        controls=[
                            Text("MATLAB Achievement Hub", size=28, weight="bold", color=TEXT_PRIMARY),
                            Text(f"Complete all {len(courses)} MathWorks courses",
                                 size=14, color=TEXT_SECONDARY),
                        ]
                    )
                ),
                Container(
                    padding=Padding.symmetric(vertical=0, horizontal=20),
                    content=Column(
                        spacing=16,
                        controls=[
                            Card(
                                elevation=2,
                                content=Container(
                                    padding=20,
                                    bgcolor=ACCENT_PRIMARY,
                                    border_radius=8,
                                    content=Column(
                                        spacing=16,
                                        controls=[
                                            Row(
                                                controls=[
                                                    Column(
                                                        expand=True,
                                                        controls=[
                                                            Text(f"{completed}/{len(courses)} Completed", 
                                                                 size=20, weight="bold", color=TEXT_PRIMARY),
                                                        ]
                                                    ),
                                                    Column(
                                                        horizontal_alignment="end",
                                                        controls=[
                                                            Text(f"{int((completed/len(courses)*100))}%", 
                                                                 size=28, weight="bold", 
                                                                 color=SUCCESS if completed == len(courses) else TEXT_PRIMARY),
                                                        ]
                                                    ),
                                                ]
                                            ),
                                            Container(
                                                height=10,
                                                border_radius=5,
                                                bgcolor=BG_SECONDARY,
                                                content=Container(
                                                    width=int((completed / len(courses)) * 300),
                                                    height=10,
                                                    border_radius=5,
                                                    bgcolor=SUCCESS if completed == len(courses) else ACCENT_PRIMARY
                                                )
                                            ),
                                        ]
                                    )
                                )
                            ),
                            Text("Courses:", size=16, weight="bold", color=TEXT_PRIMARY),
                            Column(controls=course_rows, spacing=8)
                        ]
                    ),
                    expand=True
                ),
                build_footer(),
            ]
        ),
        expand=True,
        bgcolor=BG_MAIN
    )
 
# ============================================================================
# MAIN APP
# ============================================================================
def main(page: Page):
    page.title = "Penny's Portfolio | Frontend Designer & Developer"
    page.window_width = 1200
    page.window_height = 900
    page.scroll = "auto"
    page.bgcolor = BG_MAIN
    
    pages_container = Container(expand=True)
    current_index = 0
    
    def navigate_to(index):
        nonlocal current_index
        current_index = index
        if index == 0:
            pages_container.content = build_landing_page(navigate_to, page)
        elif index == 1:
            pages_container.content = build_timeline_section()
        elif index == 2:
            pages_container.content = build_github_section(page)
        elif index == 3:
            pages_container.content = build_blog_section(page)
        elif index == 4:
            pages_container.content = build_matlab_section()
        page.update()

    def handle_resize(e):
        navigate_to(current_index)

    page.on_resized = handle_resize
    
    nav_buttons = Row(
        spacing=5,
        wrap=True,
        run_spacing=5,
        controls=[
            Button(
                "Home",
                width=100,
                height=60,
                bgcolor=ACCENT_PRIMARY,
                color=Colors.WHITE,
                on_click=lambda e: navigate_to(0)
            ),
            Button(
                "Timeline",
                width=110,
                height=60,
                bgcolor=Colors.WHITE,
                color=ACCENT_PRIMARY,
                on_click=lambda e: navigate_to(1)
            ),
            Button(
                "GitHub",
                width=110,
                height=60,
                bgcolor=Colors.WHITE,
                color=ACCENT_PRIMARY,
                on_click=lambda e: navigate_to(2)
            ),
            Button(
                "Blog",
                width=110,
                height=60,
                bgcolor=Colors.WHITE,
                color=ACCENT_PRIMARY,
                on_click=lambda e: navigate_to(3)
            ),
            Button(
                "MATLAB",
                width=110,
                height=60,
                bgcolor=Colors.WHITE,
                color=ACCENT_PRIMARY,
                on_click=lambda e: navigate_to(4)
            ),
        ]
    )
    
    page.add(
        nav_buttons,
        pages_container
    )
    
    navigate_to(0)
 
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8550))
    flet.run(
        main,
        view=flet.AppView.FLET_APP_WEB,
        assets_dir="assets",
        host="0.0.0.0",
        port=port,
    )
