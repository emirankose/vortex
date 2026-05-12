# -*- coding: utf-8 -*-
"""VORTEX projesi — Word ve PDF rapor üretir. Görsel: rapor/kaynak-gorsel.png"""

from __future__ import annotations

import sys
from pathlib import Path

RAPOR_DIR = Path(__file__).resolve().parent
PROJECT_DIR = RAPOR_DIR.parent
IMAGE_PATH = RAPOR_DIR / "kaynak-gorsel.png"
OUT_DOCX = RAPOR_DIR / "VORTEX_Proje_Raporu.docx"
OUT_PDF = RAPOR_DIR / "VORTEX_Proje_Raporu.pdf"


def build_docx() -> None:
    from docx import Document
    from docx.shared import Inches, Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH

    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    def h(text: str, level: int = 1) -> None:
        doc.add_heading(text, level=level)

    def p(text: str) -> None:
        doc.add_paragraph(text)

    h("VORTEX Modeli — Proje Raporu", 0)
    p(
        "Bu belge, VORTEX yazılım geliştirme modeli tanıtım web sitesinin "
        "tasarımı, uygulanması ve GitHub üzerinden yayımlanması sürecini özetler."
    )
    p("Tarih: 12 Mayıs 2026")
    p("")

    h("Şekil 1. Orijinal VORTEX modeli görseli (referans infografik)", level=2)
    if IMAGE_PATH.is_file():
        doc.add_picture(str(IMAGE_PATH), width=Inches(6.3))
        p(
            "Kaynak: İlk proje brief’inde paylaşılan WhatsApp görseli; "
            "yedi aşamalı girdap metaforu ve açıklama metinlerini içerir."
        )
    else:
        p("[Uyarı] kaynak-gorsel.png bulunamadı; görsel bu bölüme eklenemedi.")

    doc.add_page_break()

    h("1. Özet", level=1)
    p(
        "Statik bir tanıtım sitesi geliştirilmiştir. Amaç, VORTEX modelini "
        "Türkçe olarak modern bir arayüzle anlatmak; döngüsel süreç, geri bildirim, "
        "test ve bakım vurgularını hem metin hem görsel metaforla desteklemektir."
    )

    h("2. Proje kapsamı ve gereksinimler", level=1)
    p(
        "Kullanıcı talepleri doğrultusunda yalnızca HTML, CSS ve JavaScript "
        "kullanılmış; ayrıca README.md hazırlanmıştır. İstenen bölümler: "
        "Hero, VORTEX Nedir, Aşamalar (kartlar), Neden VORTEX, girdap metaforu "
        "alanı (CSS animasyon), geleneksel model ile karşılaştırma tablosu ve Sonuç."
    )
    p(
        "Tasarım: koyu lacivert zemin, turuncu–mavi–mor–turkuaz gradientler, "
        "cam (glassmorphism) kartlar, hover efektleri, responsive düzen, "
        "scroll ile fade-in animasyonları, Türkçe karakter desteği."
    )

    h("3. Teknik mimari", level=1)
    p("• index.html — Semantik yapı, lang=\"tr\", UTF-8, erişilebilir tablo, yapışkan üst menü ve mobil menü.")
    p("• style.css — Tasarım değişkenleri, grid/flex düzenleri, spiral animasyonu, prefers-reduced-motion desteği.")
    p("• script.js — data-scroll ile yumuşak kaydırma, IntersectionObserver ile .reveal animasyonu, girdap alanında kısa hız artışı, yıl alanı.")

    h("4. Site bölümleri", level=1)
    rows = [
        ("Hero", "Başlık, alt başlık, açıklama; Modeli İncele / Aşamaları Gör butonları."),
        ("VORTEX Nedir?", "Döngüsel aşamalar ve girdap metaforu."),
        ("Aşamalar", "Planlama, geliştirme, test, uygulama, bakım kartları."),
        ("Neden VORTEX?", "Beş maddelik gerekçe listesi."),
        ("Görsel metafor", "Üçlü dönen spiral ve çevrede aşama etiketleri."),
        ("Karşılaştırma", "Geleneksel vs VORTEX tablosu."),
        ("Sonuç", "Sürekli iyileştirme ve kullanıcı memnuniyeti özeti."),
    ]
    table = doc.add_table(rows=len(rows), cols=2)
    table.style = "Table Grid"
    for i, (baslik, aciklama) in enumerate(rows):
        table.rows[i].cells[0].text = baslik
        table.rows[i].cells[1].text = aciklama

    h("5. GitHub ve sürüm kontrolü", level=1)
    p(
        "Yerel depo başlatılmış, https://github.com/emirankose/vortex.git "
        "adresi origin olarak eklenmiştir. Uzak depoda önceden bulunan kısa "
        "README ile birleştirme (unrelated histories) yapılmış; README çakışması "
        "detaylı proje README’si korunarak çözülmüş, ardından main dalına push "
        "tamamlanmıştır."
    )

    h("6. Dosya yapısı (köke göre)", level=1)
    for rel in ("index.html", "style.css", "script.js", "README.md", "rapor/kaynak-gorsel.png", "rapor/generate_report.py"):
        p(f"• {rel}")

    h("7. Sonuç", level=1)
    p(
        "Proje hedefleri karşılanmış; site çevrimdışı açılabilir, GitHub’da "
        "sürümlenmiştir. İstenirse GitHub Pages ile yayın veya ek medya "
        "varlıkları genişletilebilir."
    )

    doc.save(str(OUT_DOCX))
    print("Word:", OUT_DOCX)


