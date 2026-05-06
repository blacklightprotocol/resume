from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

PAGE_W, PAGE_H = letter
ML = 0.55 * inch
MR = 0.55 * inch
MT = 0.5 * inch
MB = 0.5 * inch
CW = PAGE_W - ML - MR

# Minimal color palette — mostly grayscale, accent only on key elements
NAVY    = colors.HexColor("#1B3A6B")   # name + section headers
ACCENT  = colors.HexColor("#2E75B6")   # subtle highlights
MGRAY   = colors.HexColor("#666666")   # secondary text
LGRAY   = colors.HexColor("#F4F4F4")   # sidebar bg
BRDGRAY = colors.HexColor("#CCCCCC")   # borders/rules
DARK    = colors.HexColor("#111111")   # body text
WHITE   = colors.HexColor("#FFFFFF")
GREEN   = colors.HexColor("#1A7A40")   # cert checkmark only

SIDEBAR_W = 1.9 * inch
SIDEBAR_X = 0
BODY_X    = SIDEBAR_W + 0.18 * inch
BODY_W    = PAGE_W - BODY_X - MR
SP        = 0.14 * inch

c = canvas.Canvas("/home/claude/resume_v4.pdf", pagesize=letter)
c.setTitle("Chris Kirkpatrick — Resume")

# White background
c.setFillColor(WHITE)
c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

# Sidebar — very light gray
HEADER_H = 1.05 * inch
# Gray sidebar removed

# Vertical line removed — replaced below certifications header

# ── HEADER ──────────────────────────────────────────────────────────

# Header bottom border removed

# Name — navy, large, bold
c.setFont("Helvetica-Bold", 26)
c.setFillColor(NAVY)
c.drawCentredString(PAGE_W / 2, PAGE_H - 0.42 * inch, "Chris Kirkpatrick")

# Title — dark gray
c.setFont("Helvetica", 10)
c.setFillColor(MGRAY)
c.drawCentredString(PAGE_W / 2, PAGE_H - 0.62 * inch, "IT Support Specialist  |  Cybersecurity Enthusiast")

# Contact
c.setFont("Helvetica", 7.5)
c.setFillColor(MGRAY)
c.drawCentredString(PAGE_W / 2, PAGE_H - 0.80 * inch, "330-242-4811   •   ckirk@blacklightprotocol.com   •   blacklightprotocol.com   •   github.com/blacklightprotocol")
c.drawCentredString(PAGE_W / 2, PAGE_H - 0.92 * inch, "Brunswick, OH")

# Sidebar top rule removed

# ── SIDEBAR ──────────────────────────────────────────────────────────
sy = PAGE_H - HEADER_H - 0.28 * inch

def sidebar_section(label, ypos):
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(NAVY)
    c.drawString(SP, ypos, label.upper())
    c.setStrokeColor(BRDGRAY)
    c.setLineWidth(0.7)
    c.line(SP, ypos - 3, SIDEBAR_W - 0.12*inch, ypos - 3)
    return ypos - 14

# CERTIFICATIONS
sy = sidebar_section("Certifications", sy)
c.setFont("Helvetica-Bold", 8)
c.setFillColor(GREEN)
c.drawString(SP, sy, "✓")
c.setFillColor(DARK)
c.drawString(SP + 12, sy, "CompTIA Security+")
sy -= 10
c.setFont("Helvetica", 7)
c.setFillColor(MGRAY)
c.drawString(SP + 12, sy, "Active")
sy -= 18

# EDUCATION
sy = sidebar_section("Education", sy)
c.setFont("Helvetica-Bold", 7.5)
c.setFillColor(DARK)
c.drawString(SP, sy, "Cybersecurity Bootcamp")
sy -= 10
c.setFont("Helvetica-Bold", 7)
c.setFillColor(ACCENT)
c.drawString(SP, sy, "Case Western Reserve")
sy -= 9
c.setFont("Helvetica-Bold", 7)
c.setFillColor(ACCENT)
c.drawString(SP, sy, "University")
sy -= 9
c.setFont("Helvetica", 7)
c.setFillColor(MGRAY)
c.drawString(SP, sy, "Cleveland, OH")
sy -= 9
c.setFillColor(MGRAY)
c.drawString(SP, sy, "Certificate of Completion")
sy -= 18

c.setFont("Helvetica-Bold", 7.5)
c.setFillColor(DARK)
c.drawString(SP, sy, "High School Diploma")
sy -= 10
c.setFont("Helvetica-Bold", 7)
c.setFillColor(ACCENT)
c.drawString(SP, sy, "Brunswick High School")
sy -= 9
c.setFont("Helvetica", 7)
c.setFillColor(MGRAY)
c.drawString(SP, sy, "Brunswick, OH")
sy -= 18

