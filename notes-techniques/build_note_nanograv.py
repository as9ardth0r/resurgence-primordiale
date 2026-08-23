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

add(name="NoteTitle", fontName="Helvetica-Bold", fontSize=15.5, leading=19,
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
add(name="Eqn", fontName="Helvetica-Oblique", fontSize=10.3, leading=14,
    textColor=NAVY, alignment=TA_CENTER, spaceBefore=5, spaceAfter=5)
add(name="Capn", fontName="Helvetica-Oblique", fontSize=8.3, leading=11,
    textColor=GREY, alignment=TA_CENTER, spaceBefore=3, spaceAfter=8)
add(name="Refn", fontName="Helvetica", fontSize=8.6, leading=12,
    textColor=TEXT_DARK, alignment=TA_JUSTIFY, spaceAfter=4, leftIndent=12,
    firstLineIndent=-12)
add(name="Notebox", fontName="Helvetica", fontSize=9.2, leading=13,
    textColor=TEXT_DARK, alignment=TA_JUSTIFY)
add(name="NoteboxHead", fontName="Helvetica-Bold", fontSize=9, leading=12,
    textColor=ACCENT_DK, spaceAfter=3)

doc = SimpleDocTemplate("/home/claude/technical_note_nanograv.pdf", pagesize=A4,
                         leftMargin=2.3*cm, rightMargin=2.3*cm,
                         topMargin=2.0*cm, bottomMargin=2.0*cm)
S = []

S.append(Paragraph(
    "A Testable Nanohertz Gravitational-Wave Signature from a "
    "QCD-Scale Cosmological Saturation Event", styles["NoteTitle"]))
S.append(Paragraph("Jo\u00ebl Broutin \u2014 independent researcher \u2014 August 2026",
                    styles["NoteAuthor"]))
S.append(HRFlowable(width="100%", thickness=1.1, color=NAVY, spaceAfter=10))

S.append(Paragraph("ABSTRACT", styles["AbstractHead"]))
S.append(Paragraph(
    "We outline a phenomenological scenario in which a saturation-triggered cosmological "
    "transition, occurring at an energy scale comparable to the QCD confinement scale "
    "(T&nbsp;\u2248&nbsp;150&ndash;200&nbsp;MeV), produces a stochastic gravitational-wave background "
    "peaking at f<sub>peak</sub>&nbsp;\u2248&nbsp;22&nbsp;nHz \u2014 within the sensitivity band of "
    "current pulsar timing arrays. Using standard horizon-crossing redshift relations and a "
    "sound-wave phase-transition spectral template, we find that reproducing the amplitude "
    "reported by NANOGrav (15-year data set) requires an energy-conversion efficiency "
    "\u03b5&nbsp;\u2248&nbsp;0.9%, well within the range considered plausible for first-order "
    "transitions, and that the predicted total energy density sits roughly two orders of "
    "magnitude below the \u0394N<sub>eff</sub> bound from BBN and CMB. We ask whether this "
    "spectral shape is compatible with existing Bayesian constraints on QCD-transition "
    "parameters derived from PTA data, and whether the predicted curvature within the PTA "
    "band (as opposed to a pure power law) is within reach of near-term sensitivity "
    "improvements.", styles["Abstract"]))

S.append(Paragraph("1.&nbsp; Framework", styles["H2n"]))
S.append(Paragraph(
    "The scenario considered here originates from a broader phenomenological framework "
    "positing a 3D membrane embedded in a higher-dimensional bulk, in which matter falling "
    "into black holes is transferred into the bulk and accumulates until a critical energy "
    "density \u03c1<sub>max</sub> is reached. At that point, the system undergoes a phase "
    "inversion, releasing energy back into the 3D sector. We do not assume this transfer "
    "mechanism itself is established; rather, we isolate a single quantitative consequence "
    "that follows once an energy scale is assigned to \u03c1<sub>max</sub>, and test it against "
    "existing data. The full theoretical context is available on request; this note focuses "
    "exclusively on the falsifiable prediction.", styles["Bodyn"]))

S.append(Paragraph("2.&nbsp; Frequency of the predicted signal", styles["H2n"]))
S.append(Paragraph(
    "For a source of horizon size at production, the frequency observed today follows from "
    "entropy conservation and the Friedmann equation in radiation domination:",
    styles["Bodyn"]))
S.append(Paragraph(
    "f<sub>0</sub> = H(T<sub>*</sub>) \u00d7 (a<sub>*</sub>/a<sub>0</sub>), "
    "&nbsp;&nbsp; H(T<sub>*</sub>) = 1.66&nbsp;\u221ag<sub>*</sub>&nbsp;T<sub>*</sub><super>2</super>/M<sub>Pl</sub>",
    styles["Eqn"]))
S.append(Paragraph(
    "Setting T<sub>*</sub>&nbsp;\u2248&nbsp;180&nbsp;MeV (g<sub>*</sub>&nbsp;\u2248&nbsp;15, "
    "QCD confinement scale) gives f<sub>0</sub>&nbsp;\u2248&nbsp;22&nbsp;nHz, squarely within "
    "the frequency range probed by 15-year pulsar timing baselines. By contrast, setting "
    "T<sub>*</sub> at the TeV scale (motivated independently by collider missing-energy "
    "constraints on a related coupling threshold in the same framework) shifts the signal "
    "into the milliHertz band (LISA), not yet accessible.", styles["Bodyn"]))

S.append(Paragraph("3.&nbsp; Amplitude and efficiency", styles["H2n"]))
S.append(Paragraph(
    "Converting the NANOGrav 15-year characteristic strain (A&nbsp;\u2248&nbsp;2.4\u00d710<super>-15</super> "
    "at f<sub>yr</sub>) to \u03a9<sub>GW</sub>h<super>2</super> and comparing to the standard "
    "radiation density today (\u03a9<sub>r</sub>h<super>2</super>&nbsp;\u2248&nbsp;4.15\u00d710<super>-5</super>) "
    "gives \u03a9<sub>GW</sub>h<super>2</super>&nbsp;\u2248&nbsp;3.6\u00d710<super>-9</super> at the reference "
    "frequency, corresponding to a generic conversion efficiency", styles["Bodyn"]))
S.append(Paragraph(
    "\u03b5 &nbsp;=&nbsp; \u221a(\u03a9<sub>GW</sub>/\u03a9<sub>r</sub>) &nbsp;\u2248&nbsp; 0.9%",
    styles["Eqn"]))
S.append(Paragraph(
    "a value consistent with the efficiencies typically quoted for moderately strong "
    "first-order phase transitions in the literature (roughly 0.1%&ndash;few tens of percent, "
    "depending on wall velocity and transition strength).", styles["Bodyn"]))

S.append(Paragraph("4.&nbsp; Consistency check: \u0394N<sub>eff</sub>", styles["H2n"]))
S.append(Paragraph(
    "A relic GW background present at BBN contributes to the effective number of relativistic "
    "species and is bounded by \u03a9<sub>GW</sub>h<super>2</super>&nbsp;&lt;&nbsp;5.6\u00d710<super>-6</super>"
    "&nbsp;\u00d7&nbsp;\u0394N<sub>eff</sub>, with \u0394N<sub>eff</sub>&nbsp;&lt;&nbsp;0.3 (Planck+BBN, "
    "~95%&nbsp;CL), i.e. \u03a9<sub>GW</sub>h<super>2</super>&nbsp;&lt;&nbsp;1.7\u00d710<super>-6</super> "
    "integrated over the spectrum. Our order-of-magnitude estimate of the integrated "
    "spectrum (\u2248&nbsp;1.8\u00d710<super>-8</super>) sits roughly 90\u00d7 below this bound.",
    styles["Bodyn"]))

S.append(Paragraph("5.&nbsp; Predicted spectral shape", styles["H2n"]))
S.append(Paragraph(
    "Adopting the standard sound-wave template used for first-order phase-transition spectra:",
    styles["Bodyn"]))
S.append(Paragraph(
    "\u03a9<sub>GW</sub>(f) = \u03a9<sub>peak</sub> (f/f<sub>peak</sub>)<super>3</super> "
    "[7 / (4 + 3(f/f<sub>peak</sub>)<super>2</super>)]<super>7/2</super>",
    styles["Eqn"]))

iw, ih = PILImage.open("/home/claude/assets/fig_gw_note_en.png").size
w = 12.5*cm
h = w*ih/iw
img = RLImage("/home/claude/assets/fig_gw_note_en.png", width=w, height=h)
img.hAlign = "CENTER"
S.append(KeepTogether([img, Paragraph(
    "Figure 1 &mdash; Predicted \u03a9<sub>GW</sub>h<super>2</super> spectrum, peaking within the "
    "NANOGrav 15-year sensitivity band.", styles["Capn"])]))

S.append(Paragraph(
    "Unlike a pure power law, this template predicts detectable curvature inside the PTA "
    "band itself (rise&nbsp;\u221d&nbsp;f<super>3</super>, fall&nbsp;\u221d&nbsp;f<super>-4</super> "
    "past the peak) &mdash; a feature current running-power-law analyses cannot yet confirm or "
    "exclude, but which should become testable as PTA baselines lengthen.", styles["Bodyn"]))

S.append(Paragraph("6.&nbsp; Relation to prior work, and the open question", styles["H2n"]))
tbl = Table([[Paragraph(
    "This is not a new proposal in isolation: NANOGrav's own search for new-physics "
    "interpretations of the 15-year signal found several cosmological models &mdash; including "
    "first-order phase transitions &mdash; statistically competitive with (Bayes factors "
    "10&ndash;100 relative to) the standard supermassive-binary interpretation. At least two "
    "dedicated studies have already proposed a QCD confinement-deconfinement transition as "
    "the NANOGrav source, including a Bayesian parameter inference against the same data set "
    "using PTArcade. <b>The open question this note poses</b>: does the specific spectral "
    "shape and efficiency derived here (\u03b5&nbsp;\u2248&nbsp;0.9%, from a saturation-driven "
    "rather than bubble-nucleation mechanism) fall inside or outside the posterior parameter "
    "space (\u03b2/H<sub>*</sub>, wall velocity, \u03ba<sub>sw</sub>) already published for the "
    "QCD-transition interpretation? A direct comparison would either strengthen or rule out "
    "this scenario as observationally distinct from the existing proposals.",
    styles["Notebox"])]], colWidths=[16.4*cm])
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,-1), LIGHT_BG),
    ("LINEBEFORE", (0,0), (0,-1), 2.4, ACCENT_DK),
    ("LEFTPADDING", (0,0), (-1,-1), 10), ("RIGHTPADDING", (0,0), (-1,-1), 10),
    ("TOPPADDING", (0,0), (-1,-1), 8), ("BOTTOMPADDING", (0,0), (-1,-1), 8),
]))
S.append(Spacer(1,4)); S.append(tbl); S.append(Spacer(1,8))

