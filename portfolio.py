"""Modern personal portfolio desktop UI.

Install once:  python -m pip install customtkinter
Run:          double-click run_portfolio.bat (or run python portfolio.py)

Replace the sample data in the PERSONAL DETAILS section with your information.
"""
import os
import webbrowser
from pathlib import Path
from tkinter import messagebox

import customtkinter as ctk
from PIL import Image

# Always resolve assets relative to this script, even when launched from another folder.
APP_DIR = Path(__file__).resolve().parent
os.chdir(APP_DIR)
RESUME_PATH = APP_DIR / "Ritesh_Sharma_Resume.pdf"
CODEX_RESUME_PATH = (Path.home() / "Documents" / "Codex" / "2026-11-26" / "mu" /
                     "outputs" / "Ritesh_Sharma_Resume.pdf")

# ---------------- PERSONAL DETAILS (edit these) ----------------
NAME = "Ritesh Sharma"
ROLE = "Data Scientist  ·  UI Design  ·  Python Developer  ·  Data Analytics"
LOCATION = "Bhilwara, Rajasthan"
BIO = "I’m pursuing Data Science and interested in AI-related work and UI design. I enjoy working with Python, Excel, Power BI, and MySQL, and value teamwork and clear communication."
EMAIL = "riteshsharma42959@gmail.com"
PHONE = "9461435505"
WHATSAPP_URL = "https://wa.me/919461435505"
GITHUB = ""
LINKEDIN = ""
SKILLS = ["Python", "Excel", "Power BI", "MySQL", "Data Scientist", "Teamwork", "Communication"]
PROJECTS = [
    {
        "number": "01",
        "title": "Factory Employee Auto-Attendance",
        "type": "AUTOMATION PROJECT",
        "description": "Includes a workforce insights dashboard, clickable employee summaries, monthly salary calculations based on attendance, webcam-based face attendance, and CSV report exports.",
        "stack": "Python  ·  Tkinter/ttk  ·  MySQL  ·  MySQL Connector/Python  ·  OpenCV  ·  NumPy  ·  CSV",
    },
    {
        "number": "02",
        "title": "Jarvis",
        "type": "PERSONAL ASSISTANT PROJECT",
        "description": "A Python voice assistant that understands Hindi and English commands. It can search Google, play YouTube videos, open WhatsApp, and perform basic desktop tasks.",
        "stack": "Python  ·  SpeechRecognition  ·  sounddevice  ·  pyttsx3  ·  yt-dlp  ·  PyAutoGUI",
    },
    {
        "number": "03",
        "title": "SQL Analytics - AI-Powered Database Analytics Platform",
        "type": "DATABASE ANALYTICS PLATFORM",
        "description": "A natural-language interface lets non-technical users ask questions about databases and tables without writing SQL. It generates queries and retrieves relevant data, with database and table discovery plus an admin panel for creating, updating, and deleting databases.",
        "stack": "Python  ·  MySQL  ·  AI  ·  Face Recognition",
    },
]

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

BG = "#0B0D12"
SIDEBAR = "#10131A"
CARD = "#141821"
CARD_HOVER = "#1A202B"
LINE = "#252B36"
TEXT = "#F3F5F7"
MUTED = "#8E97A7"
ACCENT = "#B7F36B"


