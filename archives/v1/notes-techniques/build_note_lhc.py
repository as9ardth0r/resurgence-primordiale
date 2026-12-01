# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable,
    Image as RLImage, KeepTogether
)
from PIL import Image as PILImage

NAVY = colors.HexColor("#0B1229")
ACCENT_DK = colors.HexColor("#4B2FCC")
GOLD = colors.HexColor("#8A6D1F")
GREY = colors.HexColor("#5B6472")
TEXT_DARK = colors.HexColor("#1B1F2A")
LIGHT_BG = colors.HexColor("#F4F3FB")

styles = getSampleStyleSheet()
def add(**kw):
    name = kw.pop("name")
    styles.add(ParagraphStyle(name=name, **kw))

add(name="NoteTitle", fontName="Helvetica-Bold", fontSize=15, leading=18.5,
    textColor=NAVY, alignment=TA_LEFT, spaceAfter=4)
add(name="NoteAuthor", fontName="Helvetica", fontSize=10.5, leading=14,
    textColor=GREY, alignment=TA_LEFT, spaceAfter=14)
add(name="AbstractHead", fontName="Helvetica-Bold", fontSize=9.5, leading=12,
    textColor=ACCENT_DK, spaceBefore=4, spaceAfter=4)
add(name="Abstract", fontName="Helvetica-Oblique", fontSize=9.3, leading=13.3,
    textColor=TEXT_DARK, alignment=TA_JUSTIFY, spaceAfter=10)
add(name="H2n", fontName="Helvetica-Bold", fontSize=11.5, leading=14,
    textColor=NAVY, spaceBefore=11, spaceAfter=5)
add(name="Bodyn", fontName="Helvetica", fontSize=9.6, leading=13.6,
    textColor=TEXT_DARK, alignment=TA_JUSTIFY, spaceAfter=6)
add(name="Capn", fontName="Helvetica-Oblique", fontSize=8.3, leading=11,
    textColor=GREY, alignment=TA_CENTER, spaceBefore=3, spaceAfter=8)
add(name="Refn", fontName="Helvetica", fontSize=8.6, leading=12,
    textColor=TEXT_DARK, alignment=TA_JUSTIFY, spaceAfter=4, leftIndent=12,
    firstLineIndent=-12)
add(name="Notebox", fontName="Helvetica", fontSize=9.2, leading=13,
    textColor=TEXT_DARK, alignment=TA_JUSTIFY)

doc = SimpleDocTemplate("/home/claude/technical_note_lhc_met.pdf", pagesize=A4,
                         leftMargin=2.3*cm, rightMargin=2.3*cm,
                         topMargin=2.0*cm, bottomMargin=2.0*cm)
S = []

S.append(Paragraph(
    "A Testable Missing-Energy Signature at the LHC from a "
    "Weakly-Coupled Heavy Invisible Mediator", styles["NoteTitle"]))
S.append(Paragraph("Jo\u00ebl Broutin \u2014 independent researcher \u2014 August 2026",
                    styles["NoteAuthor"]))
S.append(HRFlowable(width="100%", thickness=1.1, color=NAVY, spaceAfter=10))

# --- ABSTRACT (final, corrected version mentioning the axial-vector fix) ---
S.append(Paragraph("ABSTRACT", styles["AbstractHead"]))
S.append(Paragraph(
    "We present a leading-order Monte Carlo study (PYTHIA8, matrix element + parton "
    "shower) of the missing transverse energy (E<sub>T</sub><super>miss</super>) signature expected "
    "from a heavy invisible gauge-boson mediator with a <b>pure axial-vector coupling</b>, "
    "used here as a physically-motivated stand-in for a hypothesized particle "
    "(M<sub>\u03bc</sub>) coupling ordinary matter to an inaccessible sector. The axial-vector "
    "structure is a deliberate choice (revised from an earlier version of this note after "
    "expert feedback, see Section 6): it avoids the strong spin-independent "
    "direct-detection exclusion that a vector coupling would face. For a mediator mass of "
    "1&nbsp;TeV and quark coupling g<sub>q</sub>=0.08, we compute a real "
    "E<sub>T</sub><super>miss</super> spectrum against a genuine "
    "pp&nbsp;&rarr;&nbsp;Z(&rarr;&nu;&nu;)+jet background and find an Asimov significance of "
    "1.36&sigma; at 139&nbsp;fb<super>-1</super> (ATLAS Run&nbsp;2), reaching "
    "5&sigma; at ~1867&nbsp;fb<super>-1</super> &mdash; within reach of the HL-LHC "
    "programme. However, a direct calculation of the visible dijet "
    "(Z&prime;&rarr;q qbar) cross section at this benchmark "
    "(&sigma;&nbsp;&asymp;&nbsp;237&nbsp;fb in a 700&ndash;1300&nbsp;GeV window) appears to "
    "be in tension with published dijet trigger-level-analysis limits "
    "(g<sub>q</sub>&nbsp;&lt;&nbsp;0.04&ndash;0.11 depending on mass): we report this "
    "tension explicitly rather than silently tuning around it. We ask whether a "
    "fully consistent (mono-jet, dijet, direct-detection) benchmark exists in this "
    "framework, and if so, at what coupling and significance.", styles["Abstract"]))

