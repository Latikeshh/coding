import os
import glob
import re
import json
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

EXCLUDED_NAMES = {
    'index.html', '00-README.html', 'assets', 'node_modules', '_components',
    '_pages', 'scratch', '.git', '.idea', '.github', '.artifacts', 'venv', '__pycache__'
}

SYSTEM_EXCLUDED_DIRECTORIES = {
    'assets', 'node_modules', '_components', '_pages', 'scripts',
    'scratch', '.git', '.github', '.idea', '.artifacts', 'venv', '__pycache__'
}

KNOWN_TITLES = {
    "CSS": "CSS3 Curriculum",
    "C": "C Language",
    "CPP": "C++ Curriculum",
    "HTML": "HTML5 Curriculum",
    "JS": "JavaScript Curriculum",
    "Python": "Python 3 Curriculum",
    "Java": "Java SE Curriculum",
    "SQL": "SQL Database Curriculum",
    "MongoDB": "MongoDB Curriculum",
    "Git-and-GitHub": "Git & GitHub Curriculum"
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

def is_valid_item(name):
    if not name or name.startswith('.'):
        return False
    if name in EXCLUDED_NAMES:
        return False
    return True

def count_course_modules(course_dir):
    course_path = os.path.join(ROOT_DIR, course_dir)
    if not os.path.exists(course_path):
        return 0
    items = [
        item for item in os.listdir(course_path)
        if is_valid_item(item) and item.lower() != 'index.html'
    ]
    return len(items)

def discover_courses():
    courses = {}
    for entry in sorted(os.listdir(ROOT_DIR), key=natural_sort_key):
        full_path = os.path.join(ROOT_DIR, entry)
        if not os.path.isdir(full_path):
            continue
        if entry in SYSTEM_EXCLUDED_DIRECTORIES or entry.startswith('.'):
            continue
        
        title = KNOWN_TITLES.get(entry, f"{format_title(entry)} Curriculum")
        mod_count = count_course_modules(entry)
        badge = f"{mod_count} Modules"
        
        courses[entry] = {
            "title": title,
            "badge": badge
        }
    return courses

COURSES = discover_courses()

def write_if_changed(file_path, new_content):
    """
    Writes new_content to file_path ONLY if the file does not exist or if content has changed.
    Returns True if file was created or modified, False if skipped.
    """
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                existing = f.read()
            if existing.strip() == new_content.strip():
                return False
        except Exception:
            pass

    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    return True

def validate_components():
    comp_dir = os.path.join(ROOT_DIR, "_components")
    navbar_comp = os.path.join(comp_dir, "navbar.html")
    sidebar_comp = os.path.join(comp_dir, "sidebar.html")
    breadcrumb_comp = os.path.join(comp_dir, "breadcrumbs.html")
    if not (os.path.exists(navbar_comp) and os.path.exists(sidebar_comp) and os.path.exists(breadcrumb_comp)):
        print("Warning: HTML Component files missing in _components/ directory.")
    else:
        print("Verified HTML Component Templates: navbar.html, sidebar.html & breadcrumbs.html in _components/ [OK]")

def scan_folder_recursive(current_dir, rel_prefix=""):
    """
    Recursively scans a directory for HTML lessons and subdirectories,
    supporting unlimited directory nesting.
    """
    if not os.path.exists(current_dir):
        return []

    items = os.listdir(current_dir)
    sorted_items = sorted(items, key=natural_sort_key)
    nodes = []

    for item in sorted_items:
        if not is_valid_item(item):
            continue

        item_full_path = os.path.join(current_dir, item)
        rel_path = f"{rel_prefix}/{item}".strip("/") if rel_prefix else item

        if os.path.isfile(item_full_path) and item.endswith('.html'):
            nodes.append({
                "title": format_title(item),
                "href": rel_path
            })
        elif os.path.isdir(item_full_path):
            sub_nodes = scan_folder_recursive(item_full_path, rel_prefix=rel_path)
            index_path = os.path.join(item_full_path, "index.html")
            
            module_href = f"{rel_path}/index.html" if os.path.exists(index_path) else (
                sub_nodes[0]["href"] if sub_nodes else "#"
            )

            folder_node = {
                "title": format_title(item),
                "href": module_href
            }
            if sub_nodes:
                folder_node["subItems"] = sub_nodes

            nodes.append(folder_node)

    return nodes

def scan_course_directory(course_dir):
    course_path = os.path.join(ROOT_DIR, course_dir)
    if not os.path.exists(course_path):
        return []

    lessons = []

    if os.path.exists(os.path.join(course_path, "index.html")):
        lessons.append({ "title": "Curriculum Overview", "href": "index.html" })

    recursive_nodes = scan_folder_recursive(course_path, rel_prefix="")
    lessons.extend(recursive_nodes)

    return lessons

def extract_page_metadata(html_path, course_dir):
    try:
        with open(html_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
    except Exception:
        content = ""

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

    title = re.sub(r'\s+', ' ', title)

    topic = ""
    topic_match = re.search(r'<meta\s+name=["\']topic["\']\s+content=["\']([^"\']+)["\']', content, re.IGNORECASE)
    if topic_match:
        topic = topic_match.group(1).strip()

    keywords = ""
    keywords_match = re.search(r'<meta\s+name=["\']keywords["\']\s+content=["\']([^"\']+)["\']', content, re.IGNORECASE)
    if keywords_match:
        keywords = keywords_match.group(1).strip()

    clean_content = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', content, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r'<[^>]+>', ' ', clean_content)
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

def scan_course_search_entries(course_dir):
    course_path = os.path.join(ROOT_DIR, course_dir)
    if not os.path.exists(course_path):
        return []

    search_entries = []
    for root, dirs, files in os.walk(course_path):
        dirs[:] = [d for d in dirs if is_valid_item(d)]
        for file in files:
            if file.endswith('.html') and is_valid_item(file):
                full_path = os.path.join(root, file)
                entry = extract_page_metadata(full_path, course_dir)
                search_entries.append(entry)

    search_entries.sort(key=lambda x: natural_sort_key(x["url"]))
    return search_entries

def auto_detect_modified_courses():
    """
    Uses git status to auto-detect which course directories contain modified or untracked HTML files.
    Returns a set of target course keys (e.g. {'Java'}) or None if all courses should be scanned.
    """
    try:
        import subprocess
        result = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
            check=True
        )
        lines = result.stdout.splitlines()
        if not lines:
            return None

        detected_courses = set()

        for line in lines:
            if len(line) < 4:
                continue
            path = line[3:].strip()
            parts = path.replace('\\', '/').split('/')
            first_part = parts[0]

            for course_key in COURSES:
                if first_part.lower() == course_key.lower():
                    detected_courses.add(course_key)
                    break

        return detected_courses if detected_courses else None

    except Exception:
        return None

def get_modified_courses_by_mtime():
    """
    Fallback timestamp check: compares modification time of .html files in course folders
    against the generated sidebar-data/<course>.js file.
    Returns set of course keys whose HTML files are newer than their JS output.
    """
    sidebar_dir = os.path.join(ROOT_DIR, "assets", "js", "sidebar-data")
    modified_courses = set()

    for course_key in COURSES:
        course_path = os.path.join(ROOT_DIR, course_key)
        if not os.path.exists(course_path):
            continue

        js_file = os.path.join(sidebar_dir, f"{course_key.lower()}.js")
        if not os.path.exists(js_file):
            modified_courses.add(course_key)
            continue

        js_mtime = os.path.getmtime(js_file)
        has_newer_html = False

        for root, dirs, files in os.walk(course_path):
            dirs[:] = [d for d in dirs if is_valid_item(d)]
            for file in files:
                if file.endswith('.html') and is_valid_item(file):
                    html_path = os.path.join(root, file)
                    if os.path.getmtime(html_path) > js_mtime:
                        has_newer_html = True
                        break
            if has_newer_html:
                break

        if has_newer_html:
            modified_courses.add(course_key)

    return modified_courses if modified_courses else None

def generate_sidebar_data_js(target_courses=None):
    validate_components()
    sidebar_dir = os.path.join(ROOT_DIR, "assets", "js", "sidebar-data")
    search_dir = os.path.join(ROOT_DIR, "assets", "js", "search-data")
    os.makedirs(sidebar_dir, exist_ok=True)
    os.makedirs(search_dir, exist_ok=True)

    sidebar_modified = 0
    search_modified = 0
    total_lessons_indexed = 0

    courses_to_process = {
        k: v for k, v in COURSES.items()
        if target_courses is None or k in target_courses
    }

    if target_courses:
        print(f"[Auto-Detect] Target course scan for: {', '.join(sorted(target_courses))}")
    else:
        print(f"[Full Scan] Processing all {len(COURSES)} course directories...")

    # 1. Process Modular Sidebar & Search Data for Selected Courses
    for course_dir, meta in courses_to_process.items():
        lessons = scan_course_directory(course_dir)
        top_level_modules = len(lessons) - 1 if len(lessons) > 1 else 0
        badge = f"{top_level_modules} Modules" if top_level_modules > 0 else meta["badge"]
        course_sidebar_data = {
            "title": meta["title"],
            "badge": badge,
            "lessons": lessons
        }

        # Sidebar Modular File
        course_file_name = f"{course_dir.lower()}.js"
        sidebar_file_path = os.path.join(sidebar_dir, course_file_name)
        sidebar_json = json.dumps(course_sidebar_data, indent=2)
        sidebar_js_content = f"""/**
 * Modular Navigation Data for {meta['title']}
 * Auto-generated by scripts/generate_sidebar_data.py
 */
window.SIDEBAR_DATA = window.SIDEBAR_DATA || {{}};
window.SIDEBAR_DATA['{course_dir}'] = {sidebar_json};
"""
        if write_if_changed(sidebar_file_path, sidebar_js_content):
            sidebar_modified += 1

        # Search Modular File
        course_search_entries = scan_course_search_entries(course_dir)
        total_lessons_indexed += len(course_search_entries)
        search_file_name = f"{course_dir.lower()}.js"
        search_file_path = os.path.join(search_dir, search_file_name)
        search_json = json.dumps(course_search_entries, indent=2)
        search_js_content = f"""/**
 * Modular Search Index for {meta['title']}
 * Total Indexed Lessons: {len(course_search_entries)}
 * Auto-generated by scripts/generate_sidebar_data.py
 */
window.SEARCH_INDEX = window.SEARCH_INDEX || [];
window.SEARCH_INDEX_COURSES = window.SEARCH_INDEX_COURSES || {{}};
if (!window.SEARCH_INDEX_COURSES['{course_dir.lower()}']) {{
  window.SEARCH_INDEX_COURSES['{course_dir.lower()}'] = true;
  window.SEARCH_INDEX = window.SEARCH_INDEX.concat({search_json});
}}
"""
        if write_if_changed(search_file_path, search_js_content):
            search_modified += 1

    # 2. Generate Lightweight Router assets/js/sidebar-data.js
    sidebar_router_js = """/**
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
    var courses = ['Python', 'C', 'CPP', 'HTML', 'CSS', 'JS', 'Java', 'SQL', 'MongoDB', 'Git-and-GitHub', '_pages'];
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
      var script = document.createElement('script');
      script.src = scriptUrl;
      script.async = false;
      document.head.appendChild(script);
    }
  }
})();
"""
    sidebar_router_path = os.path.join(ROOT_DIR, "assets", "js", "sidebar-data.js")
    if write_if_changed(sidebar_router_path, sidebar_router_js):
        sidebar_modified += 1

    all_courses_json = json.dumps([c.lower() for c in COURSES.keys()])
    courses_json = json.dumps(list(COURSES.keys()) + ['_pages'])

    # 3. Generate Lightweight Router & Lazy-Loader assets/js/search-data.js
    search_router_js = """/**
 * Lightweight Router & Lazy-Loader for Search Data - Learn Coding Developer Hub
 * Auto-generated by scripts/generate_sidebar_data.py
 * Dynamically routes to assets/js/search-data/{course}.js & lazy-loads on search focus.
 */
(function () {
  'use strict';
  window.SEARCH_INDEX = window.SEARCH_INDEX || [];
  window.SEARCH_INDEX_COURSES = window.SEARCH_INDEX_COURSES || {};

  var ALL_COURSES = __ALL_COURSES__;

  function getRootPrefix() {
    var path = window.location.pathname.replace(/\\\\/g, '/');
    var parts = path.split('/').filter(Boolean);
    var courses = __COURSES__;
    for (var i = parts.length - 1; i >= 0; i--) {
      if (courses.indexOf(parts[i]) !== -1) {
        var depth = parts.length - i - 1;
        return '../'.repeat(depth);
      }
    }
    return './';
  }

  function getCourseKey() {
    var sidebarEl = document.getElementById('sidebar');
    if (sidebarEl) {
      var key = sidebarEl.getAttribute('data-course');
      if (key) return key.toLowerCase();
    }
    var path = window.location.pathname.replace(/\\\\/g, '/');
    var parts = path.split('/').filter(Boolean);
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i].toLowerCase();
      if (ALL_COURSES.indexOf(p) !== -1) return p;
    }
    return null;
  }

  function loadScript(url, callback) {
    var script = document.createElement('script');
    script.src = url;
    script.async = true;
    if (callback) script.onload = callback;
    document.head.appendChild(script);
  }

  var rootPrefix = getRootPrefix();
  var activeCourse = getCourseKey();

  if (activeCourse && ALL_COURSES.indexOf(activeCourse) !== -1 && !window.SEARCH_INDEX_COURSES[activeCourse]) {
    var activeScriptUrl = rootPrefix + 'assets/js/search-data/' + activeCourse + '.js';
    var script = document.createElement('script');
    script.src = activeScriptUrl;
    script.async = false;
    document.head.appendChild(script);
  }

  window.loadAllSearchIndexes = function (onComplete) {
    var toLoad = ALL_COURSES.filter(function (c) {
      return !window.SEARCH_INDEX_COURSES[c];
    });
    if (toLoad.length === 0) {
      if (onComplete) onComplete();
      return;
    }
    var loaded = 0;
    toLoad.forEach(function (c) {
      var scriptUrl = rootPrefix + 'assets/js/search-data/' + c + '.js';
      loadScript(scriptUrl, function () {
        loaded++;
        if (loaded === toLoad.length && onComplete) {
          onComplete();
        }
      });
    });
  };
})();
""".replace("__ALL_COURSES__", all_courses_json).replace("__COURSES__", courses_json)
    search_router_path = os.path.join(ROOT_DIR, "assets", "js", "search-data.js")
    if write_if_changed(search_router_path, search_router_js):
        search_modified += 1

    print(f"Data Scan Complete! Sidebar files updated: {sidebar_modified}. Search files updated: {search_modified}.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Generate sidebar and search data for courses.")
    parser.add_argument("--course", "-c", type=str, help="Specific course directory to target (e.g. Java, Python)")
    parser.add_argument("--all", "-a", action="store_true", help="Force a full scan of all courses")
    args = parser.parse_args()

    target = None
    if args.course:
        matched = [c for c in COURSES if c.lower() == args.course.lower()]
        if matched:
            target = set(matched)
        else:
            print(f"Warning: Course '{args.course}' not recognized. Valid options: {list(COURSES.keys())}")
            sys.exit(1)
    elif not args.all:
        detected = auto_detect_modified_courses()
        if not detected:
            detected = get_modified_courses_by_mtime()
        if detected:
            target = detected

    generate_sidebar_data_js(target_courses=target)
