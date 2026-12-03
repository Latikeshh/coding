import os
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def clean_html_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
    except Exception:
        return False

    orig = content

    # 1. Clean Mobile Header inline SVGs to data-icon placeholders
    content = re.sub(r'<span\s+class=["\']brand-logo["\']>\s*<svg[^>]*>.*?</svg>\s*</span>', '<span class="brand-logo" data-icon="brand"></span>', content, flags=re.IGNORECASE | re.DOTALL)
    content = re.sub(r'<span\s+class=["\']hamburger-icon["\']>\s*<svg[^>]*>.*?</svg>\s*</span>', '<span class="hamburger-icon" data-icon="menu"></span>', content, flags=re.IGNORECASE | re.DOTALL)
    content = re.sub(r'<span\s+class=["\']search-icon["\']>\s*<svg[^>]*>.*?</svg>\s*</span>', '<span class="search-icon" data-icon="search"></span>', content, flags=re.IGNORECASE | re.DOTALL)

    # 2. Strip hardcoded inline section SVGs from headings <h1>-<h6> and <summary>
    content = re.sub(r'<h([1-6])([^>]*)>\s*<svg\s+class=["\']svg-icon icon-section["\'][^>]*>.*?</svg>\s*', r'<h\1\2>', content, flags=re.IGNORECASE | re.DOTALL)
    content = re.sub(r'<summary>\s*<svg\s+class=["\']svg-icon icon-section["\'][^>]*>.*?</svg>\s*', '<summary>', content, flags=re.IGNORECASE | re.DOTALL)

    # 3. Strip raw heading emojis if any remain
    content = re.sub(r'<h([1-6])([^>]*)>\s*(?:📖|🎯|⚙️|⚙|📝|🔀|🌱|🌼|🌲|🔍|💻|⚠️|📌|🌐|❓|🚀|🧭|📚|&#x1F4D6;|&#128214;)\s*', r'<h\1\2>', content, flags=re.IGNORECASE)

    # 4. Clean Difficulty Badges
    content = re.sub(r'🟢\s*', '<span class="badge-dot badge-beginner">●</span> ', content)
    content = re.sub(r'🟡\s*', '<span class="badge-dot badge-intermediate">●</span> ', content)
    content = re.sub(r'🔴\s*', '<span class="badge-dot badge-advanced">●</span> ', content)

    # 5. Clean meta topic tags
    content = re.sub(r'<meta\s+name=["\']topic["\']\s+content=["\']\s*(?:🚀|🔀|🌐|⚙️|🎨|⚡|🐍|☕|🗄️|🔍)\s*', '<meta name="topic" content="', content, flags=re.IGNORECASE)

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

    print(f"HTML SVG Cleaner Complete! Processed: {total_processed} HTML files. Updated: {total_cleaned} HTML files.")

if __name__ == '__main__':
    main()
