/**
 * Dynamic Breadcrumbs & Previous/Next Navigation Engine - Learn Coding
 * Automatically injects and formats clean, interactive breadcrumb navigation on all lesson & index pages.
 */
(function () {
  'use strict';

  function detectCourseKey() {
    var sidebarEl = document.getElementById('sidebar');
    if (sidebarEl) {
      var courseAttr = sidebarEl.getAttribute('data-course');
      if (courseAttr) return courseAttr;
    }

    var path = window.location.pathname.replace(/\\/g, '/');
    var courses = ['Python', 'C', 'CPP', 'HTML', 'CSS', 'JS', 'Java', 'SQL', 'Git-and-GitHub', '_pages'];
    for (var i = 0; i < courses.length; i++) {
      if (path.lastIndexOf('/' + courses[i] + '/') !== -1) {
        return courses[i];
      }
    }
    return null;
  }

  function getPageRelPath(courseKey) {
    var path = window.location.pathname.replace(/\\/g, '/');
    var marker = '/' + courseKey + '/';
    var idx = path.lastIndexOf(marker);
    if (idx !== -1) {
      return path.substring(idx + marker.length);
    }
    var parts = path.split('/').filter(Boolean);
    return parts[parts.length - 1] || 'index.html';
  }

  function formatSegment(seg) {
    if (!seg) return '';
    var clean = seg.replace(/\.html$/, '').replace(/-/g, ' ').replace(/^\d+[\s_.-]*/, '');
    return clean.split(' ').map(function (w) {
      return w ? w.charAt(0).toUpperCase() + w.slice(1) : '';
    }).join(' ');
  }

  function getPageTitle() {
    var h1 = document.querySelector('h1');
    if (h1 && (h1.textContent.strip ? h1.textContent.strip() : h1.textContent.trim())) {
      var text = h1.textContent.trim();
      return text.replace(/^[0-9.]+\s*/, '');
    }
    var title = document.title;
    if (title) {
      return title.split('-')[0].trim();
    }
    return 'Lesson';
  }

  function initCourseNavigation() {
    var courseKey = detectCourseKey();
    if (!courseKey) return;

    var courseRegistry = (window.COURSE_REGISTRY && window.COURSE_REGISTRY[courseKey]) ? window.COURSE_REGISTRY[courseKey] : {
      title: courseKey + ' Curriculum'
    };

    var pageRelPath = getPageRelPath(courseKey);
    if (!pageRelPath) return;

    var isRootIndex = (pageRelPath === 'index.html' || pageRelPath === '');
    var pathSegments = pageRelPath.split('/').filter(Boolean);
    var depth = pathSegments.length > 1 ? pathSegments.length - 1 : 0;

    var prefix = depth > 0 ? '../'.repeat(depth) : '';
    var rootPrefix = depth > 0 ? '../'.repeat(depth + 1) : '../';

    // 1. Locate or dynamically inject Breadcrumb Container
    var breadcrumbEl = document.getElementById('breadcrumb-container') || document.querySelector('.breadcrumb') || document.querySelector('.breadcrumb-nav');
    if (!breadcrumbEl) {
      var targetParent = document.querySelector('.content-wrapper') || document.querySelector('.content-container') || document.querySelector('.main-content') || document.querySelector('main') || document.body;
      if (targetParent) {
        breadcrumbEl = document.createElement('nav');
        breadcrumbEl.id = 'breadcrumb-container';
        breadcrumbEl.className = 'breadcrumb-nav';
        breadcrumbEl.setAttribute('aria-label', 'Breadcrumb Navigation');
        targetParent.insertBefore(breadcrumbEl, targetParent.firstChild);
      }
    } else {
      breadcrumbEl.className = 'breadcrumb-nav';
      breadcrumbEl.id = 'breadcrumb-container';
    }

    if (!breadcrumbEl) return;

    // 2. Build Breadcrumb Links HTML
    var homeIcon = window.Icons ? window.Icons.get('home') : '';
    var chevronRightIcon = window.Icons ? window.Icons.get('chevron-right') : '&gt;';
    var sep = ' <span class="breadcrumb-separator">' + chevronRightIcon + '</span> ';
    var courseTitleShort = courseRegistry.title ? courseRegistry.title.replace(' Curriculum', '').replace(' Language', '') : courseKey;

    var bHtml = '<a href="' + rootPrefix + 'index.html" class="breadcrumb-home">' + (homeIcon ? homeIcon + ' ' : '') + 'Home</a>' + sep;

    if (isRootIndex) {
      bHtml += '<a href="index.html">' + escapeHtml(courseTitleShort) + '</a>' + sep + '<span class="breadcrumb-current">Syllabus Overview</span>';
    } else {
      bHtml += '<a href="' + prefix + 'index.html">' + escapeHtml(courseTitleShort) + '</a>';
      if (pathSegments.length > 1) {
        var moduleFolderName = pathSegments[0];
        bHtml += sep + '<a href="' + prefix + moduleFolderName + '/index.html">' + escapeHtml(formatSegment(moduleFolderName)) + '</a>';
      }
      var currentTitle = getPageTitle();
      bHtml += sep + '<span class="breadcrumb-current">' + escapeHtml(currentTitle) + '</span>';
    }

    breadcrumbEl.innerHTML = bHtml;
  }

  function escapeHtml(str) {
    if (!str) return '';
    return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initCourseNavigation);
  } else {
    initCourseNavigation();
  }

  document.addEventListener('componentLoaded:breadcrumbs', function () {
    initCourseNavigation();
  });
})();
