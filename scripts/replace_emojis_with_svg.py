import os
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

SVG_BRAND = '<svg class="svg-icon icon-brand" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line><polyline points="7 8 10 11 7 14"></polyline><line x1="13" y1="14" x2="17" y2="14"></line></svg>'
SVG_SEARCH = '<svg class="svg-icon icon-search" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>'
SVG_MENU = '<svg class="svg-icon icon-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>'

# Section Heading Icons
SVG_DEF = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg>'
SVG_WHY = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="6"></circle><circle cx="12" cy="12" r="2"></circle></svg>'
SVG_HOW = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>'
SVG_SYNTAX = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line></svg>'
SVG_BEGINNER = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"></path></svg>'
SVG_EXAMPLES = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><polyline points="16 18 22 12 16 6"></polyline><polyline points="8 6 2 12 8 18"></polyline></svg>'
SVG_EXPLANATION = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>'
SVG_OUTPUT = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line></svg>'
SVG_PITFALLS = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>'
SVG_RULES = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21.41 11.58l-9-9a2 2 0 0 0-2.83 0l-9 9a2 2 0 0 0 0 2.83l9 9a2 2 0 0 0 2.83 0l9-9a2 2 0 0 0 0-2.83z"></path><circle cx="12" cy="12" r="2"></circle></svg>'
SVG_LANG = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><line x1="2" y1="12" x2="22" y2="12"></line><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path></svg>'
SVG_QUESTION = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>'
SVG_ROCKET = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"></path><path d="M12 15l-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-3.05 11a22.35 22.35 0 0 1-3.95 2z"></path></svg>'
SVG_NAV = '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><polygon points="12 2 19 21 12 17 5 21 12 2"></polygon></svg>'