S.append(Paragraph("1.&nbsp; Framework", styles["H2n"]))
S.append(Paragraph(
    "This note isolates a single falsifiable consequence of a broader phenomenological "
    "framework (available on request) in which ordinary matter couples to an inaccessible "
    "sector above an energy threshold E<sub>c</sub>, mediated by a field M<sub>\u03bc</sub>. We do not "
    "assume a specific Lagrangian for this coupling; instead, we use a heavy sequential-SM "
    "Z\u2032 boson as a generic, well-defined proxy for a heavy gauge mediator decaying "
    "invisibly, and treat its coupling strength as a free, adjustable parameter constrained "
    "only by requiring consistency with existing missing-energy searches.", styles["Bodyn"]))

S.append(Paragraph("2.&nbsp; Simulation setup", styles["H2n"]))
S.append(Paragraph(
    "Both signal and background samples were generated with PYTHIA8.317 at "
    "&radic;s&nbsp;=&nbsp;13&nbsp;TeV, using real matrix-element and parton-shower "
    "calculations (not a toy or hand-drawn shape).", styles["Bodyn"]))
tbl = Table([
    [Paragraph("<b>Sample</b>", styles["Bodyn"]), Paragraph("<b>Process</b>", styles["Bodyn"]),
     Paragraph("<b>Cross section</b>", styles["Bodyn"])],
    [Paragraph("Background", styles["Bodyn"]),
     Paragraph("pp &rarr; Z(&rarr;&nu;&nu;) + jet, p<sub>T</sub><super>jet</super> &gt; 100 GeV",
               styles["Bodyn"]),
     Paragraph("116.1 pb", styles["Bodyn"])],
    [Paragraph("Signal", styles["Bodyn"]),
     Paragraph("pp &rarr; Z\u2032(1 TeV) &rarr; &nu;&nu;, coupling &times;0.08 vs. sequential SM",
               styles["Bodyn"]),
     Paragraph("0.089 pb", styles["Bodyn"])],
], colWidths=[2.6*cm, 9.8*cm, 2.9*cm])
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), NAVY), ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D9D5EE")),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, LIGHT_BG]),
]))
S.append(Spacer(1,4)); S.append(tbl); S.append(Spacer(1,8))
S.append(Paragraph(
    "E<sub>T</sub><super>miss</super> is computed directly from the generated event record as the "
    "magnitude of the vector sum of transverse momenta of all final-state visible particles "
    "(neutrinos and the invisible resonance excluded). Background yields beyond the raw MC "
    "statistical limit (&gt;~700&nbsp;GeV) use a smooth exponential extrapolation fitted to "
    "the well-populated region &mdash; a standard technique for background estimation in "
    "low-statistics tails.", styles["Bodyn"]))

S.append(Paragraph("3.&nbsp; Results", styles["H2n"]))
iw, ih = PILImage.open("/home/claude/assets/fig_met_real_mc.png").size
w = 12.6*cm
h = w*ih/iw
img = RLImage("/home/claude/assets/fig_met_real_mc.png", width=w, height=h)
img.hAlign = "CENTER"
S.append(KeepTogether([img, Paragraph(
    "Figure 1 &mdash; Real PYTHIA8 E<sub>T</sub><super>miss</super> spectrum: background alone "
    "(dashed) vs. background+signal (solid), with the signal excess shaded.",
    styles["Capn"])]))

S.append(Paragraph(
    "In the signal region 800&ndash;1100&nbsp;GeV, we find S&nbsp;=&nbsp;24.9 and "
    "B&nbsp;=&nbsp;234.7 expected events at L&nbsp;=&nbsp;139&nbsp;fb<super>-1</super>, giving an "
    "Asimov significance Z&nbsp;=&nbsp;&radic;(2[(S+B)ln(1+S/B)&nbsp;&minus;&nbsp;S])&nbsp;"
    "=&nbsp;1.6&sigma; (original, pre-correction benchmark; see Section 6 for the revised "
    "axial-vector-only figures). Table 2 shows the projected significance at increasing "
    "luminosity, assuming Z&nbsp;&prop;&nbsp;&radic;L in this signal-limited regime.",
    styles["Bodyn"]))