class Portfolio(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(f"{NAME} — Portfolio")
        self.geometry("1220x790")
        self.minsize(900, 650)
        self.configure(fg_color=BG)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self._make_sidebar()
        self._make_main()

    def _make_sidebar(self):
        side = ctk.CTkFrame(self, width=260, corner_radius=0, fg_color=SIDEBAR,
                            border_width=0)
        side.grid(row=0, column=0, sticky="nsew")
        side.grid_propagate(False)

        logo = ctk.CTkFrame(side, fg_color="transparent")
        logo.pack(fill="x", padx=25, pady=(27, 30))
        ctk.CTkLabel(logo, text="✳", text_color=ACCENT,
                     font=ctk.CTkFont(size=22, weight="bold")).pack(side="left")
        ctk.CTkLabel(logo, text="  PORTFOLIO", text_color=TEXT,
                     font=ctk.CTkFont(size=12, weight="bold")).pack(side="left")

        avatar = ctk.CTkFrame(side, width=76, height=76, corner_radius=24,
                              fg_color="#242D3B", border_width=1, border_color="#394455")
        avatar.pack(anchor="w", padx=25)
        avatar.pack_propagate(False)
        photo_path = Path(__file__).with_name("profile_photo.jpeg")
        if photo_path.exists():
            photo = Image.open(photo_path).convert("RGB")
            width, height = photo.size
            side_length = min(width, height)
            # Crop the portrait's black letterbox margins and focus on the face.
            left = (width - side_length) // 2
            top = max(0, min(height - side_length, int((height - side_length) * 0.28)))
            photo = photo.crop((left, top, left + side_length, top + side_length))
            self.profile_photo = ctk.CTkImage(light_image=photo, dark_image=photo,
                                               size=(76, 76))
            ctk.CTkLabel(avatar, text="", image=self.profile_photo,
                         fg_color="transparent", corner_radius=22).place(
                             relx=.5, rely=.5, anchor="center")
        else:
            initials = "".join(part[0] for part in NAME.split()[:2]).upper() or "YN"
            ctk.CTkLabel(avatar, text=initials, text_color=ACCENT,
                         font=ctk.CTkFont(size=25, weight="bold")).place(
                             relx=.5, rely=.5, anchor="center")

        ctk.CTkLabel(side, text=NAME, text_color=TEXT, anchor="w",
                     font=ctk.CTkFont(size=18, weight="bold")).pack(fill="x", padx=25, pady=(16, 2))
        ctk.CTkLabel(side, text=ROLE, text_color=MUTED, anchor="w",
                     font=ctk.CTkFont(size=12)).pack(fill="x", padx=25)
        ctk.CTkLabel(side, text=f"⌖  {LOCATION}", text_color=MUTED, anchor="w",
                     font=ctk.CTkFont(size=11)).pack(fill="x", padx=25, pady=(8, 23))

        ctk.CTkFrame(side, height=1, fg_color=LINE).pack(fill="x", padx=25)
        ctk.CTkLabel(side, text="MENU", text_color="#626B7A", anchor="w",
                     font=ctk.CTkFont(size=9, weight="bold")).pack(fill="x", padx=25, pady=(24, 10))
        for label, icon, target in [("Overview", "◫", "top"), ("About me", "◉", "about"),
                                    ("Selected work", "▧", "projects"), ("Get in touch", "↗", "contact")]:
            self._nav_button(side, label, icon, target)

        spacer = ctk.CTkFrame(side, fg_color="transparent")
        spacer.pack(fill="both", expand=True)
        ctk.CTkFrame(side, height=1, fg_color=LINE).pack(fill="x", padx=25, pady=(0, 14))
        ctk.CTkLabel(side, text="LET’S CONNECT", text_color="#626B7A", anchor="w",
                     font=ctk.CTkFont(size=9, weight="bold")).pack(fill="x", padx=25, pady=(0, 8))
        socials = ctk.CTkFrame(side, fg_color="transparent")
        socials.pack(fill="x", padx=18, pady=(0, 22))
        self._small_link(socials, "Email me", f"mailto:{EMAIL}").pack(side="left", padx=5)

    def _nav_button(self, parent, label, icon, target):
        button = ctk.CTkButton(parent, text=f"{icon}     {label}", anchor="w", height=42,
                               corner_radius=10, fg_color="transparent", hover_color=CARD_HOVER,
                               text_color=MUTED, font=ctk.CTkFont(size=12),
                               command=lambda: self.go(target))
        button.pack(fill="x", padx=15, pady=2)

    def _small_link(self, parent, label, url):
        return ctk.CTkButton(parent, text=label, height=29, corner_radius=8,
                             fg_color=CARD, hover_color=CARD_HOVER, text_color=MUTED,
                             font=ctk.CTkFont(size=10), command=lambda: webbrowser.open(url))

    def _make_main(self):
        shell = ctk.CTkFrame(self, fg_color=BG, corner_radius=0)
        shell.grid(row=0, column=1, sticky="nsew")
        shell.grid_columnconfigure(0, weight=1)
        shell.grid_rowconfigure(1, weight=1)
        topbar = ctk.CTkFrame(shell, fg_color=BG, height=66, corner_radius=0)
        topbar.grid(row=0, column=0, sticky="ew", padx=44)
        topbar.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(topbar, text="PERSONAL SPACE  /  2026", text_color=MUTED,
                     font=ctk.CTkFont(size=10, weight="bold")).grid(row=0, column=0, sticky="w", pady=24)
        ctk.CTkLabel(topbar, text="●  LEARNING · BUILDING · EXPLORING AI", text_color=ACCENT,
                     font=ctk.CTkFont(size=9, weight="bold")).grid(row=0, column=1, sticky="e")

        self.scroll = ctk.CTkScrollableFrame(shell, fg_color=BG, corner_radius=0,
                                             scrollbar_button_color="#303746",
                                             scrollbar_button_hover_color="#4A5363")
        self.scroll.grid(row=1, column=0, sticky="nsew", padx=(44, 36), pady=(0, 26))
        # Touchpads often send small wheel deltas; accumulate them so scrolling works smoothly.
        self._wheel_remainder = 0
        self.bind_all("<MouseWheel>", self._on_mousewheel)
        self.scroll.grid_columnconfigure(0, weight=1)
        self._hero()
        self._about()
        self._skills()
        self._projects()
        self._contact()
        ctk.CTkLabel(self.scroll, text="DESIGNED WITH INTENTION  ·  BUILT IN PYTHON",
                     text_color="#535C6B", font=ctk.CTkFont(size=9, weight="bold")).grid(
                         row=8, column=0, sticky="w", pady=(23, 10))

    def _hero(self):
        frame = ctk.CTkFrame(self.scroll, fg_color=CARD, corner_radius=20,
                             border_width=1, border_color=LINE)
        frame.grid(row=0, column=0, sticky="ew", pady=(14, 27))
        frame.grid_columnconfigure(0, weight=1)
        content = ctk.CTkFrame(frame, fg_color="transparent")
        content.grid(row=0, column=0, sticky="nsew", padx=(32, 18), pady=31)
        ctk.CTkLabel(content, text="HELLO, I’M", text_color=ACCENT,
                     font=ctk.CTkFont(size=10, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(content, text=NAME, text_color=TEXT,
                     font=ctk.CTkFont(size=42, weight="bold")).pack(anchor="w", pady=(4, 0))
        ctk.CTkLabel(content, text=ROLE, text_color=MUTED,
                     font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(3, 15))
        ctk.CTkLabel(content, text=BIO, text_color="#C2C9D4", justify="left", anchor="w",
                     wraplength=690, font=ctk.CTkFont(size=12)).pack(anchor="w")
        actions = ctk.CTkFrame(content, fg_color="transparent")
        actions.pack(anchor="w", pady=(21, 0))
        ctk.CTkButton(actions, text="Explore my work   ↓", height=39, corner_radius=10,
                      fg_color=ACCENT, hover_color="#C9FF87", text_color="#11170C",
                      font=ctk.CTkFont(size=11, weight="bold"), command=lambda: self.go("projects")).pack(side="left", padx=(0, 10))
        ctk.CTkButton(actions, text="Get in touch   ↗", height=39, corner_radius=10,
                      fg_color="#222936", hover_color="#303A4A", text_color=TEXT,
                      font=ctk.CTkFont(size=11, weight="bold"), command=lambda: self.go("contact")).pack(side="left")

        hero_image_path = Path(__file__).with_name("profile_hero.jpeg")
        if hero_image_path.exists():
            portrait = Image.open(hero_image_path).convert("RGB")
            self.hero_photo = ctk.CTkImage(light_image=portrait, dark_image=portrait,
                                            size=(240, 316))
            photo_frame = ctk.CTkFrame(frame, width=240, height=316, fg_color="#202a37",
                                       corner_radius=16, border_width=1, border_color=LINE)
            photo_frame.grid(row=0, column=1, sticky="e", padx=(0, 24), pady=18)
            photo_frame.grid_propagate(False)
            ctk.CTkLabel(photo_frame, text="", image=self.hero_photo,
                         fg_color="transparent", corner_radius=16).place(
                             relx=.5, rely=.5, anchor="center")

    def _section_heading(self, parent, eyebrow, title):
        ctk.CTkLabel(parent, text=eyebrow.upper(), text_color=ACCENT, anchor="w",
                     font=ctk.CTkFont(size=9, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(parent, text=title, text_color=TEXT, anchor="w",
                     font=ctk.CTkFont(size=22, weight="bold")).pack(anchor="w", pady=(3, 12))

    def _about(self):
        self.about_section = ctk.CTkFrame(self.scroll, fg_color="transparent")
        self.about_section.grid(row=1, column=0, sticky="ew", pady=(0, 24))
        self._section_heading(self.about_section, "A little about me", "Curiosity is where it starts.")
        about_text = "I’m pursuing Data Science in Bhilwara, Rajasthan. I’m interested in AI-related work and UI design, and I’m developing my skills with Python, Excel, Power BI, and MySQL. I value teamwork and clear communication."
        ctk.CTkLabel(self.about_section, text=about_text,
                     text_color=MUTED, anchor="w", justify="left", wraplength=760,
                     font=ctk.CTkFont(size=12)).pack(anchor="w")

    def _skills(self):
        section = ctk.CTkFrame(self.scroll, fg_color="transparent")
        section.grid(row=2, column=0, sticky="ew", pady=(0, 25))
        self._section_heading(section, "Tools & strengths", "Things I work with.")
        row = ctk.CTkFrame(section, fg_color="transparent")
        row.pack(anchor="w")
        for skill in SKILLS:
            ctk.CTkLabel(row, text=skill, text_color="#D4DBE5", fg_color=CARD,
                         corner_radius=8, padx=12, pady=8,
                         font=ctk.CTkFont(size=10)).pack(side="left", padx=(0, 7), pady=3)

    def _projects(self):
        self.project_section = ctk.CTkFrame(self.scroll, fg_color="transparent")
        self.project_section.grid(row=3, column=0, sticky="ew", pady=(0, 25))
        self._section_heading(self.project_section, "A few things I’ve made", "Selected projects.")
        if not PROJECTS:
            ctk.CTkLabel(self.project_section,
                         text="Projects coming soon — I’m building my skills and will add my work here.",
                         text_color=MUTED, fg_color=CARD, corner_radius=12,
                         padx=18, pady=18, anchor="w", justify="left",
                         font=ctk.CTkFont(size=11)).pack(fill="x", pady=6)
        for i, project in enumerate(PROJECTS):
            card = ctk.CTkFrame(self.project_section, fg_color=CARD, corner_radius=14,
                                border_width=1, border_color=LINE)
            # The section heading above uses pack(), so its children must use pack too.
            card.pack(fill="x", pady=6)
            card.grid_columnconfigure(1, weight=1)
            ctk.CTkLabel(card, text=project["number"], text_color=ACCENT,
                         font=ctk.CTkFont(size=12, weight="bold")).grid(row=0, column=0, rowspan=3, padx=(18, 16), pady=17, sticky="n")
            ctk.CTkLabel(card, text=project["type"], text_color=MUTED, anchor="w",
                         font=ctk.CTkFont(size=8, weight="bold")).grid(row=0, column=1, sticky="w", pady=(14, 0))
            ctk.CTkLabel(card, text=project["title"], text_color=TEXT, anchor="w",
                         font=ctk.CTkFont(size=14, weight="bold")).grid(row=1, column=1, sticky="w", pady=(2, 0))
            ctk.CTkLabel(card, text=project["description"], text_color=MUTED, anchor="w", justify="left",
                         wraplength=680, font=ctk.CTkFont(size=10)).grid(row=2, column=1, sticky="w", pady=(4, 0))
            ctk.CTkLabel(card, text=project["stack"], text_color="#BBC5D2", anchor="w",
                         font=ctk.CTkFont(size=9)).grid(row=3, column=1, sticky="w", pady=(7, 14))
            ctk.CTkLabel(card, text="↗", text_color=ACCENT,
                         font=ctk.CTkFont(size=15, weight="bold")).grid(row=0, column=2, padx=18, sticky="ne")

    def _contact(self):
        self.contact_section = ctk.CTkFrame(self.scroll, fg_color="#19221B", corner_radius=16,
                                            border_width=1, border_color="#34432A")
        self.contact_section.grid(row=4, column=0, sticky="ew", pady=(0, 7))
        inner = ctk.CTkFrame(self.contact_section, fg_color="transparent")
        inner.pack(fill="x", padx=22, pady=20)
        ctk.CTkLabel(inner, text="HAVE A GOOD PROJECT IN MIND?", text_color=ACCENT,
                     font=ctk.CTkFont(size=9, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(inner, text="Let’s make it happen.", text_color=TEXT,
                     font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", pady=(3, 5))
        ctk.CTkLabel(inner, text="I’m open to conversations, collaborations, and new opportunities.",
                     text_color=MUTED, font=ctk.CTkFont(size=11)).pack(anchor="w")
        ctk.CTkButton(inner, text=f"✉   {EMAIL}", height=36, corner_radius=9,
                      fg_color=ACCENT, hover_color="#C9FF87", text_color="#11170C",
                      font=ctk.CTkFont(size=10, weight="bold"),
                      command=lambda: webbrowser.open(f"mailto:{EMAIL}")).pack(anchor="w", pady=(14, 0))
        ctk.CTkButton(inner, text=f"☎   {PHONE}   ·   Copy number", height=36, corner_radius=9,
                      fg_color="#222936", hover_color="#303A4A", text_color=TEXT,
                      font=ctk.CTkFont(size=10, weight="bold"),
                      command=self.copy_phone).pack(anchor="w", pady=(8, 0))
        ctk.CTkButton(inner, text="◉   WhatsApp", height=36, corner_radius=9,
                      fg_color="#128C4A", hover_color="#1DAA5B", text_color="#FFFFFF",
                      font=ctk.CTkFont(size=10, weight="bold"),
                      command=lambda: webbrowser.open(WHATSAPP_URL)).pack(anchor="w", pady=(8, 0))
        ctk.CTkButton(inner, text="▣   View Resume (PDF)", height=36, corner_radius=9,
                      fg_color="#222936", hover_color="#303A4A", text_color=TEXT,
                      font=ctk.CTkFont(size=10, weight="bold"),
                      command=self.open_resume).pack(anchor="w", pady=(8, 0))

    def open_resume(self):
        resume_path = next((path for path in (RESUME_PATH, CODEX_RESUME_PATH)
                            if path.exists()), None)
        if resume_path is None:
            messagebox.showerror(
                "Resume not found",
                "Place Ritesh_Sharma_Resume.pdf beside portfolio.py or in the Codex outputs folder.",
                parent=self,
            )
            return
        webbrowser.open(resume_path.resolve().as_uri())

    def copy_phone(self):
        self.clipboard_clear()
        self.clipboard_append(PHONE)

    def _on_mousewheel(self, event):
        self._wheel_remainder += event.delta
        units = int(self._wheel_remainder / 30)
        if units:
            self.scroll._parent_canvas.yview_scroll(-units, "units")
            self._wheel_remainder -= units * 30

    def go(self, target):
        frame = {"top": self.scroll, "about": self.about_section,
                 "projects": self.project_section, "contact": self.contact_section}.get(target)
        if frame:
            self.update_idletasks()
            if target == "top":
                self.scroll._parent_canvas.yview_moveto(0)
            else:
                canvas = self.scroll._parent_canvas
                canvas.yview_moveto(max(0, frame.winfo_y() / max(1, self.scroll.winfo_height())))


if __name__ == "__main__":
    app = Portfolio()
    app.mainloop()