TECH_SVGS = {
    'c': '<svg class="svg-icon icon-tech icon-c" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 2L2 7v10l10 5 10-5V7L12 2z"></path><path d="M14.5 9a3.5 3.5 0 1 0 0 6"></path></svg>',
    'cpp': '<svg class="svg-icon icon-tech icon-cpp" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 2L2 7v10l10 5 10-5V7L12 2z"></path><path d="M10 9a3 3 0 1 0 0 6"></path><path d="M14 12h2m-1-1v2m3-1h2m-1-1v2"></path></svg>',
    'html': '<svg class="svg-icon icon-tech icon-html" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1.5 0h21l-1.91 21.563L11.97 24l-8.564-2.438L1.5 0zm7.031 9.75l-.232-2.625h10.428l.232-2.625H5.438l.696 7.875h8.929l-.366 4.125-2.727.75-2.728-.75-.174-1.875H6.442l.348 3.938 5.18 1.423 5.18-1.423.714-8.063H8.531z"></path></svg>',
    'css': '<svg class="svg-icon icon-tech icon-css" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1.5 0h21l-1.91 21.563L11.97 24l-8.564-2.438L1.5 0zm14.156 14.625l.482-5.438H5.66l.232 2.625h7.625l-.25 2.813-1.297.352-1.3-.352-.083-.938H7.957l.214 2.408 3.799 1.053 3.799-1.053.886-9.917H5.212L4.748 1.875h14.504l-.232 2.625H7.139l.232 2.625h11.758z"></path></svg>',
    'js': '<svg class="svg-icon icon-tech icon-js" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect width="24" height="24" rx="3" fill="#F7DF1E"/><path d="M12.75 18.375c.375.625.938.938 1.75.938.813 0 1.313-.375 1.313-1.063 0-.688-.438-.938-1.375-1.313l-.5-.25c-1.438-.563-2.313-1.313-2.313-2.75 0-1.688 1.313-2.875 3.313-2.875 1.313 0 2.375.438 3.063 1.563l-1.375.875c-.375-.625-.875-.875-1.625-.875-.75 0-1.188.375-1.188.875 0 .563.375.813 1.25 1.188l.5.25c1.625.688 2.5 1.375 2.5 2.875 0 1.813-1.438 3.063-3.625 3.063-1.688 0-2.813-.688-3.5-1.938l1.438-.875zM6 18.25c.313.5.75.813 1.375.813.625 0 1.063-.25 1.063-1.25V11.25h1.875v6.563c0 2.063-1.188 3.063-2.938 3.063-1.375 0-2.313-.625-2.813-1.813L6 18.25z" fill="#000"/></svg>',
    'python': '<svg class="svg-icon icon-tech icon-python" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M11.91 0c-5.74 0-5.38 2.49-5.38 2.49v2.58h5.48v.83H4.37S0 5.43 0 11.23c0 5.8 3.8 5.6 3.8 5.6h2.27v-3.21s-.12-3.84 3.77-3.84h6.47s3.65.06 3.65-3.53V2.49S20.32 0 11.91 0zm-2.9 1.57a1.04 1.04 0 1 1 0 2.08 1.04 1.04 0 0 1 0-2.08zm3.08 22.43c5.74 0 5.38-2.49 5.38-2.49v-2.58h-5.48v-.83h7.64s4.37.47 4.37-5.33c0-5.8-3.8-5.6-3.8-5.6h-2.27v3.21s.12 3.84-3.77 3.84H7.71s-3.65-.06-3.65 3.53v3.78s-.36 2.49 8.05 2.49zm2.9-1.57a1.04 1.04 0 1 1 0-2.08 1.04 1.04 0 0 1 0 2.08z"></path></svg>',
    'java': '<svg class="svg-icon icon-tech icon-java" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8.851 18.56s-.917.534.653.714c1.902.218 2.874.187 4.969-.211 0 0 .552.346 1.321.646-4.699 2.013-10.633-.118-6.943-1.149M8.276 15.933s-1.028.761.542.924c2.032.209 3.636.227 6.413-.308 0 0 .384.389.987.602-5.679 1.661-12.007.13-7.942-1.218"/><path d="M13.116 11.475c1.158 1.333-.304 2.533-.304 2.533s2.939-1.518 1.589-3.418c-1.261-1.772-2.228-2.652 3.007-5.688 0-.001-8.216 2.051-4.292 6.573"/><path d="M19.33 20.504s.679.559-.747.991c-2.712.822-11.288 1.069-13.669.033-.856-.373.75-.89 1.254-.998.527-.114.828-.093.828-.093-.953-.671-6.156 1.317-2.643 1.887 9.58 1.553 17.462-.7 14.977-1.82M9.292 13.21s-4.362 1.036-1.544 1.412c1.189.159 3.561.123 5.77-.062 1.806-.152 3.618-.477 3.618-.477s-.637.272-1.098.587c-4.429 1.165-12.986.623-10.522-.568 2.082-1.006 3.776-.892 3.776-.892M17.116 17.584c4.503-2.34 2.421-4.589.968-4.285-.355.074-.515.138-.515.138s.132-.207.385-.297c2.875-1.011 5.086 2.981-.928 4.562 0-.001.07-.062.09-.118M14.401 0s2.494 2.494-2.365 6.33c-3.896 3.077-.888 4.832-.001 6.836-2.274-2.053-3.943-3.858-2.824-5.539 1.644-2.469 6.197-3.665 5.19-7.627"/><path d="M9.734 23.924c4.322.277 10.959-.153 11.116-2.198 0 0-.302.775-3.572 1.391-3.688.694-8.239.613-10.937.168 0-.001.553.457 3.393.639"/></svg>',
    'sql': '<svg class="svg-icon icon-tech icon-sql" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><ellipse cx="12" cy="5" rx="9" ry="3"></ellipse><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"></path><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path></svg>',
    'git-and-github': '<svg class="svg-icon icon-tech icon-git" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.546 10.93L13.067.452c-.604-.603-1.582-.603-2.188 0L8.708 2.627l2.76 2.76c.645-.215 1.379-.07 1.889.441.516.515.661 1.258.438 1.9l2.658 2.66c.645-.223 1.387-.078 1.9.435.721.72.721 1.884 0 2.604-.719.719-1.881.719-2.6 0-.539-.541-.674-1.337-.404-1.996L12.86 8.955v6.525c.176.086.342.203.488.348.713.721.713 1.883 0 2.6-.719.721-1.889.721-2.609 0-.719-.719-.719-1.879 0-2.598.182-.18.387-.316.605-.406V8.835c-.218-.09-.423-.226-.605-.406-.521-.521-.662-1.268-.426-1.916L7.52 3.816.452 10.884c-.604.604-.604 1.582 0 2.188l10.48 10.478c.604.604 1.582.604 2.186 0l10.428-10.428c.604-.603.604-1.581 0-2.192z"></path></svg>'
}

