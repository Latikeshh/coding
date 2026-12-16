/**
 * Enterprise Component Loader Engine - Learn Coding Developer Hub
 * Dynamically loads and injects modular HTML components from _components/
 * Handles automatic rootPrefix resolution, component loading, and icon hydration.
 */
(function () {
  'use strict';

  function getRootPrefix() {
    var path = window.location.pathname.replace(/\\/g, '/');
    var parts = path.split('/').filter(Boolean);
    var knownCourses = ['c', 'cpp', 'html', 'css', 'js', 'python', 'java', 'sql', 'mongodb', 'git-and-github', '_pages'];
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i].toLowerCase();
      if (knownCourses.indexOf(p) !== -1) {
        var depth = parts.length - i - 1;
        return depth > 0 ? '../'.repeat(depth) : './';
      }
    }
    return './';
  }

  function loadComponent(containerId, componentFile, callback) {
    var container = document.getElementById(containerId) || document.querySelector('.' + containerId);
    if (!container) return;

    var rootPrefix = getRootPrefix();
    var componentUrl = rootPrefix + '_components/' + componentFile;

    var xhr = new XMLHttpRequest();
    xhr.open('GET', componentUrl, true);
    xhr.onreadystatechange = function () {
      if (xhr.readyState === 4 && xhr.status === 200) {
        var rawHtml = xhr.responseText;
        var processedHtml = rawHtml.replace(/\{\{ROOT_PREFIX\}\}/g, rootPrefix);
        container.innerHTML = processedHtml;

        if (window.Icons && typeof window.Icons.replaceOnDOM === 'function') {
          window.Icons.replaceOnDOM(container);
        }

        var eventName = 'componentLoaded:' + componentFile.replace('.html', '');
        document.dispatchEvent(new CustomEvent(eventName, { detail: { container: container, file: componentFile } }));

        if (typeof callback === 'function') {
          callback(container);
        }
      }
    };
    xhr.send();
  }

  function ensureIconsLoaded(callback) {
    if (window.Icons && typeof window.Icons.replaceOnDOM === 'function') {
      callback();
      return;
    }
    var rootPrefix = getRootPrefix();
    var script = document.createElement('script');
    script.src = rootPrefix + 'assets/js/icons.js';
    script.onload = callback;
    script.onerror = callback;
    document.head.appendChild(script);
  }

  function initAllComponents() {
    ensureIconsLoaded(function () {
      loadComponent('navbar-container', 'navbar.html');
      loadComponent('breadcrumb-container', 'breadcrumbs.html');

      // Only load sidebar.html if sidebar does NOT have data-course (let sidebar.js handle course sidebars)
      var sidebarEl = document.getElementById('sidebar');
      if (sidebarEl && !sidebarEl.getAttribute('data-course')) {
        loadComponent('sidebar', 'sidebar.html');
      }
    });
  }

  window.ComponentLoader = {
    getRootPrefix: getRootPrefix,
    loadComponent: loadComponent,
    init: initAllComponents
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initAllComponents);
  } else {
    initAllComponents();
  }
})();