# SKILLS
sy = sidebar_section("Technical Skills", sy)
skill_cats = [
    ("Operating Systems", "Windows 10/11, Kali Linux, Debian, Ubuntu, Fedora"),
    ("Virtualization", "VirtualBox, multi-VM labs, snapshots, NAT/bridged"),
    ("Networking", "TCP/IP, SSH, DNS, VPN, firewall fundamentals"),
    ("Security Tools", "Nmap, Wireshark, Metasploit, Burp Suite, Netcat"),
    ("Cloud Basics", "Azure, AWS & Google Cloud — IAM, cloud security concepts"),
    ("Scripting/Dev", "Bash, Python, HTML/CSS/JS, Git & GitHub"),
    ("Help Desk", "Troubleshooting, ticketing, remote support, HW/SW"),
    ("AI & Automation", "Anthropic Claude, ChatGPT, Gemini — prompt engineering, API integration, AI-powered app development"),
]
for cat, detail in skill_cats:
    c.setFont("Helvetica-Bold", 7.5)
    c.setFillColor(DARK)
    c.drawString(SP, sy, cat)
    sy -= 9  # tight — detail immediately under category
    style_sk = ParagraphStyle('sk', fontName='Helvetica', fontSize=7, leading=9, textColor=MGRAY)
    p = Paragraph(detail, style_sk)
    pw, ph = p.wrap(SIDEBAR_W - SP - 0.12*inch, 200)
    p.drawOn(c, SP, sy - ph + 1)
    sy -= ph + 11  # breathing room between skill blocks

# ── MAIN BODY ────────────────────────────────────────────────────────
by = PAGE_H - HEADER_H - 0.22 * inch

def body_section(label, ypos):
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(NAVY)
    c.drawString(BODY_X, ypos, label.upper())
    c.setStrokeColor(BRDGRAY)
    c.setLineWidth(0.7)
    c.line(BODY_X, ypos - 3, BODY_X + BODY_W, ypos - 3)
    return ypos - 15

def body_bullet(text, ypos, size=8):
    c.setFont("Helvetica", size)
    c.setFillColor(DARK)
    c.drawString(BODY_X + 8, ypos, "•")
    style = ParagraphStyle('bb', fontName='Helvetica', fontSize=size,
                           leading=size * 1.35, textColor=DARK)
    p = Paragraph(text, style)
    w, h = p.wrap(BODY_W - 20, 300)
    p.drawOn(c, BODY_X + 20, ypos - h + size * 0.9)
    return ypos - h - 2

# SUMMARY
by = body_section("Professional Summary", by)
style_sum = ParagraphStyle('sum', fontName='Helvetica', fontSize=8.5, leading=13, textColor=DARK)
summary = ("Self-taught IT professional with hands-on experience across Windows and Linux environments, "
           "virtual machine deployment, and network configuration. Holds CompTIA Security+ and completed "
           "the Case Western Reserve University Cybersecurity Bootcamp. Actively develops skills through "
           "home lab projects, penetration testing, and real-world application development. Eager to apply "
           "a strong security mindset and troubleshooting background in an entry-level Help Desk or IT Support role.")
p = Paragraph(summary, style_sum)
w, h = p.wrap(BODY_W, 300)
p.drawOn(c, BODY_X, by - h)
by -= h + 14

# PROJECTS
by = body_section("Technical Projects", by)

projects = [
    {
        "title": "FSBO Finder — Real Estate Research Tool",
        "sub": "HTML / JavaScript / Anthropic API  |  github.com/blacklightprotocol",
        "bullets": [
            "Built a dual-tab web app automating FSBO & probate property research across Northeast Ohio, integrating the Anthropic Claude API for intelligent data analysis.",
            "Managed API key security, rate limiting, and error handling in a self-contained production-ready application — demonstrating end-to-end development skills.",
        ]
    },
    {
        "title": "Penetration Testing Home Lab",
        "sub": "VirtualBox / Kali Linux / Self-Directed Security Research",
        "bullets": [
            "Configured isolated multi-VM lab environments running Kali Linux and vulnerable target machines; practiced recon, scanning, and exploitation using Nmap, Wireshark, and Metasploit.",
            "Applied CompTIA Security+ concepts hands-on: network sniffing, port scanning, privilege escalation, and log analysis.",
        ]
    },
    {
        "title": "Network & SSH Configuration Lab",
        "sub": "Linux (Kali / Debian / Fedora) — Self-Directed Infrastructure Practice",
        "bullets": [
            "Configured SSH key-based authentication across multiple Linux distributions and GitHub; troubleshot networking, package management (apt/dnf), display managers, and OpenSSH.",
        ]
    },
    {
        "title": "AI-Powered Web Application Development",
        "sub": "Anthropic API / HTML / JavaScript",
        "bullets": [
            "Developed functional web applications integrating the Claude API to automate research workflows, demonstrating rapid self-directed learning of emerging technologies.",
        ]
    },
]

for proj in projects:
    c.setFont("Helvetica-Bold", 8.5)
    c.setFillColor(DARK)
    c.drawString(BODY_X, by, proj["title"])
    by -= 11
    c.setFont("Helvetica-Oblique", 7.5)
    c.setFillColor(MGRAY)
    c.drawString(BODY_X, by, proj["sub"])
    by -= 11
    for b in proj["bullets"]:
        by = body_bullet(b, by, size=8)
        by -= 1
    by -= 7

# ADDITIONAL
by = body_section("Additional", by)
adds = [
    "Active GitHub profile (github.com/blacklightprotocol) with documented projects demonstrating initiative and self-directed learning.",
    "Comfortable working across Windows and multiple Linux distributions simultaneously in virtualized environments.",
    "Pursuing continued education in cybersecurity; familiar with CompTIA roadmap (A+, Network+, CySA+).",
]
for a in adds:
    by = body_bullet(a, by, size=8)
    by -= 1

# Bottom rule
c.setStrokeColor(BRDGRAY)
c.setLineWidth(0.6)
c.line(0, MB, PAGE_W, MB)

c.save()
print(f"Done — body y={by:.1f}, sidebar y={sy:.1f}")
