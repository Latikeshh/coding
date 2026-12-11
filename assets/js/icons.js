/**
 * Universal SVG Icon Registry & Helper Engine - Learn Coding Developer Hub
 * Provides clean, theme-aware, scalable SVG vectors for all UI controls, course badges, and section headings.
 * Refactored for performance, TreeWalker DOM text-traversal, security, and immutability.
 */
(function () {
  'use strict';

  var isInitialized = false;

  // Internal Immutable SVG Registry
  var SVG_REGISTRY = Object.freeze({
    // 1. UI & Navigation Icons
    'brand': '<svg class="svg-icon icon-brand" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line><polyline points="7 8 10 11 7 14"></polyline><line x1="13" y1="14" x2="17" y2="14"></line></svg>',
    'search': '<svg class="svg-icon icon-search" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>',
    'menu': '<svg class="svg-icon icon-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>',
    'arrow-left': '<svg class="svg-icon icon-arrow-left" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>',
    'chevron-down': '<svg class="svg-icon icon-chevron-down" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>',
    'chevron-right': '<svg class="svg-icon icon-chevron-right" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="9 18 15 12 9 6"></polyline></svg>',
    'home': '<svg class="svg-icon icon-home" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><polyline points="9 22 9 12 15 12 15 22"></polyline></svg>',
    'bullet': '<svg class="svg-icon icon-bullet" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="12" r="4"></circle></svg>',
    'github': '<svg class="svg-icon icon-github" height="20" width="20" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.28.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"></path></svg>',

    // 2. Technology Curriculum Badge Icons
    'c': '<svg class="svg-icon icon-tech icon-c" viewBox="0 0 24 24" aria-hidden="true"><path fill="#00599C" d="M12 2L2 7v10l10 5 10-5V7L12 2z"/><path fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" d="M15 9.5a3.5 3.5 0 1 0 0 5"/></svg>',
    'cpp': '<svg class="svg-icon icon-tech icon-cpp" viewBox="0 0 24 24" aria-hidden="true"><path fill="#00599C" d="M12 2L2 7v10l10 5 10-5V7L12 2z"/><path fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M10 9.5a3 3 0 1 0 0 5M13.5 12h3M15 10.5v3M18 12h3M19.5 10.5v3"/></svg>',
    'html': '<svg class="svg-icon icon-tech icon-html" viewBox="0 0 24 24" aria-hidden="true"><path fill="#E34F26" d="M1.5 0h21l-1.91 21.563L11.97 24l-8.564-2.438L1.5 0z"/><path fill="#EF652A" d="M12 2.188v19.607l6.873-1.958 1.62-17.649H12z"/><path fill="#FFFFFF" d="M8.531 9.75l-.232-2.625h10.428l.232-2.625H5.438l.696 7.875h8.929l-.366 4.125-2.727.75-2.728-.75-.174-1.875H6.442l.348 3.938 5.18 1.423 5.18-1.423.714-8.063H8.531z"/></svg>',
    'css': '<svg class="svg-icon icon-tech icon-css" viewBox="0 0 24 24" aria-hidden="true"><path fill="#1572B6" d="M1.5 0h21l-1.91 21.563L11.97 24l-8.564-2.438L1.5 0z"/><path fill="#33A9DC" d="M12 2.188v19.607l6.873-1.958 1.62-17.649H12z"/><path fill="#FFFFFF" d="M15.656 14.625l.482-5.438H5.66l.232 2.625h7.625l-.25 2.813-1.297.352-1.3-.352-.083-.938H7.957l.214 2.408 3.799 1.053 3.799-1.053.886-9.917H5.212L4.748 1.875h14.504l-.232 2.625H7.139l.232 2.625h11.758z"/></svg>',
    'js': '<svg class="svg-icon icon-tech icon-js" viewBox="0 0 24 24" aria-hidden="true"><rect width="24" height="24" rx="3" fill="#F7DF1E"/><path fill="#000000" d="M12.75 18.375c.375.625.938.938 1.75.938.813 0 1.313-.375 1.313-1.063 0-.688-.438-.938-1.375-1.313l-.5-.25c-1.438-.563-2.313-1.313-2.313-2.75 0-1.688 1.313-2.875 3.313-2.875 1.313 0 2.375.438 3.063 1.563l-1.375.875c-.375-.625-.875-.875-1.625-.875-.75 0-1.188.375-1.188.875 0 .563.375.813 1.25 1.188l.5.25c1.625.688 2.5 1.375 2.5 2.875 0 1.813-1.438 3.063-3.625 3.063-1.688 0-2.813-.688-3.5-1.938l1.438-.875zM6 18.25c.313.5.75.813 1.375.813.625 0 1.063-.25 1.063-1.25V11.25h1.875v6.563c0 2.063-1.188 3.063-2.938 3.063-1.375 0-2.313-.625-2.813-1.813L6 18.25z"/></svg>',
    'python': '<svg class="svg-icon icon-tech icon-python" viewBox="0 0 24 24" aria-hidden="true"><path fill="#3776AB" d="M11.91 0c-5.74 0-5.38 2.49-5.38 2.49v2.58h5.48v.83H4.37S0 5.43 0 11.23c0 5.8 3.8 5.6 3.8 5.6h2.27v-3.21s-.12-3.84 3.77-3.84h6.47s3.65.06 3.65-3.53V2.49S20.32 0 11.91 0zm-2.9 1.57a1.04 1.04 0 1 1 0 2.08 1.04 1.04 0 0 1 0-2.08z"/><path fill="#FFD43B" d="M12.09 24c5.74 0 5.38-2.49 5.38-2.49v-2.58h-5.48v-.83h7.64s4.37.47 4.37-5.33c0-5.8-3.8-5.6-3.8-5.6h-2.27v3.21s.12 3.84-3.77 3.84H7.71s-3.65-.06-3.65 3.53v3.78s-.36 2.49 8.05 2.49zm2.9-1.57a1.04 1.04 0 1 1 0-2.08 1.04 1.04 0 0 1 0 2.08z"/></svg>',
    'java': '<svg class="svg-icon icon-tech icon-java" viewBox="0 0 24 24" aria-hidden="true"><path fill="#5382A1" d="M8.851 18.56s-.917.534.653.714c1.902.218 2.874.187 4.969-.211 0 0 .552.346 1.321.646-4.699 2.013-10.633-.118-6.943-1.149M8.276 15.933s-1.028.761.542.924c2.032.209 3.636.227 6.413-.308 0 0 .384.389.987.602-5.679 1.661-12.007.13-7.942-1.218M19.33 20.504s.679.559-.747.991c-2.712.822-11.288 1.069-13.669.033-.856-.373.75-.89 1.254-.998.527-.114.828-.093.828-.093-.953-.671-6.156 1.317-2.643 1.887 9.58 1.553 17.462-.7 14.977-1.82M9.292 13.21s-4.362 1.036-1.544 1.412c1.189.159 3.561.123 5.77-.062 1.806-.152 3.618-.477 3.618-.477s-.637.272-1.098.587c-4.429 1.165-12.986.623-10.522-.568 2.082-1.006 3.776-.892 3.776-.892M17.116 17.584c4.503-2.34 2.421-4.589.968-4.285-.355.074-.515.138-.515.138s.132-.207.385-.297c2.875-1.011 5.086 2.981-.928 4.562 0-.001.07-.062.09-.118M9.734 23.924c4.322.277 10.959-.153 11.116-2.198 0 0-.302.775-3.572 1.391-3.688.694-8.239.613-10.937.168 0-.001.553.457 3.393.639"/><path fill="#E76F00" d="M13.116 11.475c1.158 1.333-.304 2.533-.304 2.533s2.939-1.518 1.589-3.418c-1.261-1.772-2.228-2.652 3.007-5.688 0-.001-8.216 2.051-4.292 6.573M14.401 0s2.494 2.494-2.365 6.33c-3.896 3.077-.888 4.832-.001 6.836-2.274-2.053-3.943-3.858-2.824-5.539 1.644-2.469 6.197-3.665 5.19-7.627"/></svg>',
    'sql': '<svg class="svg-icon icon-tech icon-sql" viewBox="0 0 24 24" aria-hidden="true"><ellipse cx="12" cy="5" rx="9" ry="3" fill="#00758F"/><path fill="none" stroke="#00758F" stroke-width="2" d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/></svg>',
    'mongodb': '<svg class="svg-icon icon-tech icon-mongodb" viewBox="0 0 32 32" aria-hidden="true"><path fill="#00ED64" d="M16.4 2.1c-.2-.3-.6-.3-.8 0C12.3 6.8 9 11.4 9 16.8c0 4.5 2.7 8.3 6.5 9.9l.5 3.2h.9l.5-3.2c3.8-1.6 6.5-5.4 6.5-9.9 0-5.4-3.3-10-6.6-14.7z"/><path fill="#00684A" d="M16 2.1v24.6l.5 3.2h.9l.5-3.2c3.8-1.6 6.5-5.4 6.5-9.9 0-5.4-3.3-10-6.6-14.7-.1-.2-.5-.2-.8 0z"/></svg>',
    'git': '<svg class="svg-icon icon-tech icon-git" viewBox="0 0 24 24" aria-hidden="true"><path fill="#F05032" d="M23.546 10.93L13.067.452c-.604-.603-1.582-.603-2.188 0L8.708 2.627l2.76 2.76c.645-.215 1.379-.07 1.889.441.516.515.661 1.258.438 1.9l2.658 2.66c.645-.223 1.387-.078 1.9.435.721.72.721 1.884 0 2.604-.719.719-1.881.719-2.6 0-.539-.541-.674-1.337-.404-1.996L12.86 8.955v6.525c.176.086.342.203.488.348.713.721.713 1.883 0 2.6-.719.721-1.889.721-2.609 0-.719-.719-.719-1.879 0-2.598.182-.18.387-.316.605-.406V8.835c-.218-.09-.423-.226-.605-.406-.521-.521-.662-1.268-.426-1.916L7.52 3.816.452 10.884c-.604.604-.604 1.582 0 2.188l10.48 10.478c.604.604 1.582.604 2.186 0l10.428-10.428c.604-.603.604-1.581 0-2.192z"/></svg>',
    'git-and-github': '<svg class="svg-icon icon-tech icon-git" viewBox="0 0 24 24" aria-hidden="true"><path fill="#F05032" d="M23.546 10.93L13.067.452c-.604-.603-1.582-.603-2.188 0L8.708 2.627l2.76 2.76c.645-.215 1.379-.07 1.889.441.516.515.661 1.258.438 1.9l2.658 2.66c.645-.223 1.387-.078 1.9.435.721.72.721 1.884 0 2.604-.719.719-1.881.719-2.6 0-.539-.541-.674-1.337-.404-1.996L12.86 8.955v6.525c.176.086.342.203.488.348.713.721.713 1.883 0 2.6-.719.721-1.889.721-2.609 0-.719-.719-.719-1.879 0-2.598.182-.18.387-.316.605-.406V8.835c-.218-.09-.423-.226-.605-.406-.521-.521-.662-1.268-.426-1.916L7.52 3.816.452 10.884c-.604.604-.604 1.582 0 2.188l10.48 10.478c.604.604 1.582.604 2.186 0l10.428-10.428c.604-.603.604-1.581 0-2.192z"/></svg>',

    // 3. Section Heading Icons
    'book': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg>',
    'target': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="6"></circle><circle cx="12" cy="12" r="2"></circle></svg>',
    'gear': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>',
    'syntax': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line></svg>',
    'branch': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><line x1="6" y1="3" x2="6" y2="15"></line><circle cx="18" cy="6" r="3"></circle><circle cx="6" cy="18" r="3"></circle><path d="M18 9a9 9 0 0 1-9 9"></path></svg>',
    'beginner': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><polyline points="16 18 22 12 16 6"></polyline><polyline points="8 6 2 12 8 18"></polyline></svg>',
    'intermediate': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><polyline points="16 18 22 12 16 6"></polyline><polyline points="8 6 2 12 8 18"></polyline></svg>',
    'advanced': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><polyline points="16 18 22 12 16 6"></polyline><polyline points="8 6 2 12 8 18"></polyline></svg>',
    'explanation': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>',
    'terminal': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="8" y1="21" x2="16" y2="21"></line><line x1="12" y1="17" x2="12" y2="21"></line></svg>',
    'warning': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>',
    'pin': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21.41 11.58l-9-9a2 2 0 0 0-2.83 0l-9 9a2 2 0 0 0 0 2.83l9 9a2 2 0 0 0 2.83 0l9-9a2 2 0 0 0 0-2.83z"></path><circle cx="12" cy="12" r="2"></circle></svg>',
    'globe': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><line x1="2" y1="12" x2="22" y2="12"></line><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path></svg>',
    'question': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>',
    'rocket': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"></path><path d="M12 15l-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-3.05 11a22.35 22.35 0 0 1-3.95 2z"></path></svg>',
    'compass': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><polygon points="12 2 19 21 12 17 5 21 12 2"></polygon></svg>',
    'library': '<svg class="svg-icon icon-section" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg>'
  });

  // Course URL Path Detection Mapping System
  var COURSE_PATH_MAP = [
    { key: 'c', regex: /(\/c\/|^c\/|c\/index\.html)/i },
    { key: 'cpp', regex: /(\/cpp\/|^cpp\/|cpp\/index\.html)/i },
    { key: 'html', regex: /(\/html\/|^html\/|html\/index\.html)/i },
    { key: 'css', regex: /(\/css\/|^css\/|css\/index\.html)/i },
    { key: 'js', regex: /(\/js\/|^js\/|js\/index\.html)/i },
    { key: 'python', regex: /(\/python\/|^python\/|python\/index\.html)/i },
    { key: 'java', regex: /(\/java\/|^java\/|java\/index\.html)/i },
    { key: 'sql', regex: /(\/sql\/|^sql\/|sql\/index\.html)/i },
    { key: 'mongodb', regex: /(\/mongodb\/|^mongodb\/|mongodb\/index\.html)/i },
    { key: 'git-and-github', regex: /(\/git-and-github\/|^git-and-github\/|git-and-github\/index\.html|\/git\/)/i }
  ];

  // Emoji to Section Icon Name Map
  var EMOJI_ICON_MAP = {
    '📖': 'book',
    '🎯': 'target',
    '⚙️': 'gear',
    '⚙': 'gear',
    '📝': 'syntax',
    '🔀': 'branch',
    '🌱': 'beginner',
    '🌼': 'intermediate',
    '🌲': 'advanced',
    '🔍': 'explanation',
    '💻': 'terminal',
    '⚠️': 'warning',
    '📌': 'pin',
    '🌐': 'globe',
    '❓': 'question',
    '🚀': 'rocket',
    '🧭': 'compass',
    '📚': 'library'
  };

  var EMOJI_REGEX = /[📖🎯⚙️⚙📝🔀🌱🌼🌲🔍💻⚠️📌🌐❓🚀🧭📚]/;

  /**
   * Safely returns SVG string by icon name.
   */
  function getIcon(name, fallback) {
    if (!name) return fallback || '';
    var key = String(name).toLowerCase().replace(/[^a-z0-9_-]/g, '');
    return SVG_REGISTRY[key] || fallback || '';
  }

  /**
   * Safely creates an SVG DOM Element without string injection.
   */
  function createIcon(name, options) {
    var svgString = getIcon(name);
    if (!svgString) return null;

    var container = document.createElement('div');
    container.innerHTML = svgString.trim();
    var svgEl = container.querySelector('svg');
    if (!svgEl) return null;

    if (options && typeof options === 'object') {
      if (options.className) {
        svgEl.setAttribute('class', options.className);
      }
      if (options.width) {
        svgEl.setAttribute('width', options.width);
      }
      if (options.height) {
        svgEl.setAttribute('height', options.height);
      }
      if (options.ariaHidden !== undefined) {
        svgEl.setAttribute('aria-hidden', String(options.ariaHidden));
      }
    }
    return svgEl;
  }

  /**
   * Detects course tech key from normalized URL string.
   */
  function detectTechKeyFromUrl(url) {
    if (!url) return null;
    var normUrl = String(url).toLowerCase().replace(/\\/g, '/');
    for (var i = 0; i < COURSE_PATH_MAP.length; i++) {
      if (COURSE_PATH_MAP[i].regex.test(normUrl)) {
        return COURSE_PATH_MAP[i].key;
      }
    }
    return null;
  }

  /**
   * Replaces emoji text in a text node cleanly without re-parsing innerHTML.
   */
  function replaceEmojiTextNode(textNode) {
    var val = textNode.nodeValue;
    if (!val || !EMOJI_REGEX.test(val)) return;

    var parent = textNode.parentNode;
    if (!parent) return;

    // Check if parent is inside pre, code, script, style, textarea, noscript, or contenteditable
    var parentTag = parent.tagName ? parent.tagName.toLowerCase() : '';
    if (['script', 'style', 'code', 'pre', 'textarea', 'noscript'].indexOf(parentTag) !== -1 || parent.isContentEditable) {
      return;
    }
    if (parent.closest && parent.closest('code, pre, script, style, textarea, noscript')) {
      return;
    }

    var match = val.match(EMOJI_REGEX);
    if (!match) return;

    var emojiChar = match[0];
    var iconName = EMOJI_ICON_MAP[emojiChar];
    if (!iconName) return;

    var index = val.indexOf(emojiChar);
    var beforeText = val.substring(0, index);
    var afterText = val.substring(index + emojiChar.length);

    var fragment = document.createDocumentFragment();
    if (beforeText) {
      fragment.appendChild(document.createTextNode(beforeText));
    }

    var svgNode = createIcon(iconName);
    if (svgNode) {
      fragment.appendChild(svgNode);
      fragment.appendChild(document.createTextNode(' '));
    }

    if (afterText) {
      var remainingTextNode = document.createTextNode(afterText);
      fragment.appendChild(remainingTextNode);
    }

    parent.replaceChild(fragment, textNode);

    // Recursively process remaining text node if it contains additional emojis
    if (afterText && EMOJI_REGEX.test(afterText)) {
      var nextNode = fragment.lastChild;
      if (nextNode && nextNode.nodeType === 3) {
        replaceEmojiTextNode(nextNode);
      }
    }
  }

  var HEADING_SECTION_MAP = [
    { name: 'book', regex: /\b(definition|overview|introduction|concept|basics|about)\b/i },
    { name: 'target', regex: /\b(why|purpose|importance|use case|benefits)\b/i },
    { name: 'gear', regex: /\b(how|working|mechanism|enabling|setup|installation|execution|pipeline)\b/i },
    { name: 'syntax', regex: /\b(syntax|structure|declaration|signature|prototype)\b/i },
    { name: 'beginner', regex: /\b(example|examples|usage|demo|sample|code)\b/i },
    { name: 'explanation', regex: /\b(explanation|breakdown|analysis|deep dive|understanding)\b/i },
    { name: 'terminal', regex: /\b(output|console|result|terminal|run)\b/i },
    { name: 'warning', regex: /\b(pitfall|pitfalls|warning|risk|caution|avoid|error|gotcha)\b/i },
    { name: 'pin', regex: /\b(rule|rules|guideline|takeaway|key|best practice|summary)\b/i },
    { name: 'globe', regex: /\b(language|multilingual|translation|hindi|english|marathi|hinglish)\b/i },
    { name: 'question', regex: /\b(quiz|question|challenge|exercise|practice|faq)\b/i },
    { name: 'compass', regex: /\b(roadmap|navigation|explore|track|curriculum|reference|documentation)\b/i }
  ];

  function hydrateHeadings(root) {
    var headings = root.querySelectorAll('h1, h2, h3, h4, h5, h6, summary');
    for (var i = 0; i < headings.length; i++) {
      var heading = headings[i];
      if (!heading.querySelector('svg') && !heading.querySelector('[data-icon]')) {
        var text = heading.textContent || '';
        for (var j = 0; j < HEADING_SECTION_MAP.length; j++) {
          var rule = HEADING_SECTION_MAP[j];
          if (rule.regex.test(text)) {
            var svgNode = createIcon(rule.name);
            if (svgNode) {
              heading.insertBefore(svgNode, heading.firstChild);
              if (heading.firstChild === svgNode && svgNode.nextSibling && svgNode.nextSibling.nodeType === 3) {
                if (!/^\s/.test(svgNode.nextSibling.nodeValue)) {
                  svgNode.nextSibling.nodeValue = ' ' + svgNode.nextSibling.nodeValue;
                }
              }
            }
            break;
          }
        }
      }
    }
  }

  /**
   * Safe TreeWalker-based DOM Replacement Engine.
   */
  function replaceOnDOM(context) {
    if (typeof document === 'undefined') return;
    var root = context || document;

    // 0. Process all explicit data-icon placeholder elements
    var dataIconEls = root.querySelectorAll('[data-icon]');
    for (var d = 0; d < dataIconEls.length; d++) {
      var iconEl = dataIconEls[d];
      var iconName = iconEl.getAttribute('data-icon');
      if (iconName) {
        var svgNode = createIcon(iconName);
        if (svgNode) {
          iconEl.innerHTML = '';
          iconEl.appendChild(svgNode);
        }
      }
    }

    // 1. Process Container Icon Wrappers (.brand-logo, .hamburger-icon, .search-icon, .nav-icon, .tech-pill)
    var brandLogos = root.querySelectorAll('.brand-logo');
    for (var b = 0; b < brandLogos.length; b++) {
      if (!brandLogos[b].querySelector('svg')) {
        var brandSvg = createIcon('brand');
        if (brandSvg) {
          brandLogos[b].innerHTML = '';
          brandLogos[b].appendChild(brandSvg);
        }
      }
    }

    var hamburgerIcons = root.querySelectorAll('.hamburger-icon');
    for (var h = 0; h < hamburgerIcons.length; h++) {
      if (!hamburgerIcons[h].querySelector('svg')) {
        var menuSvg = createIcon('menu');
        if (menuSvg) {
          hamburgerIcons[h].innerHTML = '';
          hamburgerIcons[h].appendChild(menuSvg);
        }
      }
    }

    var searchIcons = root.querySelectorAll('.search-icon');
    for (var s = 0; s < searchIcons.length; s++) {
      if (!searchIcons[s].querySelector('svg')) {
        var searchSvg = createIcon('search');
        if (searchSvg) {
          searchIcons[s].innerHTML = '';
          searchIcons[s].appendChild(searchSvg);
        }
      }
    }

    var navIcons = root.querySelectorAll('.nav-icon');
    for (var n = 0; n < navIcons.length; n++) {
      var iconNode = navIcons[n];
      var link = iconNode.closest('a');
      var href = link ? (link.getAttribute('href') || '').toLowerCase() : '';
      var techKey = detectTechKeyFromUrl(href);
      if (techKey) {
        var techSvg = createIcon(techKey);
        if (techSvg) {
          iconNode.innerHTML = '';
          iconNode.appendChild(techSvg);
        }
      }
    }

    var techPills = root.querySelectorAll('.tech-pill');
    for (var p = 0; p < techPills.length; p++) {
      var pill = techPills[p];
      var svgInPill = pill.querySelector('svg');
      if (svgInPill) {
        var cls = svgInPill.getAttribute('class') || '';
        var match = cls.match(/icon-(c|cpp|html|css|js|python|java|sql|mongodb|git|git-and-github)\b/i);
        if (match) {
          var key = match[1].toLowerCase();
          if (key === 'git') key = 'git-and-github';
          var newSvg = createIcon(key);
          if (newSvg) {
            svgInPill.parentNode.replaceChild(newSvg, svgInPill);
          }
        }
      }
    }

    // 2. Hydrate Section Headings without hardcoded inline SVGs
    hydrateHeadings(root);

    // 3. Safe TreeWalker Text Traversal for Emojis
    if (document.createTreeWalker) {
      var walker = document.createTreeWalker(
        root,
        NodeFilter.SHOW_TEXT,
        {
          acceptNode: function (node) {
            if (!node || !node.nodeValue) return NodeFilter.FILTER_SKIP;
            var p = node.parentElement;
            if (!p) return NodeFilter.FILTER_SKIP;
            var tag = p.tagName ? p.tagName.toLowerCase() : '';
            if (['script', 'style', 'code', 'pre', 'textarea', 'noscript'].indexOf(tag) !== -1 || p.isContentEditable) {
              return NodeFilter.FILTER_REJECT;
            }
            if (p.closest && p.closest('code, pre, script, style, textarea, noscript')) {
              return NodeFilter.FILTER_REJECT;
            }
            if (EMOJI_REGEX.test(node.nodeValue)) {
              return NodeFilter.FILTER_ACCEPT;
            }
            return NodeFilter.FILTER_SKIP;
          }
        },
        false
      );

      var nodesToProcess = [];
      while (walker.nextNode()) {
        nodesToProcess.push(walker.currentNode);
      }

      for (var i = 0; i < nodesToProcess.length; i++) {
        replaceEmojiTextNode(nodesToProcess[i]);
      }
    }
  }

  /**
   * Idempotent Initialization
   */
  function initializeIcons() {
    if (isInitialized) return;
    isInitialized = true;
    replaceOnDOM();
  }

  // Create Read-Only Compatibility Proxy/Getter for Icons.map
  var mapProxy = {};
  if (typeof Object.defineProperty === 'function') {
    Object.defineProperty(mapProxy, 'map', {
      get: function () {
        return Object.freeze(Object.assign({}, SVG_REGISTRY));
      },
      enumerable: true,
      configurable: false
    });
  }

  // Export Public Immutably Sealed API
  var IconsAPI = {
    get: getIcon,
    create: createIcon,
    replaceOnDOM: replaceOnDOM,
    init: initializeIcons
  };

  if (typeof Object.defineProperty === 'function') {
    Object.defineProperty(IconsAPI, 'map', {
      get: function () {
        return Object.freeze(Object.assign({}, SVG_REGISTRY));
      },
      enumerable: true,
      configurable: false
    });
  } else {
    IconsAPI.map = SVG_REGISTRY;
  }

  window.Icons = Object.freeze(IconsAPI);

  // Auto Initialize when DOM is ready
  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', initializeIcons);
    } else {
      initializeIcons();
    }
  }
})();
