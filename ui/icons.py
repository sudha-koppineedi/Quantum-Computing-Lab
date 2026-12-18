"""
Monochrome SVG line icons module for Quantum Computing Lab.
All icons are encoded as Base64 Data URIs to prevent raw SVG code from escaping into the UI.
Zero emojis used in the application.
"""

import base64


def svg_to_img(svg_str: str, width: int = 20, height: int = 20, alt: str = "icon") -> str:
    """Converts SVG string to Base64 <img> tag."""
    clean_svg = svg_str.strip()
    b64 = base64.b64encode(clean_svg.encode("utf-8")).decode("utf-8")
    return f'<img src="data:image/svg+xml;base64,{b64}" width="{width}" height="{height}" alt="{alt}" style="vertical-align: middle; display: inline-block;" />'


# 1. Quantum Lab Logo Icon
LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#687A45" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<circle cx="12" cy="12" r="2"/>
<ellipse cx="12" cy="12" rx="9" ry="4" transform="rotate(30 12 12)"/>
<ellipse cx="12" cy="12" rx="9" ry="4" transform="rotate(150 12 12)"/>
</svg>"""

# 2. Home Nav Icon
HOME_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#292B24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>
<polyline points="9 22 9 12 15 12 15 22"/>
</svg>"""

# 3. Superposition Icon
SUPERPOSITION_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#687A45" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<circle cx="12" cy="12" r="9"/>
<path d="M12 3v18"/>
<path d="M3 12h18"/>
<circle cx="12" cy="7" r="2" fill="#D97732" stroke="none"/>
<circle cx="12" cy="17" r="2" fill="#687A45" stroke="none"/>
</svg>"""

# 4. Entanglement Icon
ENTANGLEMENT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#687A45" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/>
<path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>
</svg>"""

# 5. Interference Icon
INTERFERENCE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#687A45" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M2 12c2.5-6 5-6 7.5 0s5 6 7.5 0 5-6 7.5 0"/>
</svg>"""

# 6. Measurement Icon
MEASUREMENT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#687A45" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M3 3v18h18"/>
<rect x="7" y="10" width="3" height="8" rx="1"/>
<rect x="14" y="6" width="3" height="12" rx="1"/>
</svg>"""

# 7. Qubit Icon
QUBIT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#687A45" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<circle cx="12" cy="12" r="8"/>
<line x1="12" y1="2" x2="12" y2="22" stroke-dasharray="2 2"/>
</svg>"""

# 8. Chevron Left Icon
CHEVRON_LEFT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#292B24" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
<polyline points="15 18 9 12 15 6"/>
</svg>"""

# 9. Chevron Right Icon
CHEVRON_RIGHT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#292B24" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
<polyline points="9 18 15 12 9 6"/>
</svg>"""

# 10. Reset Icon
RESET_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#292B24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M23 4v6h-6"/>
<path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/>
</svg>"""

# 11. Download Icon
DOWNLOAD_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#292B24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>
<polyline points="7 10 12 15 17 10"/>
<line x1="12" y1="15" x2="12" y2="3"/>
</svg>"""

# 12. History Icon
HISTORY_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#687A45" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<circle cx="12" cy="12" r="9"/>
<polyline points="12 6 12 12 16 14"/>
</svg>"""

# 13. Learn Nav Icon
LEARN_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#292B24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/>
<path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>
</svg>"""


# Pre-rendered Base64 <img> tags for UI inclusion
ICON_LOGO = svg_to_img(LOGO_SVG, 28, 28, "logo")
ICON_HOME = svg_to_img(HOME_SVG, 18, 18, "home")
ICON_SUPERPOSITION = svg_to_img(SUPERPOSITION_SVG, 22, 22, "superposition")
ICON_ENTANGLEMENT = svg_to_img(ENTANGLEMENT_SVG, 22, 22, "entanglement")
ICON_INTERFERENCE = svg_to_img(INTERFERENCE_SVG, 22, 22, "interference")
ICON_MEASUREMENT = svg_to_img(MEASUREMENT_SVG, 22, 22, "measurement")
ICON_QUBIT = svg_to_img(QUBIT_SVG, 22, 22, "qubit")
ICON_CHEVRON_LEFT = svg_to_img(CHEVRON_LEFT_SVG, 16, 16, "collapse")
ICON_CHEVRON_RIGHT = svg_to_img(CHEVRON_RIGHT_SVG, 16, 16, "expand")
ICON_RESET = svg_to_img(RESET_SVG, 16, 16, "reset")
ICON_DOWNLOAD = svg_to_img(DOWNLOAD_SVG, 16, 16, "download")
ICON_HISTORY = svg_to_img(HISTORY_SVG, 18, 18, "history")
ICON_LEARN = svg_to_img(LEARN_SVG, 18, 18, "learn")
