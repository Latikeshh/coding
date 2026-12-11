/**
 * Course Registry Metadata - Learn Coding Developer Hub
 * Centralized Visual Metadata for All 9 Course Tracks
 */
(function () {
  'use strict';

  function getIcon(key) {
    if (window.Icons && typeof window.Icons.get === 'function') {
      var svg = window.Icons.get(key);
      if (svg) return svg;
    }
    return '';
  }

  window.COURSE_REGISTRY = {
    CSS: {
      title: "CSS3 Curriculum",
      badge: "32 Modules",
      get icon() { return getIcon('css'); },
      accent: "#38bdf8",
      description: "Cascading Style Sheets, Box Model, Flexbox, CSS Grid, Container Queries & Modern CSS."
    },
    C: {
      title: "C Language",
      badge: "24 Modules",
      get icon() { return getIcon('c'); },
      accent: "#60a5fa",
      description: "ISO C11, Pointers, Memory Management, Structs, Unions & Systems Programming."
    },
    CPP: {
      title: "C++ Curriculum",
      badge: "23 Modules",
      get icon() { return getIcon('cpp'); },
      accent: "#f43f5e",
      description: "Modern C++, OOP, Smart Pointers, STL Containers, Templates & Multithreading."
    },
    HTML: {
      title: "HTML5 Curriculum",
      badge: "32 Modules",
      get icon() { return getIcon('html'); },
      accent: "#f97316",
      description: "HTML5 Documents, Semantic Tags, Forms, Multimedia & Web Accessibility."
    },
    JS: {
      title: "JavaScript Curriculum",
      badge: "20 Modules",
      get icon() { return getIcon('js'); },
      accent: "#eab308",
      description: "ES6+ Syntax, Closures, DOM Manipulation, Async/Await & Event Engine."
    },
    Python: {
      title: "Python 3 Curriculum",
      badge: "40 Modules",
      get icon() { return getIcon('python'); },
      accent: "#3b82f6",
      description: "Python 3 Syntax, Data Structures, OOP, Generators, Type Hints & Asyncio."
    },
    Java: {
      title: "Java SE Curriculum",
      badge: "24 Modules",
      get icon() { return getIcon('java'); },
      accent: "#ef4444",
      description: "Java SE Architecture, Object-Oriented Design, Collections, Streams API & I/O."
    },
    SQL: {
      title: "SQL Database Curriculum",
      badge: "30 Modules",
      get icon() { return getIcon('sql'); },
      accent: "#a855f7",
      description: "Relational Databases, Queries, Joins, Aggregations, CTEs & Window Functions."
    },
    MongoDB: {
      title: "MongoDB Curriculum",
      badge: "20 Modules",
      get icon() { return getIcon('mongodb'); },
      accent: "#10b981",
      description: "NoSQL & Document Databases, WiredTiger, CRUD, Schemas, Aggregation, Replica Sets & Sharding."
    },
    "Git-and-GitHub": {
      title: "Git & GitHub Curriculum",
      badge: "30 Modules",
      get icon() { return getIcon('git-and-github'); },
      accent: "#f97316",
      description: "Distributed Version Control, Branching, Merging, Rebase, Pull Requests & CI/CD."
    },
    "_pages": {
      title: "Community & Guides",
      badge: "Hub",
      get icon() { return getIcon('globe'); },
      accent: "#38bdf8",
      description: "Contributors Hall of Fame, Step-by-Step Contribution Guides & Open Source Hub."
    }
  };
})();
