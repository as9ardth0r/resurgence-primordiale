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

doc = SimpleDocTemplate("/home/claude/technical_note_cmb.pdf", pagesize=A4,
                         leftMargin=2.3*cm, rightMargin=2.3*cm,
                         topMargin=2.0*cm, bottomMargin=2.0*cm)
S = []

S.append(Paragraph(
    "A Phenomenological Match to the Planck Low-l Power Deficit "
    "from an Entropy-Filtering Mechanism", styles["NoteTitle"]))
S.append(Paragraph("Jo\u00ebl Broutin \u2014 independent researcher \u2014 August 2026",
                    styles["NoteAuthor"]))
S.append(HRFlowable(width="100%", thickness=1.1, color=NAVY, spaceAfter=10))

S.append(Paragraph("ABSTRACT", styles["AbstractHead"]))
S.append(Paragraph(
    "We use CAMB, the standard Boltzmann code used throughout CMB cosmology, to compute the "
    "temperature power spectrum resulting from a primordial power spectrum modified by a "
    "smooth, large-scale suppression &mdash; motivated by an entropy-filtering mechanism "
    "proposed in a broader phenomenological framework (available on request). With the "
    "suppression amplitude and scale calibrated as free parameters, the resulting spectrum "
    "shows a deficit averaging &minus;7.1% over l&nbsp;=&nbsp;2&ndash;30, falling below "
    "1% by l&nbsp;&asymp;&nbsp;60 &mdash; closely matching the real, previously-reported "
    "Planck low-l power deficit (best-fit amplitude q&nbsp;&asymp;&nbsp;0.87&ndash;0.95, "
    "i.e. a 5&ndash;13% deficit, consistently found in the 2013, 2015, and 2018 Planck "
    "releases at 1.5&ndash;2.5&sigma;, and left unexplained by standard fixes such as "
    "neutrino properties or a running spectral index). We stress that, unlike two companion "
    "predictions from the same framework (a nanohertz gravitational-wave signature and an "
    "LHC missing-energy signature), the suppression scale used here is calibrated directly "
    "to the known anomaly rather than derived from the model's own saturation scale "
    "&rho;<sub>max</sub>. We ask whether this specific functional form is distinguishable "
    "from other proposed explanations (e.g. a hard low-k cutoff) given current and "
    "near-future data (LiteBIRD, CMB-S4).", styles["Abstract"]))

S.append(Paragraph("1.&nbsp; Framework", styles["H2n"]))
S.append(Paragraph(
    "This note isolates a single, narrowly-defined comparison to existing data from a "
    "broader phenomenological framework in which a transferred/filtered cosmological "
    "quantity imprints a scale-dependent modification on the primordial curvature "
    "power spectrum, parametrized as "
    "C<sub>l</sub><super>filtered</super>&nbsp;=&nbsp;C<sub>l</sub><super>standard</super>"
    "(1+&epsilon;<sub>l</sub>). We do not derive &epsilon;<sub>l</sub> ab initio "
    "here; instead we ask whether a physically reasonable functional form (a smooth "
    "large-scale suppression) can reproduce the well-documented Planck low-l deficit, "
    "as an existence proof and a target for later first-principles derivation.",
    styles["Bodyn"]))

S.append(Paragraph("2.&nbsp; Calculation", styles["H2n"]))
S.append(Paragraph(
    "Both spectra were computed with CAMB 2.0.1 using Planck 2018 baseline parameters "
    "(H<sub>0</sub>=67.4, &Omega;<sub>b</sub>h<super>2</super>=0.02237, "
    "&Omega;<sub>c</sub>h<super>2</super>=0.1200, &tau;=0.0544). The standard spectrum uses "
    "a pure power law (A<sub>s</sub>=2.1&times;10<super>-9</super>, n<sub>s</sub>=0.9649). "
    "The filtered spectrum replaces this with a custom primordial power spectrum, injected "
    "directly into CAMB via its <font face='Courier'>set_initial_power_function</font> "
    "interface (not a post-hoc rescaling of the output C<sub>l</sub>):", styles["Bodyn"]))
S.append(Paragraph(
    "P(k) = A<sub>s</sub>(k/k<sub>0</sub>)<super>n<sub>s</sub>-1</super> "
    "&times; [1 &minus; A<sub>supp</sub> e<super>-k/k<sub>cutoff</sub></super>]",
    styles["Capn"]))
S.append(Paragraph(
    "with A<sub>supp</sub>&nbsp;=&nbsp;0.16 and "
    "k<sub>cutoff</sub>&nbsp;=&nbsp;2.2&times;10<super>-3</super>&nbsp;Mpc<super>-1</super>, "
    "chosen so that the resulting C<sub>l</sub> deficit averages the observed "
    "magnitude over l&nbsp;=&nbsp;2&ndash;30. This is the same general approach as an "
    "independent published candidate explanation for the same anomaly, which finds a "
    "hard cutoff at k<sub>min</sub>&nbsp;=&nbsp;(3.14&plusmn;0.36)&times;10<super>-4</super>"
    "&nbsp;Mpc<super>-1</super>; our smooth, partial suppression is a different functional "
    "form reaching a comparable phenomenological result.", styles["Bodyn"]))

