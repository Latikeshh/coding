import os
import glob
import re
import json

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

COURSES = {
    "CSS": { "title": "CSS3 Curriculum", "badge": "32 Modules" },
    "C": { "title": "C Language", "badge": "24 Modules" },
    "CPP": { "title": "C++ Curriculum", "badge": "23 Modules" },
    "HTML": { "title": "HTML5 Curriculum", "badge": "32 Modules" },
    "JS": { "title": "JavaScript Curriculum", "badge": "25 Modules" },
    "Python": { "title": "Python 3 Curriculum", "badge": "40 Modules" },
    "Java": { "title": "Java SE Curriculum", "badge": "24 Modules" },
    "SQL": { "title": "SQL Database Curriculum", "badge": "30 Modules" },
    "Git-and-GitHub": { "title": "Git & GitHub Curriculum", "badge": "30 Modules" }
}

def natural_sort_key(s):
    return [int(text) if text.isdigit() else text.lower() for text in re.split(r'(\d+)', s)]

def format_title(filename):
    name = filename.replace('.html', '')
    name = name.replace('-', ' ')
    match = re.match(r'^(\d+)\s+(.*)$', name)
    if match:
        num = match.group(1)
        rest = match.group(2)
        words = [w.capitalize() for w in rest.split(' ')]
        return f"{num}. {' '.join(words)}"
    words = [w.capitalize() for w in name.split(' ')]
    return ' '.join(words)

def validate_components():
    comp_dir = os.path.join(ROOT_DIR, "_components")
    navbar_comp = os.path.join(comp_dir, "navbar.html")
    sidebar_comp = os.path.join(comp_dir, "sidebar.html")
    breadcrumb_comp = os.path.join(comp_dir, "breadcrumbs.html")
    if not (os.path.exists(navbar_comp) and os.path.exists(sidebar_comp) and os.path.exists(breadcrumb_comp)):
        print("Warning: HTML Component files missing in _components/ directory.")
    else:
        print("Verified HTML Component Templates: navbar.html, sidebar.html & breadcrumbs.html in _components/ [OK]")

def scan_course_directory(course_dir):
    course_path = os.path.join(ROOT_DIR, course_dir)
    if not os.path.exists(course_path):
        return []

    lessons = []

    # 1. Check overview page
    if os.path.exists(os.path.join(course_path, "index.html")):
        lessons.append({ "title": "Curriculum Overview", "href": "index.html" })

    # List all items in course_path
    items = os.listdir(course_path)
    sorted_items = sorted(items, key=natural_sort_key)

    for item in sorted_items:
        item_path = os.path.join(course_path, item)

        # Ignore hidden files, assets, special files
        if item.startswith('.') or item in ['index.html', '00-README.html', 'assets', 'node_modules']:
            continue

        if os.path.isfile(item_path) and item.endswith('.html'):
            # Standalone lesson file
            lessons.append({
                "title": format_title(item),
                "href": item
            })
        elif os.path.isdir(item_path):
            # Module folder
            sub_files = os.listdir(item_path)
            sorted_sub = sorted(sub_files, key=natural_sort_key)
            sub_items = []

            for sub in sorted_sub:
                if sub.startswith('.') or sub == 'index.html' or not sub.endswith('.html'):
                    continue
                sub_items.append({
                    "title": format_title(sub),
                    "href": f"{item}/{sub}"
                })

            module_node = {
                "title": format_title(item),
                "href": f"{item}/index.html" if os.path.exists(os.path.join(item_path, "index.html")) else (sub_items[0]["href"] if sub_items else "#")
            }
            if sub_items:
                module_node["subItems"] = sub_items

            lessons.append(module_node)

    return lessons