def build_pdf() -> None:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer,
        Image as RLImage,
        Table,
        TableStyle,
        PageBreak,
    )

    arial = Path(r"C:\Windows\Fonts\arial.ttf")
    if not arial.is_file():
        print("PDF atlandı: C:\\Windows\\Fonts\\arial.ttf bulunamadı.", file=sys.stderr)
        return
    pdfmetrics.registerFont(TTFont("ArialTR", str(arial)))

    styles = getSampleStyleSheet()
    base = ParagraphStyle(
        "tr",
        parent=styles["Normal"],
        fontName="ArialTR",
        fontSize=10,
        leading=14,
        encoding="utf-8",
    )
    h0 = ParagraphStyle("h0", parent=base, fontSize=18, leading=22, spaceAfter=12, textColor=colors.HexColor("#1e3a5f"))
    h1 = ParagraphStyle("h1", parent=base, fontSize=14, leading=18, spaceBefore=14, spaceAfter=8, textColor=colors.HexColor("#0f172a"))
    h2 = ParagraphStyle("h2", parent=base, fontSize=11, leading=14, spaceBefore=10, spaceAfter=6, textColor=colors.HexColor("#334155"))

    story: list = []
    story.append(Paragraph("VORTEX Modeli — Proje Raporu", h0))
    story.append(
        Paragraph(
            "Bu PDF; tanıtım sitesinin kapsamı, teknik içerik, GitHub süreci ve "
            "referans görseli özetler. Oluşturma: Python (reportlab, python-docx).",
            base,
        )
    )
    story.append(Spacer(1, 0.4 * cm))

    story.append(Paragraph("Şekil 1. Orijinal VORTEX modeli görseli", h2))
    if IMAGE_PATH.is_file():
        from PIL import Image as PILImage

        im = PILImage.open(IMAGE_PATH)
        w, h = im.size
        max_w = 16 * cm
        scale = min(1.0, max_w / w)
        disp_w = w * scale
        disp_h = h * scale
        story.append(RLImage(str(IMAGE_PATH), width=disp_w, height=disp_h))
        story.append(
            Paragraph(
                "Kaynak: Proje başında paylaşılan referans infografik (WhatsApp görseli).",
                base,
            )
        )
    else:
        story.append(Paragraph("Görsel dosyası bulunamadı.", base))

    story.append(PageBreak())
    story.append(Paragraph("1. Özet", h1))
    story.append(
        Paragraph(
            "VORTEX yazılım geliştirme modeli; girdap metaforu ile döngüsel planlama, "
            "geliştirme, test, uygulama ve bakımı anlatan statik bir tanıtım sitesi "
            "olarak hayata geçirilmiştir.",
            base,
        )
    )

    story.append(Paragraph("2. Teknik yığın ve dosyalar", h1))
    story.append(Paragraph("HTML5, CSS3, vanilla JavaScript; harici çerçeve yok.", base))
    story.append(Paragraph("• index.html — yapı ve Türkçe içerik", base))
    story.append(Paragraph("• style.css — tema, animasyon, responsive", base))
    story.append(Paragraph("• script.js — kaydırma, gözlemci, menü", base))
    story.append(Paragraph("• README.md — kullanım ve model özeti", base))

    story.append(Paragraph("3. GitHub", h1))
    story.append(
        Paragraph(
            "Depo: https://github.com/emirankose/vortex — main dalına push; "
            "uzak README ile birleştirme ve çakışma giderimi yapılmıştır.",
            base,
        )
    )

    story.append(Paragraph("4. Site bölümleri özeti", h1))
    data = [
        ["Bölüm", "İçerik"],
        ["Hero", "Başlık, CTA, kısa tanım"],
        ["Nedir?", "Döngü ve metafor"],
        ["Aşamalar", "Beş cam kart"],
        ["Neden?", "Liste"],
        ["Metafor", "Spiral + etiketler"],
        ["Tablo", "Geleneksel vs VORTEX"],
        ["Sonuç", "Özet paragraf"],
    ]
    t = Table(data, colWidths=[4 * cm, 12 * cm])
    t.setStyle(
        TableStyle(
            [
                ("FONT", (0, 0), (-1, -1), "ArialTR", 9),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e2e8f0")),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    story.append(t)
    story.append(Spacer(1, 0.5 * cm))
    story.append(
        Paragraph(
            "Detaylı metin ve tablolar için Word sürümüne bakınız.",
            base,
        )
    )

    doc = SimpleDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        rightMargin=2 * cm,
        leftMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
        title="VORTEX Proje Raporu",
    )
    doc.build(story)
    print("PDF:", OUT_PDF)


def main() -> None:
    build_docx()
    build_pdf()


if __name__ == "__main__":
    main()
