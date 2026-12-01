/**
 * Smart Fuzzy Search Engine for Learn Coding
 * Features: Typo tolerance (Levenshtein distance), content snippet indexing,
 * relevance scoring, multi-word tokens, term highlighting, Ctrl+K shortcuts,
 * dynamic element delegation, and root prefix resolution.
 */
(function () {
  'use strict';

  let selectedIndex = -1;

  function getSearchInput() {
    return document.getElementById('search-input');
  }

  function getSearchResults() {
    return document.getElementById('search-results');
  }

  function getSearchContainer() {
    return document.getElementById('search-container');
  }

  function getSearchIndex() {
    return window.SEARCH_INDEX || [];
  }

  function getRootPrefix() {
    const scripts = document.getElementsByTagName('script');
    for (let i = 0; i < scripts.length; i++) {
      const src = scripts[i].getAttribute('src');
      if (src && src.includes('search.js')) {
        return src.replace(/assets\/js\/search\.js.*$/, '');
      }
    }
    return '';
  }

  function updateShortcutLabel() {
    const shortcutEl = document.getElementById('search-shortcut');
    if (shortcutEl) {
      const isMac = navigator.platform.toUpperCase().indexOf('MAC') >= 0;
      shortcutEl.textContent = isMac ? '⌘K' : 'Ctrl+K';
    }
  }

  // Calculate Levenshtein Distance for typo tolerance
  function levenshteinDistance(a, b) {
    if (a.length === 0) return b.length;
    if (b.length === 0) return a.length;
    const matrix = [];
    for (let i = 0; i <= b.length; i++) matrix[i] = [i];
    for (let j = 0; j <= a.length; j++) matrix[0][j] = j;

    for (let i = 1; i <= b.length; i++) {
      for (let j = 1; j <= a.length; j++) {
        if (b.charAt(i - 1) === a.charAt(j - 1)) {
          matrix[i][j] = matrix[i - 1][j - 1];
        } else {
          matrix[i][j] = Math.min(
            matrix[i - 1][j - 1] + 1, // substitution
            matrix[i][j - 1] + 1,     // insertion
            matrix[i - 1][j] + 1      // deletion
          );
        }
      }
    }
    return matrix[b.length][a.length];
  }

  // Check if token matches target string exactly or fuzzily (with typos)
  function matchToken(queryToken, text) {
    if (!queryToken || !text) return { matched: false, score: 0 };
    const textLower = text.toLowerCase();

    // Exact substring match
    if (textLower.includes(queryToken)) {
      return { matched: true, score: 20 };
    }

  // Check if token matches target string exactly or fuzzily (with typos)
  function matchToken(queryToken, text) {
    if (!queryToken || !text) return { matched: false, score: 0 };
    const textLower = text.toLowerCase();

    // Exact word boundary match (highest precision)
    const wordBoundaryRegex = new RegExp('\\b' + escapeRegExp(queryToken) + '\\b', 'i');
    if (wordBoundaryRegex.test(textLower)) {
      return { matched: true, score: 25 };
    }

    // Exact substring match
    if (textLower.indexOf(queryToken) !== -1) {
      return { matched: true, score: 18 };
    }

    // Split target text into words for fuzzy comparison
    const targetWords = textLower.split(/[^a-z0-9]+/);
    for (const word of targetWords) {
      if (!word || word.length < 2) continue;

      // Prefix match
      if (word.indexOf(queryToken) === 0) {
        return { matched: true, score: 15 };
      }

      // Fuzzy typo match (allow 1-2 edit distance)
      const maxDistance = queryToken.length > 5 ? 2 : (queryToken.length >= 3 ? 1 : 0);
      if (maxDistance > 0 && Math.abs(word.length - queryToken.length) <= maxDistance) {
        const dist = levenshteinDistance(queryToken, word);
        if (dist <= maxDistance) {
          return { matched: true, score: 10 - dist };
        }
      }
    }

    return { matched: false, score: 0 };
  }

  function getActiveCourse() {
    const sidebar = document.getElementById('sidebar');
    if (sidebar) {
      const courseAttr = sidebar.getAttribute('data-course');
      if (courseAttr) return courseAttr;
    }
    const path = window.location.pathname.replace(/\\/g, '/');
    const courses = ['Python', 'C', 'CPP', 'HTML', 'CSS', 'JS', 'Java', 'SQL', 'Git-and-GitHub'];
    for (let i = 0; i < courses.length; i++) {
      if (path.indexOf('/' + courses[i] + '/') !== -1) {
        return courses[i];
      }
    }
    return null;
  }

  function diversifyResults(scoredResults, activeCourse, maxResults) {
    if (!scoredResults || scoredResults.length === 0) return [];

    // Group scored results by course_id
    const byCourse = {};
    scoredResults.forEach(res => {
      const cid = res.item.course_id || 'Default';
      if (!byCourse[cid]) byCourse[cid] = [];
      byCourse[cid].push(res);
    });

    // Sort course tracks by top scoring item in that course
    const courseOrder = Object.keys(byCourse).sort((a, b) => {
      return byCourse[b][0].score - byCourse[a][0].score;
    });

    // Only force course diversification for courses with a strong match (Score >= 50)
    // This ensures title & filename matches take strict priority over snippet-only mentions
    const strongCourses = courseOrder.filter(cid => byCourse[cid][0].score >= 50);

    // Move active course to the front if present
    if (activeCourse && strongCourses.includes(activeCourse)) {
      const idx = strongCourses.indexOf(activeCourse);
      strongCourses.splice(idx, 1);
      strongCourses.unshift(activeCourse);
    }

    const finalMatches = [];
    const usedItems = new Set();

    // Pass 1: Pick top #1 item from each STRONG course track
    strongCourses.forEach(cid => {
      const topRes = byCourse[cid][0];
      finalMatches.push(topRes.item);
      usedItems.add(topRes.item);
    });

    // Pass 2: Fill remaining slots up to maxResults with highest scoring items overall
    for (let i = 0; i < scoredResults.length; i++) {
      if (finalMatches.length >= maxResults) break;
      const item = scoredResults[i].item;
      if (!usedItems.has(item)) {
        finalMatches.push(item);
        usedItems.add(item);
      }
    }

    return finalMatches.slice(0, maxResults);
  }

  // Smart relevance-based search query processor
  function performSearch(query) {
    const searchResults = getSearchResults();
    if (!searchResults) return;

    query = query.trim().toLowerCase();
    if (!query) {
      searchResults.style.display = 'none';
      searchResults.innerHTML = '';
      selectedIndex = -1;
      return;
    }

    const searchIndex = getSearchIndex();
    const queryTokens = query.split(/\s+/).filter(Boolean);
    const activeCourse = getActiveCourse();

    const scoredResults = [];

    searchIndex.forEach(item => {
      let totalScore = 0;
      let matchedTokensCount = 0;
      let titleOrFileMatched = false;

      // Active course bonus (+15 points)
      if (activeCourse && item.course_id && item.course_id.toLowerCase() === activeCourse.toLowerCase()) {
        totalScore += 15;
      }

      queryTokens.forEach(token => {
        let tokenMatched = false;
        let highestTokenScore = 0;

        // Match in Title
        const titleMatch = matchToken(token, item.title);
        if (titleMatch.matched) {
          tokenMatched = true;
          titleOrFileMatched = true;
          highestTokenScore = Math.max(highestTokenScore, titleMatch.score * 4);
        }

        // Match in File name
        const fileMatch = matchToken(token, item.file);
        if (fileMatch.matched) {
          tokenMatched = true;
          titleOrFileMatched = true;
          highestTokenScore = Math.max(highestTokenScore, fileMatch.score * 3);
        }

        // Match in Course name
        const courseMatch = matchToken(token, item.course);
        if (courseMatch.matched) {
          tokenMatched = true;
          highestTokenScore = Math.max(highestTokenScore, courseMatch.score * 1.5);
        }

        // Match in Lesson Snippet Content
        if (item.snippet) {
          const snippetMatch = matchToken(token, item.snippet);
          if (snippetMatch.matched) {
            tokenMatched = true;
            highestTokenScore = Math.max(highestTokenScore, snippetMatch.score);
          }
        }

        if (tokenMatched) {
          matchedTokensCount++;
          totalScore += highestTokenScore;
        }
      });

      // Major score bonus (+50 points) if query matches Title or Filename directly
      if (titleOrFileMatched) {
        totalScore += 50;
      }

      // Require all tokens or majority tokens to match
      const requiredMatches = queryTokens.length > 1 ? Math.ceil(queryTokens.length * 0.5) : 1;
      if (matchedTokensCount >= requiredMatches && totalScore > 0) {
        scoredResults.push({
          item: item,
          score: totalScore + (matchedTokensCount * 10)
        });
      }
    });

    // Sort by highest score first
    scoredResults.sort((a, b) => b.score - a.score);
          tokenMatched = true;
          highestTokenScore = Math.max(highestTokenScore, titleMatch.score * 3);
        }

        // Match in File name
        const fileMatch = matchToken(token, item.file);
        if (fileMatch.matched) {
          tokenMatched = true;
          highestTokenScore = Math.max(highestTokenScore, fileMatch.score * 2);
        }

        // Match in Course name
        const courseMatch = matchToken(token, item.course);
        if (courseMatch.matched) {
          tokenMatched = true;
          highestTokenScore = Math.max(highestTokenScore, courseMatch.score * 1.5);
        }

        // Match in Lesson Snippet Content
        if (item.snippet) {
          const snippetMatch = matchToken(token, item.snippet);
          if (snippetMatch.matched) {
            tokenMatched = true;
            highestTokenScore = Math.max(highestTokenScore, snippetMatch.score);
          }
        }

        if (tokenMatched) {
          matchedTokensCount++;
          totalScore += highestTokenScore;
        }
      });

      // Require all tokens or majority tokens to match
      const requiredMatches = queryTokens.length > 1 ? Math.ceil(queryTokens.length * 0.5) : 1;
      if (matchedTokensCount >= requiredMatches && totalScore > 0) {
        scoredResults.push({
          item: item,
          score: totalScore + (matchedTokensCount * 10)
        });
      }
    });

    // Sort by highest score first
    scoredResults.sort((a, b) => b.score - a.score);

    const diverseMatches = diversifyResults(scoredResults, activeCourse, 12);
    renderResults(diverseMatches, query);
  }

  // Render search results UI
  function renderResults(matches, query) {
    const searchResults = getSearchResults();
    if (!searchResults) return;

    selectedIndex = -1;
    if (matches.length === 0) {
      searchResults.innerHTML = `
        <div class="search-no-results">
          <span class="no-results-icon">🔍</span>
          <p>No lessons found for "<strong>${escapeHtml(query)}</strong>"</p>
          <span class="search-tip">Try searching by topic (e.g., C++, Python, Flexbox, Pointers, Arrays, SQL)</span>
        </div>
      `;
      searchResults.style.display = 'block';
      return;
    }

    const topMatches = matches.slice(0, 12);
    const rootPrefix = getRootPrefix();

    let html = `
      <div class="search-results-header">
        <span>Found Lessons (${matches.length})</span>
        <span class="search-nav-hint">Use ↑ ↓ to navigate, Enter to select</span>
      </div>
      <ul class="search-results-list" role="listbox">
    `;

    topMatches.forEach((item, index) => {
      const courseClass = item.course_id ? item.course_id.toLowerCase().replace(/[^a-z0-9_-]/g, '-') : 'default';
      const snippetPreview = item.snippet ? highlightText(item.snippet, query) : '';
      const itemUrl = rootPrefix + item.url;

      html += `
        <li class="search-result-item" data-index="${index}">
          <a href="${itemUrl}" class="search-result-link" tabIndex="-1">
            <div class="search-result-title-group">
              <span class="search-result-title">${highlightText(item.title, query)}</span>
              ${snippetPreview ? `<span class="search-result-snippet">${snippetPreview}</span>` : ''}
              <span class="search-result-file">${escapeHtml(item.file)}</span>
            </div>
            <span class="search-result-badge badge-${courseClass}">${escapeHtml(item.course)}</span>
          </a>
        </li>
      `;
    });

    html += `</ul>`;
    searchResults.innerHTML = html;
    searchResults.style.display = 'block';

    // Add click event listeners
    const resultItems = searchResults.querySelectorAll('.search-result-item');
    resultItems.forEach(item => {
      item.addEventListener('click', function (e) {
        const link = item.querySelector('a');
        if (link && link.href) {
          window.location.href = link.href;
        }
      });
      item.addEventListener('mouseenter', function () {
        setSelectedIndex(parseInt(item.getAttribute('data-index')));
      });
    });
  }

  // Highlight matched terms
  function highlightText(text, query) {
    if (!text) return '';
    const escapedText = escapeHtml(text);
    if (!query) return escapedText;

    const queryTokens = query.split(/\s+/).filter(Boolean);
    let pattern = queryTokens.map(t => escapeRegExp(t)).join('|');
    if (!pattern) return escapedText;

    const regex = new RegExp(`(${pattern})`, 'gi');
    return escapedText.replace(regex, '<mark class="search-highlight">$1</mark>');
  }

  function escapeHtml(str) {
    if (!str) return '';
    return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }

  function escapeRegExp(str) {
    return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  function setSelectedIndex(index) {
    const searchResults = getSearchResults();
    if (!searchResults) return;

    const items = searchResults.querySelectorAll('.search-result-item');
    items.forEach(i => i.classList.remove('selected'));
    selectedIndex = index;
    if (selectedIndex >= 0 && selectedIndex < items.length) {
      items[selectedIndex].classList.add('selected');
      items[selectedIndex].scrollIntoView({ block: 'nearest' });
    }
  }

  // Global Document-Level Event Delegation for Dynamic Search Elements
  document.addEventListener('focusin', function (e) {
    if (e.target && e.target.id === 'search-input') {
      updateShortcutLabel();
      if (e.target.value.trim().length > 0) {
        performSearch(e.target.value);
      }
    }
  });

  document.addEventListener('input', function (e) {
    if (e.target && e.target.id === 'search-input') {
      performSearch(e.target.value);
    }
  });

  document.addEventListener('keydown', function (e) {
    // 1. Navigation within active search results when focusing search input
    if (e.target && e.target.id === 'search-input') {
      const searchResults = getSearchResults();
      if (searchResults) {
        const items = searchResults.querySelectorAll('.search-result-item');
        if (items.length > 0) {
          if (e.key === 'ArrowDown') {
            e.preventDefault();
            const nextIndex = selectedIndex < items.length - 1 ? selectedIndex + 1 : 0;
            setSelectedIndex(nextIndex);
            return;
          } else if (e.key === 'ArrowUp') {
            e.preventDefault();
            const prevIndex = selectedIndex > 0 ? selectedIndex - 1 : items.length - 1;
            setSelectedIndex(prevIndex);
            return;
          } else if (e.key === 'Enter') {
            if (selectedIndex >= 0 && selectedIndex < items.length) {
              e.preventDefault();
              const activeLink = items[selectedIndex].querySelector('a');
              if (activeLink && activeLink.href) {
                window.location.href = activeLink.href;
              }
              return;
            }
          }
        }
      }
    }

    // 2. Global Keyboard Shortcuts (Ctrl+K or /)
    const searchInput = getSearchInput();
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (searchInput) {
        searchInput.focus();
        searchInput.select();
      }
    } else if (e.key === '/' && document.activeElement !== searchInput && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
      e.preventDefault();
      if (searchInput) {
        searchInput.focus();
        searchInput.select();
      }
    } else if (e.key === 'Escape') {
      const searchResults = getSearchResults();
      if (searchResults) {
        searchResults.style.display = 'none';
      }
      if (searchInput && document.activeElement === searchInput) {
        searchInput.blur();
      }
    }
  });

  // Hide search results when clicking outside
  document.addEventListener('click', function (e) {
    const searchContainer = getSearchContainer();
    const searchResults = getSearchResults();
    if (searchContainer && searchResults && !searchContainer.contains(e.target)) {
      searchResults.style.display = 'none';
    }
  });

  // Initialize shortcut label if element is present on load
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', updateShortcutLabel);
  } else {
    updateShortcutLabel();
  }
})();