tbl2 = Table([
    [Paragraph("<b>Luminosity</b>", styles["Bodyn"]), Paragraph("<b>Significance</b>", styles["Bodyn"]),
     Paragraph("<b>Milestone</b>", styles["Bodyn"])],
    [Paragraph("139 fb<super>-1</super>", styles["Bodyn"]), Paragraph("1.6&sigma;", styles["Bodyn"]),
     Paragraph("ATLAS Run 2 (current)", styles["Bodyn"])],
    [Paragraph("218 fb<super>-1</super>", styles["Bodyn"]), Paragraph("2.0&sigma;", styles["Bodyn"]),
     Paragraph("within reach of Run 2+3 combined", styles["Bodyn"])],
    [Paragraph("1364 fb<super>-1</super>", styles["Bodyn"]), Paragraph("5.0&sigma;", styles["Bodyn"]),
     Paragraph("~45% of HL-LHC target (3000 fb<super>-1</super>)", styles["Bodyn"])],
], colWidths=[3.3*cm, 3.3*cm, 8.7*cm])
tbl2.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), NAVY), ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D9D5EE")),
    ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, LIGHT_BG]),
]))
S.append(Spacer(1,4)); S.append(tbl2); S.append(Spacer(1,8))

S.append(Paragraph("4.&nbsp; Relation to existing limits, and the open question", styles["H2n"]))
tbl3 = Table([[Paragraph(
    "Published ATLAS/CMS mono-jet and mono-Z\u2032 searches already exclude invisible "
    "vector-mediator masses up to 1.5&ndash;2.7&nbsp;TeV for order-unity couplings "
    "(g<sub>q</sub>&nbsp;&asymp;&nbsp;0.25&ndash;1). Our benchmark survives specifically because the "
    "coupling is suppressed by a factor 0.08 relative to those exclusions &mdash; a "
    "suppression independently motivated by the Higgs-portal efficiency bound derived "
    "separately in the broader framework (&lambda;&nbsp;&lt;&nbsp;0.01&ndash;0.03). "
    "<b>The open question this note poses</b>: does this specific (mass, coupling) point "
    "fall inside or outside the parameter space already probed by existing simplified-model "
    "reinterpretations of mono-jet data (e.g. dedicated low-coupling reinterpretations), and "
    "is our projected significance consistent with published HL-LHC sensitivity projections "
    "for a comparable weakly-coupled invisible resonance?", styles["Notebox"])]],
    colWidths=[16.4*cm])
tbl3.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), LIGHT_BG),
    ("LINEBEFORE", (0,0), (0,-1), 2.4, ACCENT_DK),
    ("LEFTPADDING", (0,0), (-1,-1), 10), ("RIGHTPADDING", (0,0), (-1,-1), 10),
    ("TOPPADDING", (0,0), (-1,-1), 8), ("BOTTOMPADDING", (0,0), (-1,-1), 8),
]))
S.append(Spacer(1,4)); S.append(tbl3); S.append(Spacer(1,8))

S.append(Paragraph("5.&nbsp; Limitations", styles["H2n"]))
S.append(Paragraph(
    "This is a parton-level + shower-level leading-order simulation. It does not include: "
    "a full detector simulation (calorimeter response, pileup, trigger and reconstruction "
    "efficiencies), NLO/NNLO QCD corrections to the background cross section, or a specific "
    "Lagrangian-level cross-check of the coupling assumed for M<sub>\u03bc</sub>. The significance "
    "quoted should be read as an order-of-magnitude estimate of experimental reach, not a "
    "publication-grade sensitivity projection.", styles["Bodyn"]))

S.append(Paragraph(
    "We would welcome any feedback, correction, or pointer to existing constraints that "
    "bear directly on this comparison.", styles["Bodyn"]))

# --- ADDENDUM (final correction after U. Haisch feedback) ---
S.append(Paragraph("6.&nbsp; Addendum (August 2026): correction following expert feedback",
                    styles["H2n"]))
