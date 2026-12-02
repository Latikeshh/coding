/**
 * Component Loader Engine - Learn Coding Developer Hub
 * Dynamically loads and injects modular HTML components (components/sidebar.html, components/breadcrumbs.html).
 */
(function () {
  'use strict';

  function getRootPrefix() {
    var path = window.location.pathname.replace(/\\/g, '/');
    var parts = path.split('/').filter(Boolean);
    var courses = ['Python', 'C', 'CPP', 'HTML', 'CSS', 'JS', 'Java', 'SQL', 'Git-and-GitHub'];
    for (var i = 0; i < parts.length; i++) {
      if (courses.indexOf(parts[i]) !== -1) {
        var depth = parts.length - i - 1;
        return '../'.repeat(depth + 1);
      }
    }
    return './';
  }

  function loadComponent(containerId, componentFile, callback) {
    var container = document.getElementById(containerId) || document.querySelector('.' + containerId);
    if (!container) return;

    var rootPrefix = getRootPrefix();
    var componentUrl = rootPrefix + 'components/' + componentFile;

    var xhr = new XMLHttpRequest();
    xhr.open('GET', componentUrl, true);
    xhr.onreadystatechange = function () {
      if (xhr.readyState === 4 && xhr.status === 200) {
        container.innerHTML = xhr.responseText;
        if (typeof callback === 'function') {
          callback(container);
        }
      }
    };
    xhr.send();
  }

  function initComponents() {
    loadComponent('sidebar-container', 'sidebar.html');
    loadComponent('breadcrumb-container', 'breadcrumbs.html');
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initComponents);
  } else {
    initComponents();
  }
})();
