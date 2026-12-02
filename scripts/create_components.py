import os

ROOT_DIR = r"C:\Users\Latikesh\Desktop\coding"
comp_dir = os.path.join(ROOT_DIR, "_components")
os.makedirs(comp_dir, exist_ok=True)

sidebar_html = """<div class="sidebar-header">
  <a href="{{ROOT_PREFIX}}index.html" class="site-brand">
    <span class="brand-logo">&#128187;</span>
    <div class="brand-text">
      <span class="brand-name">Coding</span>
      <span class="brand-tagline">Developer Hub</span>
    </div>
  </a>
  <div class="search-container">
    <div class="search-input-wrapper">
      <span class="search-icon">&#128269;</span>
      <input type="text" id="search-input" class="search-input" placeholder="Search lessons..." autocomplete="off">
      <span class="search-shortcut">Ctrl K</span>
    </div>
    <div id="search-results" class="search-results"></div>
  </div>
</div>
<div class="sidebar-nav">
  <div class="nav-back-container">
    <a href="{{ROOT_PREFIX}}index.html" class="nav-back-btn">
      <span class="back-arrow">&larr;</span> All Courses
    </a>
  </div>
  <div class="course-nav-header">
    <span class="course-header-title">{{COURSE_TITLE}}</span>
    <span class="course-header-badge">{{COURSE_BADGE}}</span>
  </div>
  <ul class="nav-menu course-lessons-menu" id="course-lessons-menu">
    <!-- Dynamic Lessons Navigation Rendered by sidebar.js -->
  </ul>
</div>
<div class="sidebar-footer">
  <a href="https://github.com/Latikeshh/coding" target="_blank" rel="noopener noreferrer" class="github-link">
    <svg class="github-icon" height="20" width="20" viewBox="0 0 16 16"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.28.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"></path></svg>
    <span>View on GitHub</span>
  </a>
</div>"""

breadcrumb_html = """<nav id="breadcrumb-container" class="breadcrumb-nav" aria-label="Breadcrumb Navigation">
  <!-- Dynamic Breadcrumb Links Rendered by course-navigation.js -->
</nav>"""

navbar_html = """<header class="site-navbar">
  <div class="navbar-brand">
    <a href="{{ROOT_PREFIX}}index.html" class="brand-link">
      <span class="brand-logo">&#128187;</span>
      <span class="brand-title">Coding <span class="brand-sub">Hub</span></span>
    </a>
  </div>
  <div class="navbar-actions">
    <div class="search-container navbar-search">
      <div class="search-input-wrapper">
        <span class="search-icon">&#128269;</span>
        <input type="text" id="navbar-search-input" class="search-input" placeholder="Search lessons..." autocomplete="off">
        <span class="search-shortcut">Ctrl K</span>
      </div>
      <div id="navbar-search-results" class="search-results"></div>
    </div>
    <button class="sidebar-toggle-btn" id="sidebar-toggle" aria-label="Toggle Navigation Menu">
      <span class="hamburger-icon">&#9776;</span>
      <span class="toggle-text">Menu</span>
    </button>
  </div>
</header>"""

with open(os.path.join(comp_dir, "navbar.html"), "w", encoding="utf-8") as f:
    f.write(navbar_html)

with open(os.path.join(comp_dir, "sidebar.html"), "w", encoding="utf-8") as f:
    f.write(sidebar_html)

with open(os.path.join(comp_dir, "breadcrumbs.html"), "w", encoding="utf-8") as f:
    f.write(breadcrumb_html)

print("Created _components/navbar.html, _components/sidebar.html, and _components/breadcrumbs.html successfully!")