def clean_html_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
    except Exception:
        return False

    orig = content

    # 1. Header elements
    content = re.sub(r'<span\s+class=["\']brand-logo["\']>(?:&#128187;|💻|&#x1F4BB;)</span>', f'<span class="brand-logo">{SVG_BRAND}</span>', content, flags=re.IGNORECASE)
    content = re.sub(r'<span\s+class=["\']hamburger-icon["\']>(?:&#9776;|☰)</span>', f'<span class="hamburger-icon">{SVG_MENU}</span>', content, flags=re.IGNORECASE)
    content = re.sub(r'<span\s+class=["\']search-icon["\']>(?:&#128269;|🔍|&#x1F50D;)</span>', f'<span class="search-icon">{SVG_SEARCH}</span>', content, flags=re.IGNORECASE)

    # 2. Technology badge icons in .nav-icon or .card-icon
    content = re.sub(r'<span\s+class=["\'](?:nav-icon|card-icon)["\']>(?:&#9881;|⚙️)</span>', f'<span class="nav-icon">{TECH_SVGS["c"]}</span>', content)
    content = re.sub(r'<span\s+class=["\'](?:nav-icon|card-icon)["\']>(?:&#128640;|🚀)</span>', f'<span class="nav-icon">{TECH_SVGS["cpp"]}</span>', content)
    content = re.sub(r'<span\s+class=["\'](?:nav-icon|card-icon)["\']>(?:&#127760;|🌐)</span>', f'<span class="nav-icon">{TECH_SVGS["html"]}</span>', content)
    content = re.sub(r'<span\s+class=["\'](?:nav-icon|card-icon)["\']>(?:&#127912;|🎨)</span>', f'<span class="nav-icon">{TECH_SVGS["css"]}</span>', content)
    content = re.sub(r'<span\s+class=["\'](?:nav-icon|card-icon)["\']>(?:&#9889;|⚡)</span>', f'<span class="nav-icon">{TECH_SVGS["js"]}</span>', content)
    content = re.sub(r'<span\s+class=["\'](?:nav-icon|card-icon)["\']>(?:&#128013;|🐍)</span>', f'<span class="nav-icon">{TECH_SVGS["python"]}</span>', content)
    content = re.sub(r'<span\s+class=["\'](?:nav-icon|card-icon)["\']>(?:&#9749;|☕)</span>', f'<span class="nav-icon">{TECH_SVGS["java"]}</span>', content)
    content = re.sub(r'<span\s+class=["\'](?:nav-icon|card-icon)["\']>(?:&#128452;|🗄️)</span>', f'<span class="nav-icon">{TECH_SVGS["sql"]}</span>', content)
    content = re.sub(r'<span\s+class=["\'](?:nav-icon|card-icon)["\']>(?:&#128368;|🐙|🔀)</span>', f'<span class="nav-icon">{TECH_SVGS["git-and-github"]}</span>', content)

    # Tech pills and tags
    content = re.sub(r'<span\s+class=["\'](?:tech-pill|tech-tag)["\']>\s*(?:&#9881;|⚙️)\s*', f'<span class="tech-pill">{TECH_SVGS["c"]} ', content)
    content = re.sub(r'<span\s+class=["\'](?:tech-pill|tech-tag)["\']>\s*(?:&#128640;|🚀)\s*', f'<span class="tech-pill">{TECH_SVGS["cpp"]} ', content)
    content = re.sub(r'<span\s+class=["\'](?:tech-pill|tech-tag)["\']>\s*(?:&#127760;|🌐)\s*', f'<span class="tech-pill">{TECH_SVGS["html"]} ', content)
    content = re.sub(r'<span\s+class=["\'](?:tech-pill|tech-tag)["\']>\s*(?:&#127912;|🎨)\s*', f'<span class="tech-pill">{TECH_SVGS["css"]} ', content)
    content = re.sub(r'<span\s+class=["\'](?:tech-pill|tech-tag)["\']>\s*(?:&#9889;|⚡)\s*', f'<span class="tech-pill">{TECH_SVGS["js"]} ', content)
    content = re.sub(r'<span\s+class=["\'](?:tech-pill|tech-tag)["\']>\s*(?:&#128013;|🐍)\s*', f'<span class="tech-pill">{TECH_SVGS["python"]} ', content)
    content = re.sub(r'<span\s+class=["\'](?:tech-pill|tech-tag)["\']>\s*(?:&#9749;|☕)\s*', f'<span class="tech-pill">{TECH_SVGS["java"]} ', content)
    content = re.sub(r'<span\s+class=["\'](?:tech-pill|tech-tag)["\']>\s*(?:&#128452;|🗄️)\s*', f'<span class="tech-pill">{TECH_SVGS["sql"]} ', content)
    content = re.sub(r'<span\s+class=["\'](?:tech-pill|tech-tag)["\']>\s*(?:&#128368;|🐙|🔀)\s*', f'<span class="tech-pill">{TECH_SVGS["git-and-github"]} ', content)

    # 3. Headings <h1> - <h6> Emojis
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:📖|&#x1F4D6;|&#128214;)\s*', rf'<h\1\2>{SVG_DEF} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:🎯|&#x1F3AF;|&#127919;)\s*', rf'<h\1\2>{SVG_WHY} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:⚙️|⚙|&#x2699;)\s*', rf'<h\1\2>{SVG_HOW} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:📝|&#x1F4DD;|&#128221;)\s*', rf'<h\1\2>{SVG_SYNTAX} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:🔀|&#x1F500;|&#128000;)\s*', rf'<h\1\2>{SVG_SYNTAX} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:🌱|&#x1F331;|&#127809;)\s*', rf'<h\1\2>{SVG_BEGINNER} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:🌼|&#x1F33C;|&#127804;)\s*', rf'<h\1\2>{SVG_EXAMPLES} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:🌲|&#x1F332;|&#127794;)\s*', rf'<h\1\2>{SVG_EXAMPLES} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:🔍|&#x1F50D;|&#128269;)\s*', rf'<h\1\2>{SVG_EXPLANATION} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:💻|&#x1F4BB;|&#128187;)\s*', rf'<h\1\2>{SVG_OUTPUT} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:⚠️|&#x26A0;)\s*', rf'<h\1\2>{SVG_PITFALLS} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:📌|&#x1F420;|&#128204;)\s*', rf'<h\1\2>{SVG_RULES} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:🌐|&#x1F310;|&#127760;)\s*', rf'<h\1\2>{SVG_LANG} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:❓|&#x2753;)\s*', rf'<h\1\2>{SVG_QUESTION} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:🚀|&#x1F680;|&#128640;)\s*', rf'<h\1\2>{SVG_ROCKET} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:🧭|&#x1F9ED;)\s*', rf'<h\1\2>{SVG_NAV} ', content)
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:📚|&#x1F4DA;|&#128218;)\s*', rf'<h\1\2>{SVG_DEF} ', content)

    # 4. Meta topic tags & summaries
    content = re.sub(r'<meta\s+name=["\']topic["\']\s+content=["\']\s*(?:🚀|🔀|🌐|⚙️|🎨|⚡|🐍|☕|🗄️|🔍)\s*', '<meta name="topic" content="', content, flags=re.IGNORECASE)
    content = re.sub(r'<summary>\s*(?:🔍|📌|⚠️|🌐)\s*', f'<summary>{SVG_EXPLANATION} ', content)

    # 5. Difficulty Badges & inline callouts
    content = re.sub(r'🟢\s*', '<span class="badge-dot badge-beginner">●</span> ', content)
    content = re.sub(r'🟡\s*', '<span class="badge-dot badge-intermediate">●</span> ', content)
    content = re.sub(r'🔴\s*', '<span class="badge-dot badge-advanced">●</span> ', content)

    # 6. Callout inline emojis
    content = re.sub(r'⚠️\s*', f'{SVG_PITFALLS} ', content)
    content = re.sub(r'📌\s*', f'{SVG_RULES} ', content)
    content = re.sub(r'🌐\s*', f'{SVG_LANG} ', content)
    content = re.sub(r'🚀\s*', f'{SVG_ROCKET} ', content)

    # 7. Additional page emojis
    content = re.sub(r'📢\s*', '', content)
    content = re.sub(r'🤝\s*', '', content)
    content = re.sub(r'👥\s*', '', content)
    content = re.sub(r'🌟\s*', '', content)
    content = re.sub(r'👨‍💻\s*', '', content)
    content = re.sub(r'⭐\s*', '', content)
    content = re.sub(r'💼\s*', '', content)
    content = re.sub(r'💬\s*', '', content)
    content = re.sub(r'✈️\s*', '', content)
    content = re.sub(r'👉\s*', '', content)
    content = re.sub(r'✨\s*', '', content)

    if content != orig:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def clean_js_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
    except Exception:
        return False

    orig = content
    content = re.sub(r'&#128187;', SVG_BRAND, content)
    content = re.sub(r'&#128269;', SVG_SEARCH, content)
    content = re.sub(r'&#9776;', SVG_MENU, content)

    if content != orig:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    total_processed = 0
    total_cleaned = 0

    for root, dirs, files in os.walk(ROOT_DIR):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['node_modules', '_components']]
        for file in files:
            full_p = os.path.join(root, file)
            if file.endswith('.html') and not file.startswith('.'):
                total_processed += 1
                if clean_html_file(full_p):
                    total_cleaned += 1
            elif file.endswith('.js') and not file.startswith('.'):
                clean_js_file(full_p)

    print(f"SVG Emoji Replacer Complete! Processed: {total_processed} HTML files. Updated: {total_cleaned} HTML files.")

if __name__ == '__main__':
    main()
