import os
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

COURSES = ['C', 'CPP', 'HTML', 'CSS', 'JS', 'Java', 'Python', 'SQL', 'Git-and-GitHub']

def clean_html_file(html_path):
    with open(html_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    rel_path = os.path.relpath(html_path, ROOT_DIR).replace('\\', '/')
    parts = rel_path.split('/')
    course_key = parts[0]

    original_lines = len(content.splitlines())
    new_content = content

    # 1. Clean <aside class="sidebar"...>...</aside> or <aside id="sidebar"...>...</aside>
    # Find data-course attribute if present
    data_course_match = re.search(r'data-course=["\']([^"\']+)["\']', new_content, re.IGNORECASE)
    data_course = data_course_match.group(1) if data_course_match else course_key

    clean_sidebar_tag = f'<aside class="sidebar" id="sidebar" data-course="{data_course}"></aside>'

    # Regex to match full <aside...sidebar...>...</aside> or <div...id="sidebar"...>...</div>
    new_content = re.sub(
        r'<aside[^>]*class=["\'][^"\']*sidebar[^"\']*["\'][^>]*>.*?</aside>',
        clean_sidebar_tag,
        new_content,
        flags=re.IGNORECASE | re.DOTALL
    )
    new_content = re.sub(
        r'<aside[^>]*id=["\']sidebar["\'][^>]*>.*?</aside>',
        clean_sidebar_tag,
        new_content,
        flags=re.IGNORECASE | re.DOTALL
    )
    new_content = re.sub(
        r'<div[^>]*id=["\']sidebar["\'][^>]*>.*?</div>',
        clean_sidebar_tag,
        new_content,
        flags=re.IGNORECASE | re.DOTALL
    )

    # 2. Clean Breadcrumb Divs
    clean_breadcrumb_tag = '<nav class="breadcrumb-nav" id="breadcrumb-container"></nav>'

    new_content = re.sub(
        r'<(div|nav)[^>]*class=["\'](?:breadcrumb|breadcrumb-nav)["\'][^>]*>.*?</\1>',
        clean_breadcrumb_tag,
        new_content,
        flags=re.IGNORECASE | re.DOTALL
    )
    new_content = re.sub(
        r'<(div|nav)[^>]*id=["\']breadcrumb-container["\'][^>]*>.*?</\1>',
        clean_breadcrumb_tag,
        new_content,
        flags=re.IGNORECASE | re.DOTALL
    )

    new_lines = len(new_content.splitlines())
    lines_removed = original_lines - new_lines

    if new_content != content:
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True, lines_removed

    return False, 0

def main():
    print("=== STARTING REPOSITORY-WIDE HTML SIDEBAR & BREADCRUMB CLEANER ===")
    total_files = 0
    cleaned_files = 0
    total_lines_removed = 0

    for c in COURSES:
        c_path = os.path.join(ROOT_DIR, c)
        if not os.path.exists(c_path): continue

        for root, dirs, files in os.walk(c_path):
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['assets', 'node_modules', '_components', 'components']]
            for file in files:
                if file.endswith('.html') and not file.startswith('.'):
                    total_files += 1
                    full_p = os.path.join(root, file)
                    cleaned, removed = clean_html_file(full_p)
                    if cleaned:
                        cleaned_files += 1
                        total_lines_removed += removed

    print("Cleaner Run Complete!")
    print(f"Total HTML files processed: {total_files}")
    print(f"Total HTML files cleaned: {cleaned_files}")
    print(f"Total lines of duplicate HTML code removed: ~{total_lines_removed} lines!")

if __name__ == '__main__':
    main()