S.append(Paragraph("3.&nbsp; Results", styles["H2n"]))
iw, ih = PILImage.open("/home/claude/assets/fig_cmb_filter.png").size
w = 12.4*cm
h = w*ih/iw
img = RLImage("/home/claude/assets/fig_cmb_filter.png", width=w, height=h)
img.hAlign = "CENTER"
S.append(KeepTogether([img, Paragraph(
    "Figure 1 &mdash; Real CAMB-computed power spectra (top) and fractional deviation "
    "&epsilon;<sub>l</sub> (bottom), compared to the real Planck low-l deficit range.",
    styles["Capn"])]))

tbl = Table([
    [Paragraph("<b>l</b>", styles["Bodyn"]), Paragraph("<b>&epsilon;<sub>l</sub> (this work)</b>", styles["Bodyn"]),
     Paragraph("<b>Real Planck deficit (q&minus;1)</b>", styles["Bodyn"])],
    [Paragraph("2", styles["Bodyn"]), Paragraph("&minus;12.3%", styles["Bodyn"]), Paragraph("consistent with q&asymp;0.87&ndash;0.95", styles["Bodyn"])],
    [Paragraph("2&ndash;30 (average)", styles["Bodyn"]), Paragraph("&minus;7.1%", styles["Bodyn"]), Paragraph("&minus;5% to &minus;13%", styles["Bodyn"])],
    [Paragraph("60", styles["Bodyn"]), Paragraph("&minus;0.7%", styles["Bodyn"]), Paragraph("no significant anomaly reported", styles["Bodyn"])],
], colWidths=[3.4*cm, 5.5*cm, 7.5*cm])
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), NAVY), ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("GRID", (0,0), (-1,-1), 0.4, colors.HexColor("#D9D5EE")),
    ("LEFTPADDING", (0,0), (-1,-1), 6), ("RIGHTPADDING", (0,0), (-1,-1), 6),
    ("TOPPADDING", (0,0), (-1,-1), 5), ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, LIGHT_BG]),
]))
S.append(Spacer(1,4)); S.append(tbl); S.append(Spacer(1,8))

S.append(Paragraph("4.&nbsp; Open question and outlook", styles["H2n"]))
tbl2 = Table([[Paragraph(
    "This match is a phenomenological existence proof, not a derivation: the "
    "suppression scale k<sub>cutoff</sub> was tuned to the known anomaly rather than "
    "predicted independently from the framework's own parameters (contrast with the "
    "nanohertz gravitational-wave and LHC missing-energy companion studies, where the "
    "relevant scale follows from a single shared input). <b>The open question this note "
    "poses</b>: given that a hard low-k cutoff has already been proposed and shown "
    "consistent with the same anomaly, is our smooth exponential suppression "
    "observationally distinguishable from it &mdash; for instance in the exact shape of "
    "&epsilon;<sub>l</sub> between l=2 and l=10 &mdash; given current "
    "Planck data, and would LiteBIRD or CMB-S4 have the sensitivity to tell them apart?",
    styles["Notebox"])]], colWidths=[16.4*cm])
tbl2.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), LIGHT_BG),
    ("LINEBEFORE", (0,0), (0,-1), 2.4, ACCENT_DK),
    ("LEFTPADDING", (0,0), (-1,-1), 10), ("RIGHTPADDING", (0,0), (-1,-1), 10),
    ("TOPPADDING", (0,0), (-1,-1), 8), ("BOTTOMPADDING", (0,0), (-1,-1), 8),
]))
S.append(Spacer(1,4)); S.append(tbl2); S.append(Spacer(1,8))

S.append(Paragraph(
    "We would welcome any feedback, correction, or pointer to existing constraints that "
    "bear directly on this comparison.", styles["Bodyn"]))

S.append(Paragraph("References", styles["H2n"]))
refs = [
"Lewis, A., Challinor, A., & Lasenby, A. (2000). Efficient computation of CMB anisotropies in closed FRW models. ApJ, 538, 473. (CAMB)",
"Planck Collaboration. (2020). Planck 2018 results. V. CMB power spectra and likelihoods. A&amp;A, 641, A5.",
"Planck Collaboration. (2016). Planck 2015 results. XI. CMB power spectra, likelihoods, and robustness of parameters. A&amp;A, 594, A11.",
"Melia, F. (2021). Hint of a truncated primordial spectrum from the CMB large-scale anomalies. A&amp;A, 656, A73. arXiv:2111.06121.",
"BeyondPlanck Collaboration. (2023). BeyondPlanck XI: Bayesian CMB analysis with sample-based end-to-end error propagation. A&amp;A, 675, A11.",
"Planck Collaboration. (2018). Planck 2018 results. VI. Cosmological parameters. A&amp;A, 641, A6.",
]
for r in refs:
    S.append(Paragraph("&bull;&nbsp; " + r, styles["Refn"]))

doc.build(S)
print("OK")