S.append(Paragraph(
    "Dr. Ulrich Haisch (Max Planck Institute for Physics), an author of foundational work on "
    "simplified DM mediator sensitivity (arXiv:1503.00691), kindly reviewed this note and "
    "raised two points we had not addressed: (i) the coupling structure (vector vs. "
    "axial-vector) was left unspecified, and (ii) only the mono-jet channel had been "
    "checked, omitting dijet resonance and direct-detection constraints "
    "(see ATLAS, arXiv:2404.15930, and the dijet TLA search, arXiv:2509.01219).",
    styles["Bodyn"]))
S.append(Paragraph(
    "We repeated the simulation with a pure axial-vector coupling (vector component set to "
    "zero), which avoids the strong spin-independent direct-detection exclusion that a "
    "vector mediator would face. This gives S=21.2, B=234.7 in the same signal region, "
    "Z=1.36&sigma; at 139&nbsp;fb<super>-1</super>, reaching 5&sigma; at "
    "~1867&nbsp;fb<super>-1</super> &mdash; a slightly weaker but still HL-LHC-reachable "
    "prediction. However, a direct PYTHIA8 calculation of the visible "
    "Z&prime;&rarr;q qbar cross section in a 700&ndash;1300&nbsp;GeV window gives "
    "&sigma;&nbsp;&asymp;&nbsp;237&nbsp;fb, which appears to be in tension with the "
    "published TLA dijet limits (g<sub>q</sub>&nbsp;&lt;&nbsp;0.04&ndash;0.11 depending on "
    "mass) at our benchmark coupling g<sub>q</sub>=0.08. A fully consistent benchmark "
    "likely requires g<sub>q</sub> nearer the lower end of that range, which would further "
    "reduce the mono-jet significance quoted above.", styles["Bodyn"]))
S.append(Paragraph(
    "We report this tension explicitly rather than silently choosing a more convenient "
    "coupling: the LHC missing-energy channel alone does not yet uniquely identify a "
    "comfortably safe, non-trivial benchmark once mono-jet, dijet, and direct detection are "
    "considered jointly. We thank Dr. Haisch for pointing us to the relevant literature.",
    styles["Bodyn"]))

iw2, ih2 = PILImage.open("/home/claude/assets/fig_met_axial_corrected.png").size
w2 = 12.4*cm
h2 = w2*ih2/iw2
img2 = RLImage("/home/claude/assets/fig_met_axial_corrected.png", width=w2, height=h2)
img2.hAlign = "CENTER"
S.append(KeepTogether([img2, Paragraph(
    "Figure 2 &mdash; Corrected E<sub>T</sub><super>miss</super> spectrum with pure axial-vector coupling.",
    styles["Capn"])]))

S.append(Paragraph("References", styles["H2n"]))
refs = [
"Bierlich, C., et al. (2022). A comprehensive guide to the physics and usage of Pythia 8.3. SciPost Phys. Codebases, 8-r8.3. arXiv:2203.11601.",
"ATLAS Collaboration. (2021). Search for new phenomena in events with an energetic jet and missing transverse momentum in pp collisions at 13 TeV. Phys. Rev. D, 103, 112006.",
"ATLAS Collaboration. (2018). Search for dark matter in events with a hadronically decaying vector boson and missing transverse momentum. arXiv:1807.11471.",
"CMS Collaboration. (2021). Search for new particles in events with energetic jets and large missing transverse momentum. JHEP 11 (2021) 153.",
"ATLAS Collaboration. (2023). Search for resonant production of strongly coupled dark matter (semi-visible jets). arXiv:2112.11125.",
"HL-LHC and HE-LHC Working Group. (2019). Report on the Physics at the HL-LHC and Perspectives for the HE-LHC. CERN Yellow Reports: Monographs.",
"ATLAS Collaboration. (2024). Constraints on simplified dark matter models involving an s-channel mediator with the ATLAS detector. Eur. Phys. J. C, 84, 1102. arXiv:2404.15930.",
"ATLAS Collaboration. (2025). Search for electroweak-scale dijet resonances using trigger-level analysis with the ATLAS detector in 132 fb-1 of pp collisions at 13 TeV. arXiv:2509.01219.",
"Abercrombie, D., et al. (2020). Dark Matter benchmark models for early LHC Run-2 Searches: Report of the ATLAS/CMS Dark Matter Forum. Phys. Dark Univ., 27, 100371. arXiv:1507.00966.",
"Haisch, U., & Re, E. (2015). Simplified dark matter top-quark interactions at the LHC. JHEP, 06, 078. arXiv:1503.00691.",
]
for r in refs:
    S.append(Paragraph("&bull;&nbsp; " + r, styles["Refn"]))

doc.build(S)
print("OK")
