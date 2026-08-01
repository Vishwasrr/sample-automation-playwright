from datetime import datetime

from reportlab.platypus import Paragraph, Spacer

from .styles import title, normal


def cover_page(story, config):
    story.append(Spacer(1, 0.5 * config["inch"]))

    story.append(
        Paragraph(config["company_name"], title)
    )

    story.append(Spacer(1, 0.2 * config["inch"]))

    story.append(
        Paragraph("Automation Test Report", title)
    )

    story.append(Spacer(1, 0.5 * config["inch"]))

    story.append(
        Paragraph(f"<b>Project:</b> {config['project_name']}", normal)
    )

    story.append(
        Paragraph(f"<b>Environment:</b> {config['environment']}", normal)
    )

    story.append(
        Paragraph(f"<b>Browser:</b> {config['browser']}", normal)
    )

    story.append(
        Paragraph(
            f"<b>Generated:</b> {datetime.now():%d %B %Y %I:%M %p}",
            normal,
        )
    )
