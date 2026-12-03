import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
comp_dir = os.path.join(ROOT_DIR, "_components")
os.makedirs(comp_dir, exist_ok=True)

sidebar_html = """<div class="sidebar-header">
  <a href="{{ROOT_PREFIX}}index.html" class="site-brand">
    <span class="brand-logo" data-icon="brand"></span>
    <div class="brand-text">
      <span class="brand-name">Coding</span>
      <span class="brand-tagline">Developer Hub</span>
    </div>
  </a>
  <div class="search-container">
    <div class="search-input-wrapper">
      <span class="search-icon" data-icon="search"></span>
      <input type="text" id="search-input" class="search-input" placeholder="Search lessons..." autocomplete="off">
      <span class="search-shortcut">Ctrl K</span>
    </div>
    <div id="search-results" class="search-results"></div>
  </div>
</div>
<div class="sidebar-nav">
  <div class="nav-back-container">
    <a href="{{ROOT_PREFIX}}index.html" class="nav-back-btn">
      <span class="back-arrow" data-icon="arrow-left"></span> All Courses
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
    <span class="github-icon" data-icon="github"></span>
    <span>View on GitHub</span>
  </a>
</div>"""

breadcrumb_html = """<nav id="breadcrumb-container" class="breadcrumb-nav" aria-label="Breadcrumb Navigation">
  <!-- Dynamic Breadcrumb Links Rendered by course-navigation.js -->
</nav>"""

navbar_html = """<header class="site-navbar">
  <div class="navbar-brand">
    <a href="{{ROOT_PREFIX}}index.html" class="brand-link">
      <span class="brand-logo" data-icon="brand"></span>
      <span class="brand-title">Coding <span class="brand-sub">Hub</span></span>
    </a>
  </div>
  <div class="navbar-actions">
    <div class="search-container navbar-search">
      <div class="search-input-wrapper">
        <span class="search-icon" data-icon="search"></span>
        <input type="text" id="navbar-search-input" class="search-input" placeholder="Search lessons..." autocomplete="off">
        <span class="search-shortcut">Ctrl K</span>
      </div>
      <div id="navbar-search-results" class="search-results"></div>
    </div>
    <button class="sidebar-toggle-btn" id="sidebar-toggle" aria-label="Toggle Navigation Menu">
      <span class="hamburger-icon" data-icon="menu"></span>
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
