/**
 * Universal Dynamic Sidebar Rendering Engine & Mobile Drawer Controller
 * Instant Synchronous Render via sidebar-data.js + Live GitHub API Upgrade
 * Seamlessly integrates with _components/sidebar.html template structure
 */
(function () {
  'use strict';

  function getPageRelPath(courseKey) {
    var path = window.location.pathname.replace(/\\/g, '/');
    var pathLower = path.toLowerCase();
    var markerLower = '/' + courseKey.toLowerCase() + '/';

    var idx = pathLower.lastIndexOf(markerLower);
    if (idx !== -1) {
      var rel = path.substring(idx + markerLower.length);
      return rel || 'index.html';
    }

    var parts = path.split('/').filter(Boolean);
    var cKeyLower = courseKey.toLowerCase();
    for (var i = parts.length - 1; i >= 0; i--) {
      if (parts[i].toLowerCase() === cKeyLower) {
        var relParts = parts.slice(i + 1);
        return relParts.join('/') || 'index.html';
      }
    }

    return parts[parts.length - 1] || 'index.html';
  }

  function initSidebar() {
    var sidebarEl = document.getElementById('sidebar');
    if (!sidebarEl) return;

    // Do NOT render course-specific sidebar if data-course is omitted (e.g. Root Homepage)
    var courseKey = sidebarEl.getAttribute('data-course');
    if (!courseKey) {
      setupMobileDrawer(sidebarEl);
      return;
    }

    var courseRegistry = window.COURSE_REGISTRY ? window.COURSE_REGISTRY[courseKey] : {
      title: courseKey + " Curriculum",
      badge: "Modules",
      icon: ""
    };

    var pageRelPath = getPageRelPath(courseKey);
    var pathSegments = pageRelPath.split('/').filter(Boolean);
    var depth = pathSegments.length > 1 ? pathSegments.length - 1 : 0;

    var prefix = depth > 0 ? '../'.repeat(depth) : '';
    var rootPrefix = '../'.repeat(depth + 1);

    // 1. Instant Synchronous Render using window.SIDEBAR_DATA if available
    var staticData = window.SIDEBAR_DATA ? window.SIDEBAR_DATA[courseKey] : null;
    if (staticData && staticData.lessons) {
      renderSidebarContent(sidebarEl, courseKey, courseRegistry, staticData, pageRelPath, prefix, rootPrefix);
    } else {
      if (!sidebarEl.querySelector('#course-lessons-menu')) {
        sidebarEl.innerHTML = renderSkeleton(rootPrefix, courseRegistry);
        ensureIconsLoaded(rootPrefix, function () {
          if (window.Icons && typeof window.Icons.replaceOnDOM === 'function') {
            window.Icons.replaceOnDOM(sidebarEl);
          }
        });
      }
      // Attempt loading modular course navigation JS (e.g. assets/js/sidebar-data/python.js)
      loadModularCourseData(courseKey, rootPrefix).then(function (modularData) {
        staticData = modularData;
        renderSidebarContent(sidebarEl, courseKey, courseRegistry, staticData, pageRelPath, prefix, rootPrefix);
      }).catch(function (err) {
        // Fallback handled by RepositoryScanner or error state
      });
    }

    // 2. Dynamic Upgrade via Live GitHub API RepositoryScanner (if static data was missing)
    if (window.RepositoryScanner && !staticData) {
      window.RepositoryScanner.getCourseTree(courseKey).then(function (courseTree) {
        if (courseTree && courseTree.lessons) {
          renderSidebarContent(sidebarEl, courseKey, courseRegistry, courseTree, pageRelPath, prefix, rootPrefix);
        }
      }).catch(function (err) {
        if (!staticData) {
          sidebarEl.innerHTML = renderErrorState(rootPrefix, courseRegistry, err);
          ensureIconsLoaded(rootPrefix, function () {
            if (window.Icons && typeof window.Icons.replaceOnDOM === 'function') {
              window.Icons.replaceOnDOM(sidebarEl);
            }
          });
        }
      });
    }
  }

  function loadModularCourseData(courseKey, rootPrefix) {
    return new Promise(function (resolve, reject) {
      var courseFile = courseKey.toLowerCase() + '.js';
      var scriptUrl = rootPrefix + 'assets/js/sidebar-data/' + courseFile;

      var script = document.createElement('script');
      script.src = scriptUrl;
      script.onload = function () {
        if (window.SIDEBAR_DATA && window.SIDEBAR_DATA[courseKey]) {
          resolve(window.SIDEBAR_DATA[courseKey]);
        } else {
          reject(new Error('Course data not found in ' + courseFile));
        }
      };
      script.onerror = function () {
        reject(new Error('Failed to load ' + scriptUrl));
      };
      document.head.appendChild(script);
    });
  }

  function ensureIconsLoaded(rootPrefix, callback) {
    if (window.Icons && typeof window.Icons.replaceOnDOM === 'function') {
      if (typeof callback === 'function') callback();
      return;
    }
    var script = document.createElement('script');
    script.src = rootPrefix + 'assets/js/icons.js';
    script.onload = function () {
      if (typeof callback === 'function') callback();
    };
    script.onerror = function () {
      if (typeof callback === 'function') callback();
    };
    document.head.appendChild(script);
  }

  function renderSkeleton(rootPrefix, courseRegistry) {
    var html = '';
    html += '<div class="sidebar-header">';
    html += '  <a href="' + rootPrefix + 'index.html" class="site-brand">';
    html += '    <span class="brand-logo" data-icon="brand"></span>';
    html += '    <div class="brand-text">';
    html += '      <span class="brand-name">Coding</span>';
    html += '      <span class="brand-tagline">Developer Hub</span>';
    html += '    </div>';
    html += '  </a>';
    html += '</div>';
    html += '<div class="sidebar-nav">';
    html += '  <div class="course-nav-header"><span class="course-header-title">' + courseRegistry.title + '</span></div>';
    html += '  <div class="sidebar-loading-pulse"><span class="loading-spinner"></span> Loading navigation...</div>';
    html += '</div>';
    return html;
  }

  function renderErrorState(rootPrefix, courseRegistry, err) {
    var html = '';
    html += '<div class="sidebar-header">';
    html += '  <a href="' + rootPrefix + 'index.html" class="site-brand"><span class="brand-logo" data-icon="brand"></span><div class="brand-text"><span class="brand-name">Coding</span></div></a>';
    html += '</div>';
    html += '<div class="sidebar-nav">';
    html += '  <div class="sidebar-error-box">';
    html += '    <p>Navigation Unavailable</p>';
    html += '    <button onclick="window.location.reload()" class="retry-btn">Retry Connection</button>';
    html += '  </div>';
    html += '</div>';
    return html;
  }

  function countCourseModules(treeData) {
    if (!treeData || !treeData.lessons) return null;
    var count = 0;
    for (var i = 0; i < treeData.lessons.length; i++) {
      var item = treeData.lessons[i];
      if (item.href === 'index.html' || item.title === 'Curriculum Overview') continue;
      if (item.subItems && item.subItems.length > 0) {
        count += item.subItems.length;
      } else {
        count += 1;
      }
    }
    return count > 0 ? (count + ' Modules') : null;
  }

  function renderSidebarContent(sidebarEl, courseKey, courseRegistry, courseTree, pageRelPath, prefix, rootPrefix) {
    var lessonsMenu = sidebarEl.querySelector('#course-lessons-menu') || sidebarEl.querySelector('.course-lessons-menu');
    var lessonsHtml = '';
    var lessons = courseTree.lessons || [];

    for (var i = 0; i < lessons.length; i++) {
      var item = lessons[i];
      var itemHref = prefix + item.href;
      var isActive = (pageRelPath === item.href);
      var hasSubItems = item.subItems && item.subItems.length > 0;

      var isSubActiveParent = false;
      if (hasSubItems) {
        for (var k = 0; k < item.subItems.length; k++) {
          if (pageRelPath === item.subItems[k].href) {
            isSubActiveParent = true;
            break;
          }
        }
      }

      var activeClass = (isActive || isSubActiveParent) ? ' active-parent' : '';
      var linkActiveClass = isActive ? ' active' : '';
      var ariaCurrent = isActive ? ' aria-current="page"' : '';

      var escapedTitle = escapeHtml(item.title);
      lessonsHtml += '    <li class="nav-item' + activeClass + '">';
      lessonsHtml += '      <div class="nav-item-header">';
      lessonsHtml += '        <a href="' + itemHref + '" class="nav-link' + linkActiveClass + '"' + ariaCurrent + ' title="' + escapedTitle + '">';
      lessonsHtml += '          <span class="nav-bullet" data-icon="bullet"></span>';
      lessonsHtml += '          <span class="nav-title" title="' + escapedTitle + '">' + escapedTitle + '</span>';
      lessonsHtml += '        </a>';

      if (hasSubItems) {
        var expandedAttr = (isActive || isSubActiveParent) ? ' aria-expanded="true"' : ' aria-expanded="false"';
        lessonsHtml += '        <button class="nav-folder-toggle" type="button"' + expandedAttr + ' aria-label="Toggle sub-menu for ' + escapedTitle + '">';
        lessonsHtml += '          <span class="toggle-icon" data-icon="chevron-down"></span>';
        lessonsHtml += '        </button>';
      }
      lessonsHtml += '      </div>';

      if (hasSubItems) {
        var subMenuDisplay = (isActive || isSubActiveParent) ? ' style="display: flex;"' : ' style="display: none;"';
        lessonsHtml += '      <ul class="nav-sub-menu"' + subMenuDisplay + '>';
        for (var j = 0; j < item.subItems.length; j++) {
          var sub = item.subItems[j];
          var subHref = prefix + sub.href;
          var isSubActive = (pageRelPath === sub.href);
          var subActiveClass = isSubActive ? ' active' : '';
          var subAriaCurrent = isSubActive ? ' aria-current="page"' : '';
          var escapedSubTitle = escapeHtml(sub.title);

          lessonsHtml += '        <li class="nav-sub-item">';
          lessonsHtml += '          <a href="' + subHref + '" class="nav-sub-link' + subActiveClass + '"' + subAriaCurrent + ' title="' + escapedSubTitle + '">' + escapedSubTitle + '</a>';
          lessonsHtml += '        </li>';
        }
        lessonsHtml += '      </ul>';
      }

      lessonsHtml += '    </li>';
    }

    var tracksHtml = '';
    if (courseTree.tracks && courseTree.tracks.length > 0) {
      tracksHtml += '<div class="nav-section-label" style="margin-top: 1.5rem; margin-bottom: 0.5rem;">Explore All Tracks</div>';
      tracksHtml += '<ul class="nav-menu">';
      for (var t = 0; t < courseTree.tracks.length; t++) {
        var trk = courseTree.tracks[t];
        var trkHref = rootPrefix + trk.href.replace(/^\.\.\//, '');
        var trkMatch = trk.href.match(/\.\.\/([^\/]+)\//);
        var trkKey = trkMatch ? trkMatch[1] : '';
        var trkDynamicBadge = (trkKey && window.SIDEBAR_DATA && window.SIDEBAR_DATA[trkKey]) ? countCourseModules(window.SIDEBAR_DATA[trkKey]) : null;
        var displayBadge = trkDynamicBadge ? trkDynamicBadge.replace(' Modules', '') : trk.badge;

        var trkIcon = trkKey ? trkKey.toLowerCase() : (trk.icon || 'bullet');

        tracksHtml += '  <li class="nav-item">';
        tracksHtml += '    <a href="' + trkHref + '" class="nav-link">';
        tracksHtml += '      <span class="nav-icon" data-icon="' + trkIcon + '"></span>';
        tracksHtml += '      <span class="nav-title">' + escapeHtml(trk.title) + '</span>';
        if (displayBadge) {
          tracksHtml += '      <span class="nav-badge">' + escapeHtml(displayBadge) + '</span>';
        }
        tracksHtml += '    </a>';
        tracksHtml += '  </li>';
      }
      tracksHtml += '</ul>';
    }

    var widgetHtml = '';
    if (courseTree.widget) {
      var w = courseTree.widget;
      widgetHtml += '<div class="sidebar-widget-card" style="margin-top: 1.5rem; padding: 0.85rem; background: rgba(30, 41, 59, 0.6); border: 1px solid #334155; border-radius: 0.5rem;">';
      widgetHtml += '  <div style="font-size: 0.8rem; font-weight: 700; color: #f8fafc; margin-bottom: 0.35rem; display: flex; align-items: center; gap: 0.35rem;">';
      widgetHtml += '    <span data-icon="' + (w.icon || 'rocket') + '"></span> ' + escapeHtml(w.title);
      widgetHtml += '  </div>';
      widgetHtml += '  <p style="font-size: 0.75rem; color: #94a3b8; margin-bottom: 0.6rem; line-height: 1.4;">' + escapeHtml(w.desc) + '</p>';
      if (w.buttons && w.buttons.length > 0) {
        widgetHtml += '  <div style="display: flex; gap: 0.35rem; flex-wrap: wrap;">';
        for (var b = 0; b < w.buttons.length; b++) {
          var btn = w.buttons[b];
          var btnStyle = btn.primary ? '' : ' background: #1e293b; color: #cbd5e1; border-color: #334155;';
          widgetHtml += '    <a href="' + btn.href + '" target="_blank" rel="noopener noreferrer" class="nav-btn btn-sm" style="font-size: 0.7rem; padding: 0.25rem 0.5rem; flex: 1; text-align: center;' + btnStyle + '">' + escapeHtml(btn.text) + '</a>';
        }
        widgetHtml += '  </div>';
      }
      widgetHtml += '</div>';
    }

    var computedHeaderBadge = countCourseModules(courseTree) || courseTree.badge || courseRegistry.badge || 'Modules';

    if (lessonsMenu) {
      var titleEl = sidebarEl.querySelector('.course-header-title');
      if (titleEl) titleEl.textContent = courseRegistry.title;

      var badgeEl = sidebarEl.querySelector('.course-header-badge');
      if (badgeEl) badgeEl.textContent = computedHeaderBadge;

      lessonsMenu.innerHTML = lessonsHtml;

      var navParent = lessonsMenu.parentNode;
      if (navParent) {
        var oldTracks = navParent.querySelector('.tracks-container');
        if (oldTracks) oldTracks.remove();
        var oldWidget = navParent.querySelector('.sidebar-widget-card');
        if (oldWidget) oldWidget.remove();

        if (tracksHtml) {
          var trkWrap = document.createElement('div');
          trkWrap.className = 'tracks-container';
          trkWrap.innerHTML = tracksHtml;
          navParent.appendChild(trkWrap);
        }
        if (widgetHtml) {
          var wWrap = document.createElement('div');
          wWrap.innerHTML = widgetHtml;
          navParent.appendChild(wWrap.firstElementChild);
        }
      }
    } else {
      var html = '';
      html += '<div class="sidebar-header">';
      html += '  <a href="' + rootPrefix + 'index.html" class="site-brand">';
      html += '    <span class="brand-logo" data-icon="brand"></span>';
      html += '    <div class="brand-text">';
      html += '      <span class="brand-name">Coding</span>';
      html += '      <span class="brand-tagline">Developer Hub</span>';
      html += '    </div>';
      html += '  </a>';
      html += '  <div class="search-container">';
      html += '    <div class="search-input-wrapper">';
      html += '      <span class="search-icon" data-icon="search"></span>';
      html += '      <input type="text" id="search-input" class="search-input" placeholder="Search lessons..." autocomplete="off">';
      html += '      <span class="search-shortcut">Ctrl K</span>';
      html += '    </div>';
      html += '    <div id="search-results" class="search-results"></div>';
      html += '  </div>';
      html += '</div>';

      html += '<div class="sidebar-nav">';
      html += '  <div class="nav-back-container">';
      html += '    <a href="' + rootPrefix + 'index.html" class="nav-back-btn">';
      html += '      <span class="back-arrow" data-icon="arrow-left"></span> All Courses';
      html += '    </a>';
      html += '  </div>';
      html += '  <div class="course-nav-header">';
      html += '    <span class="course-header-title">' + courseRegistry.title + '</span>';
      html += '    <span class="course-header-badge">' + computedHeaderBadge + '</span>';
      html += '  </div>';
      html += '  <ul class="nav-menu course-lessons-menu" id="course-lessons-menu">' + lessonsHtml + '</ul>';
      html += tracksHtml;
      html += widgetHtml;
      html += '</div>';

      html += '<div class="sidebar-footer">';
      html += '  <a href="https://github.com/Latikeshh/coding" target="_blank" rel="noopener noreferrer" class="github-link">';
      html += '    <span class="github-icon" data-icon="github"></span>';
      html += '    <span>View on GitHub</span>';
      html += '  </a>';
      html += '</div>';

      sidebarEl.innerHTML = html;
    }

    sidebarEl.setAttribute('data-rendered', 'true');

    ensureIconsLoaded(rootPrefix, function () {
      if (window.Icons && typeof window.Icons.replaceOnDOM === 'function') {
        window.Icons.replaceOnDOM(sidebarEl);
      }
    });

    // Setup Interactive Event Listeners
    setupFolderToggles(sidebarEl);
    setupMobileDrawer(sidebarEl);

    // Auto-scroll Active Link Into View
    var activeLink = sidebarEl.querySelector('a.active');
    if (activeLink) {
      setTimeout(function () {
        activeLink.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      }, 100);
    }
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function setupFolderToggles(sidebarEl) {
    var toggles = sidebarEl.querySelectorAll('.nav-folder-toggle');
    for (var i = 0; i < toggles.length; i++) {
      toggles[i].addEventListener('click', function (e) {
        e.preventDefault();
        e.stopPropagation();

        var btn = this;
        var navItem = btn.closest('.nav-item');
        var subMenu = navItem ? navItem.querySelector('.nav-sub-menu') : null;

        if (subMenu) {
          var isExpanded = btn.getAttribute('aria-expanded') === 'true';
          if (isExpanded) {
            btn.setAttribute('aria-expanded', 'false');
            subMenu.style.display = 'none';
          } else {
            btn.setAttribute('aria-expanded', 'true');
            subMenu.style.display = 'flex';
          }
        }
      });
    }
  }

  function setupMobileDrawer(sidebarEl) {
    var toggleBtn = document.getElementById('sidebar-toggle');
    var overlay = document.getElementById('sidebar-overlay');

    function openSidebar() {
      if (sidebarEl) sidebarEl.classList.add('active');
      if (overlay) overlay.classList.add('active');
      if (toggleBtn) toggleBtn.setAttribute('aria-expanded', 'true');
      document.body.style.overflow = 'hidden';
    }

    function closeSidebar() {
      if (sidebarEl) sidebarEl.classList.remove('active');
      if (overlay) overlay.classList.remove('active');
      if (toggleBtn) toggleBtn.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }

    function toggleSidebar() {
      if (sidebarEl && sidebarEl.classList.contains('active')) {
        closeSidebar();
      } else {
        openSidebar();
      }
    }

    if (toggleBtn && !toggleBtn.dataset.bound) {
      toggleBtn.addEventListener('click', toggleSidebar);
      toggleBtn.dataset.bound = 'true';
    }

    if (overlay && !overlay.dataset.bound) {
      overlay.addEventListener('click', closeSidebar);
      overlay.dataset.bound = 'true';
    }

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && sidebarEl && sidebarEl.classList.contains('active')) {
        closeSidebar();
      }
    });

    var navLinks = sidebarEl.querySelectorAll('a');
    for (var i = 0; i < navLinks.length; i++) {
      navLinks[i].addEventListener('click', function () {
        if (window.innerWidth <= 868) {
          closeSidebar();
        }
      });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initSidebar);
  } else {
    initSidebar();
  }

  document.addEventListener('componentLoaded:sidebar', function () {
    initSidebar();
  });
})();