def extract_page_metadata(html_path, course_dir):
    try:
        with open(html_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
    except Exception:
        content = ""

    # 1. Title
    title = ""
    h1_match = re.search(r'<h1[^>]*>(.*?)</h1>', content, re.IGNORECASE | re.DOTALL)
    if h1_match:
        title = re.sub(r'<[^>]+>', '', h1_match.group(1)).strip()

    if not title:
        title_match = re.search(r'<title[^>]*>(.*?)</title>', content, re.IGNORECASE | re.DOTALL)
        if title_match:
            title = re.sub(r'<[^>]+>', '', title_match.group(1)).strip()

    if not title:
        title = format_title(os.path.basename(html_path))

    # Clean multi-line title or extra whitespace
    title = re.sub(r'\s+', ' ', title)

    # 2. Extract Meta Topic & Keywords
    topic = ""
    topic_match = re.search(r'<meta\s+name=["\']topic["\']\s+content=["\']([^"\']+)["\']', content, re.IGNORECASE)
    if topic_match:
        topic = topic_match.group(1).strip()

    keywords = ""
    keywords_match = re.search(r'<meta\s+name=["\']keywords["\']\s+content=["\']([^"\']+)["\']', content, re.IGNORECASE)
    if keywords_match:
        keywords = keywords_match.group(1).strip()

    # 3. Text Snippet
    # Strip script/style tags first
    clean_content = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', content, flags=re.IGNORECASE | re.DOTALL)
    # Strip all HTML tags
    text = re.sub(r'<[^>]+>', ' ', clean_content)
    # Unescape whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    snippet = text[:280] if len(text) > 280 else text
    if len(text) > 280:
        snippet += "..."

    rel_url = os.path.relpath(html_path, ROOT_DIR).replace('\\', '/')

    entry = {
        "title": f"{title} - {COURSES[course_dir]['title']}",
        "course": COURSES[course_dir]['title'],
        "course_id": course_dir,
        "file": os.path.basename(html_path),
        "url": rel_url,
        "snippet": snippet
    }

    if topic:
        entry["topic"] = topic
    if keywords:
        entry["keywords"] = keywords

    return entry

def scan_all_search_entries():
    search_entries = []
    for course_dir, meta in COURSES.items():
        course_path = os.path.join(ROOT_DIR, course_dir)
        if not os.path.exists(course_path):
            continue

        for root, dirs, files in os.walk(course_path):
            # Ignore hidden dirs or assets
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['assets', 'node_modules']]
            for file in files:
                if file.endswith('.html') and not file.startswith('.') and file != '00-README.html':
                    full_path = os.path.join(root, file)
                    entry = extract_page_metadata(full_path, course_dir)
                    search_entries.append(entry)

    # Natural sort search entries by URL
    search_entries.sort(key=lambda x: natural_sort_key(x["url"]))
    return search_entries

def generate_sidebar_data_js():
    validate_components()
    data_out = {}
    sidebar_dir = os.path.join(ROOT_DIR, "assets", "js", "sidebar-data")
    os.makedirs(sidebar_dir, exist_ok=True)

    for course_dir, meta in COURSES.items():
        lessons = scan_course_directory(course_dir)
        badge = f"{len(lessons) - 1} Modules" if len(lessons) > 1 else meta["badge"]
        course_data = {
            "title": meta["title"],
            "badge": badge,
            "lessons": lessons
        }
        data_out[course_dir] = course_data

        # Generate individual modular course JS file
        course_file_name = f"{course_dir.lower()}.js"
        course_file_path = os.path.join(sidebar_dir, course_file_name)
        course_json = json.dumps(course_data, indent=2)
        course_js_content = f"""/**
 * Modular Navigation Data for {meta['title']}
 * Auto-generated by scripts/generate_sidebar_data.py
 */
window.SIDEBAR_DATA = window.SIDEBAR_DATA || {{}};
window.SIDEBAR_DATA['{course_dir}'] = {course_json};
"""
        with open(course_file_path, "w", encoding="utf-8") as f:
            f.write(course_js_content)

    # Generate lightweight router sidebar-data.js
    js_content = """/**
 * Lightweight Router for Sidebar Data - Learn Coding Developer Hub
 * Auto-generated by scripts/generate_sidebar_data.py
 * Dynamically routes to specific modular course data in assets/js/sidebar-data/{course}.js
 */
(function () {
  'use strict';
  window.SIDEBAR_DATA = window.SIDEBAR_DATA || {};

  function getRootPrefix() {
    var path = window.location.pathname.replace(/\\\\/g, '/');
    var parts = path.split('/').filter(Boolean);
    var courses = ['Python', 'C', 'CPP', 'HTML', 'CSS', 'JS', 'Java', 'SQL', 'Git-and-GitHub'];
    for (var i = parts.length - 1; i >= 0; i--) {
      if (courses.indexOf(parts[i]) !== -1) {
        var depth = parts.length - i - 1;
        return '../'.repeat(depth);
      }
    }
    return './';
  }

  var sidebarEl = document.getElementById('sidebar');
  if (sidebarEl) {
    var courseKey = sidebarEl.getAttribute('data-course');
    if (courseKey && !window.SIDEBAR_DATA[courseKey]) {
      var rootPrefix = getRootPrefix();
      var scriptUrl = rootPrefix + 'assets/js/sidebar-data/' + courseKey.toLowerCase() + '.js';
      document.write('<script src="' + scriptUrl + '"><\\/script>');
    }
  }
})();
"""

    out_file = os.path.join(ROOT_DIR, "assets", "js", "sidebar-data.js")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(js_content)

    # Generate Search Index assets/js/search-data.js
    search_entries = scan_all_search_entries()
    search_json = json.dumps(search_entries, indent=2)
    search_js_content = f"""/**
 * Auto-generated Static Search Index for Learn Coding
 * Total Indexed Lessons: {len(search_entries)}
 * Auto-generated by scripts/generate_sidebar_data.py
 */
window.SEARCH_INDEX = {search_json};
"""
    search_out_file = os.path.join(ROOT_DIR, "assets", "js", "search-data.js")
    with open(search_out_file, "w", encoding="utf-8") as f:
        f.write(search_js_content)

    print(f"Successfully generated lightweight sidebar-data.js router, modular files in assets/js/sidebar-data/ for {len(data_out)} courses, and updated assets/js/search-data.js with {len(search_entries)} indexed lessons.")

if __name__ == "__main__":
    generate_sidebar_data_js()
