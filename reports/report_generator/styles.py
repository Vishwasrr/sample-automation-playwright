from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch

from .colors import *

styles = getSampleStyleSheet()

title = styles["Title"]
title.fontName = "Helvetica-Bold"
title.fontSize = 28
title.leading = 34
title.textColor = PRIMARY
title.alignment = TA_CENTER

heading = styles["Heading2"]
heading.fontName = "Helvetica-Bold"
heading.fontSize = 18
heading.textColor = PRIMARY

normal = styles["BodyText"]
normal.fontName = "Helvetica"
normal.fontSize = 11
normal.leading = 18
normal.textColor = TEXT

small = styles["BodyText"]
small.fontName = "Helvetica"
small.fontSize = 9
small.leading = 12
small.textColor = LIGHT_TEXT
