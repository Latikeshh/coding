import os
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

SVG_BRAND = '<svg class="svg-icon icon-brand" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line><polyline points="7 8 10 11 7 14"></polyline><line x1="13" y1="14" x2="17" y2="14"></line></svg>'
SVG_SEARCH = '<svg class="svg-icon icon-search" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>'
SVG_MENU = '<svg class="svg-icon icon-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>'

TECH_SVGS = {
    'c': '<svg class="svg-icon icon-tech icon-c" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 2L2 7v10l10 5 10-5V7L12 2z"></path><path d="M14.5 9a3.5 3.5 0 1 0 0 6"></path></svg>',
    'cpp': '<svg class="svg-icon icon-tech icon-cpp" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 2L2 7v10l10 5 10-5V7L12 2z"></path><path d="M10 9a3 3 0 1 0 0 6"></path><path d="M14 12h2m-1-1v2m3-1h2m-1-1v2"></path></svg>',
    'html': '<svg class="svg-icon icon-tech icon-html" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1.5 0h21l-1.91 21.563L11.97 24l-8.564-2.438L1.5 0zm7.031 9.75l-.232-2.625h10.428l.232-2.625H5.438l.696 7.875h8.929l-.366 4.125-2.727.75-2.728-.75-.174-1.875H6.442l.348 3.938 5.18 1.423 5.18-1.423.714-8.063H8.531z"></path></svg>',
    'css': '<svg class="svg-icon icon-tech icon-css" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1.5 0h21l-1.91 21.563L11.97 24l-8.564-2.438L1.5 0zm14.156 14.625l.482-5.438H5.66l.232 2.625h7.625l-.25 2.813-1.297.352-1.3-.352-.083-.938H7.957l.214 2.408 3.799 1.053 3.799-1.053.886-9.917H5.212L4.748 1.875h14.504l-.232 2.625H7.139l.232 2.625h11.758z"></path></svg>',
    'js': '<svg class="svg-icon icon-tech icon-js" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect width="24" height="24" rx="3" fill="#F7DF1E"/><path d="M12.75 18.375c.375.625.938.938 1.75.938.813 0 1.313-.375 1.313-1.063 0-.688-.438-.938-1.375-1.313l-.5-.25c-1.438-.563-2.313-1.313-2.313-2.75 0-1.688 1.313-2.875 3.313-2.875 1.313 0 2.375.438 3.063 1.563l-1.375.875c-.375-.625-.875-.875-1.625-.875-.75 0-1.188.375-1.188.875 0 .563.375.813 1.25 1.188l.5.25c1.625.688 2.5 1.375 2.5 2.875 0 1.813-1.438 3.063-3.625 3.063-1.688 0-2.813-.688-3.5-1.938l1.438-.875zM6 18.25c.313.5.75.813 1.375.813.625 0 1.063-.25 1.063-1.25V11.25h1.875v6.563c0 2.063-1.188 3.063-2.938 3.063-1.375 0-2.313-.625-2.813-1.813L6 18.25z" fill="#000"/></svg>',
    'python': '<svg class="svg-icon icon-tech icon-python" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M11.91 0c-5.74 0-5.38 2.49-5.38 2.49v2.58h5.48v.83H4.37S0 5.43 0 11.23c0 5.8 3.8 5.6 3.8 5.6h2.27v-3.21s-.12-3.84 3.77-3.84h6.47s3.65.06 3.65-3.53V2.49S20.32 0 11.91 0zm-2.9 1.57a1.04 1.04 0 1 1 0 2.08 1.04 1.04 0 0 1 0-2.08zm3.08 22.43c5.74 0 5.38-2.49 5.38-2.49v-2.58h-5.48v-.83h7.64s4.37.47 4.37-5.33c0-5.8-3.8-5.6-3.8-5.6h-2.27v3.21s.12 3.84-3.77 3.84H7.71s-3.65-.06-3.65 3.53v3.78s-.36 2.49 8.05 2.49zm2.9-1.57a1.04 1.04 0 1 1 0-2.08 1.04 1.04 0 0 1 0 2.08z"></path></svg>',
    'java': '<svg class="svg-icon icon-tech icon-java" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8.851 18.56s-.917.211-1.874.211c-2.208 0-2.208-1.282-2.208-1.282 0-1.888 2.809-2.128 2.809-2.128 1.139-.08 1.838.241 1.838.241l-.565 2.958zm4.721 3.518c-3.153 0-5.617-.674-5.617-1.506 0-.832 2.464-1.506 5.617-1.506 3.152 0 5.616.674 5.616 1.506 0 .832-2.464 1.506-5.616 1.506zm3.32-8.328s-1.865.733-4.522.733c-3.329 0-4.102-.958-4.102-.958 0-1.745 3.424-2.274 3.424-2.274 1.849-.241 3.125.161 3.125.161l-2.075 2.338zm-1.127-6.223s-1.396.182-2.616.182c-2.63 0-2.858-.69-2.858-.69 0-1.309 2.502-1.309 2.502-1.309 1.488 0 2.972.817 2.972.817zm2.493-2.176S16.03 4.19 13.918 4.19c-3.626 0-3.953-1.122-3.953-1.122 0-1.716 3.486-1.716 3.486-1.716 2.062 0 4.807 3.999 4.807 3.999z"></path></svg>',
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

    # 1. Replace brand logo emoji/entity inside .brand-logo
    content = re.sub(
        r'<span\s+class=["\']brand-logo["\']>(?:&#128187;|💻|&#x1F4BB;)</span>',
        f'<span class="brand-logo">{SVG_BRAND}</span>',
        content,
        flags=re.IGNORECASE
    )

    # 2. Replace hamburger icon emoji/entity inside .hamburger-icon
    content = re.sub(
        r'<span\s+class=["\']hamburger-icon["\']>(?:&#9776;|☰)</span>',
        f'<span class="hamburger-icon">{SVG_MENU}</span>',
        content,
        flags=re.IGNORECASE
    )

    # 3. Replace search icon emoji/entity inside .search-icon
    content = re.sub(
        r'<span\s+class=["\']search-icon["\']>(?:&#128269;|🔍|&#x1F50D;)</span>',
        f'<span class="search-icon">{SVG_SEARCH}</span>',
        content,
        flags=re.IGNORECASE
    )

    # 4. Replace .nav-icon technology emoji/entities
    # C
    content = re.sub(r'<span\s+class=["\']nav-icon["\']>(?:&#9881;|⚙️)</span>', f'<span class="nav-icon">{TECH_SVGS["c"]}</span>', content)
    # CPP
    content = re.sub(r'<span\s+class=["\']nav-icon["\']>(?:&#128640;|🚀)</span>', f'<span class="nav-icon">{TECH_SVGS["cpp"]}</span>', content)
    # HTML
    content = re.sub(r'<span\s+class=["\']nav-icon["\']>(?:&#127760;|🌐)</span>', f'<span class="nav-icon">{TECH_SVGS["html"]}</span>', content)
    # CSS
    content = re.sub(r'<span\s+class=["\']nav-icon["\']>(?:&#127912;|🎨)</span>', f'<span class="nav-icon">{TECH_SVGS["css"]}</span>', content)
    # JS
    content = re.sub(r'<span\s+class=["\']nav-icon["\']>(?:&#9889;|⚡)</span>', f'<span class="nav-icon">{TECH_SVGS["js"]}</span>', content)
    # Python
    content = re.sub(r'<span\s+class=["\']nav-icon["\']>(?:&#128013;|🐍)</span>', f'<span class="nav-icon">{TECH_SVGS["python"]}</span>', content)
    # Java
    content = re.sub(r'<span\s+class=["\']nav-icon["\']>(?:&#9749;|☕)</span>', f'<span class="nav-icon">{TECH_SVGS["java"]}</span>', content)
    # SQL
    content = re.sub(r'<span\s+class=["\']nav-icon["\']>(?:&#128452;|🗄️)</span>', f'<span class="nav-icon">{TECH_SVGS["sql"]}</span>', content)
    # Git
    content = re.sub(r'<span\s+class=["\']nav-icon["\']>(?:&#128368;|🐙|🔀)</span>', f'<span class="nav-icon">{TECH_SVGS["git-and-github"]}</span>', content)

    if content != orig:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    return False

def main():
    total_processed = 0
    total_cleaned = 0

    for root, dirs, files in os.walk(ROOT_DIR):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['assets', 'node_modules', '_components']]
        for file in files:
            if file.endswith('.html') and not file.startswith('.'):
                total_processed += 1
                full_p = os.path.join(root, file)
                if clean_html_file(full_p):
                    total_cleaned += 1

    print(f"SVG Emoji Replacer Complete! Processed: {total_processed} HTML files. Updated: {total_cleaned} HTML files.")

if __name__ == '__main__':
    main()