S.append(Paragraph(
    "We would welcome any feedback, correction, or pointer to existing constraints that "
    "bear directly on this comparison.", styles["Bodyn"]))

S.append(Paragraph("References", styles["H2n"]))
refs = [
"Agazie, G., et al. (NANOGrav Collaboration). (2023). The NANOGrav 15 yr data set: Evidence for a gravitational-wave background. ApJL, 951(1), L8.",
"Afzal, A., et al. (NANOGrav Collaboration). (2023). The NANOGrav 15 yr data set: Search for signals from new physics. ApJL, 951(1), L11.",
"Chen, Z.-C., Li, S.-L., Wu, P., & Yu, H. (2024). NANOGrav hints for first-order confinement-deconfinement phase transition in different QCD-matter scenarios. Phys. Rev. D, 109, 043022. arXiv:2312.01824.",
"He, S., Li, L., Wang, S., & Wang, S.-J. (2025). Constraints on holographic QCD phase transitions from PTA observations. Sci. China Phys. Mech. Astron., 68, 210411. arXiv:2308.07257.",
"Caprini, C., & Figueroa, D. G. (2018). Cosmological backgrounds of gravitational waves. Class. Quantum Grav., 35, 163001.",
"Planck Collaboration. (2018). Planck 2018 results. VI. Cosmological parameters. A&amp;A, 641, A6.",
]
for r in refs:
    S.append(Paragraph("&bull;&nbsp; " + r, styles["Refn"]))

doc.build(S)
print("OK")
