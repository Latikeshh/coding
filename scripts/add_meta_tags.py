import os
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Master Curriculum Module & Standalone Topic & Keyword Registry
MODULE_META = {
    # C Standalone & Modules
    "C/01-setup-c.html": {
        "topic": "C Development Environment Setup",
        "keywords": "c, setup, gcc, clang, compiler, environment, toolchain, windows, linux, macos"
    },
    "C/02-introduction-to-c.html": {
        "topic": "Introduction to C & System Memory",
        "keywords": "c, introduction, virtual memory, history, compiled language, hello world, dennis ritchie"
    },
    "C/18-storage-classes.html": {
        "topic": "Storage Classes in C",
        "keywords": "storage classes, auto, register, static, extern, scope, lifetime, linkage, c"
    },
    "C/19-command-line-arguments.html": {
        "topic": "Command Line Arguments",
        "keywords": "command line arguments, argc, argv, main parameters, CLI, c"
    },
    "C/20-multi-file-projects.html": {
        "topic": "Multi-File Projects & Headers",
        "keywords": "multi-file, header files, include guards, makefile, linking, translation units, c"
    },
    "C/22-debugging-and-sanitizers.html": {
        "topic": "Debugging & Sanitizers",
        "keywords": "debugging, gdb, valgrind, addresssanitizer, asan, memory leaks, segfault, c"
    },
    "C/23-standard-library.html": {
        "topic": "C Standard Library",
        "keywords": "standard library, stdlib.h, stdio.h, string.h, math.h, time.h, c"
    },
    "C/24-mini-projects.html": {
        "topic": "C Capstone Mini Projects",
        "keywords": "mini projects, capstone, CLI applications, c"
    },
    "C/03-variables-and-data-types": {
        "topic": "Variables & Data Types",
        "keywords": "variable, data types, primitive types, qualifiers, const, volatile, type casting, c"
    },
    "C/04-input-output": {
        "topic": "Input & Output in C",
        "keywords": "printf, scanf, getchar, putchar, fgets, buffer handling, input output, c"
    },
    "C/05-operators": {
        "topic": "C Operators",
        "keywords": "operators, arithmetic, relational, logical, bitwise, assignment, increment, decrement, c"
    },
    "C/06-conditionals": {
        "topic": "Conditionals & Control Flow",
        "keywords": "conditionals, if statement, if else, switch statement, ternary operator, c"
    },
    "C/07-loops": {
        "topic": "Loops & Iteration",
        "keywords": "loops, for loop, while loop, do while, nested loops, break, continue, c"
    },
    "C/08-functions": {
        "topic": "Functions & Callbacks",
        "keywords": "functions, function prototypes, parameters, pass by value, recursion, function pointers, callbacks, c"
    },
    "C/09-arrays": {
        "topic": "Arrays",
        "keywords": "array, 1d array, 2d array, multidimensional, matrix, vla, contiguous memory, c"
    },
    "C/10-pointers": {
        "topic": "Pointers & Memory Architecture",
        "keywords": "pointer, memory address, pointer arithmetic, double pointer, null pointer, dangling pointer, c"
    },
    "C/11-strings": {
        "topic": "Strings in C",
        "keywords": "strings, null terminator, string handling, string.h, strcpy, strlen, strcmp, c"
    },
    "C/12-dynamic-memory": {
        "topic": "Dynamic Memory Allocation",
        "keywords": "dynamic memory, malloc, calloc, free, realloc, memory leak, heap allocation, c"
    },
    "C/13-structures": {
        "topic": "Structures",
        "keywords": "struct, typedef, arrow operator, struct pointers, array of structs, padding, alignment, c"
    },
    "C/14-unions-and-bit-fields": {
        "topic": "Unions & Bit Fields",
        "keywords": "union, bit fields, shared memory, hardware registers, c"
    },
    "C/16-file-handling": {
        "topic": "File Handling in C",
        "keywords": "file handling, fopen, fclose, fprintf, fscanf, fread, fwrite, fseek, ftell, c"
    },

    # C++ Standalone & Modules
    "CPP/01-setup-cpp.html": {
        "topic": "C++ Development Setup",
        "keywords": "c++, setup, g++, clang++, gnu, cmake, compiler, cpp"
    },
    "CPP/02-introduction-to-cpp.html": {
        "topic": "Introduction to C++",
        "keywords": "c++, introduction, bjarne stroustrup, OOP, compiled language, hello world, cpp"
    },
    "CPP/03-variables-and-data-types": {
        "topic": "Variables & Data Types",
        "keywords": "variable, data types, auto, const, qualifiers, casting, cpp, c++"
    },
    "CPP/04-input-output": {
        "topic": "Input & Output in C++",
        "keywords": "cout, cin, cerr, clog, iomanip, string input, getline, cpp, c++"
    },
    "CPP/05-operators": {
        "topic": "C++ Operators",
        "keywords": "operators, arithmetic, relational, logical, bitwise, assignment, precedence, cpp, c++"
    },
    "CPP/06-conditionals": {
        "topic": "Conditionals in C++",
        "keywords": "conditionals, if else, else if, nested conditionals, switch, cpp, c++"
    },
    "CPP/07-loops": {
        "topic": "Loops in C++",
        "keywords": "loops, for loop, while loop, do while, range-based for loop, cpp, c++"
    },
    "CPP/08-functions": {
        "topic": "Functions & Overloading",
        "keywords": "functions, parameters, pass by reference, function overloading, inline functions, cpp, c++"
    },
    "CPP/09-arrays-and-vectors": {
        "topic": "Arrays & Vectors",
        "keywords": "array, std::array, std::vector, dynamic array, matrix, grid, cpp, c++"
    },
    "CPP/10-pointers": {
        "topic": "Pointers & References",
        "keywords": "pointer, memory address, reference, pointer arithmetic, void pointer, cpp, c++"
    },
    "CPP/11-strings": {
        "topic": "Strings & String Views",
        "keywords": "std::string, string_view, c-strings, concatenation, cpp, c++"
    },
    "CPP/12-object-oriented-programming": {
        "topic": "OOP Concepts in C++",
        "keywords": "oop, class, object, inheritance, polymorphism, encapsulation, virtual functions, cpp, c++"
    },
    "CPP/13-memory-management": {
        "topic": "Memory Management & Smart Pointers",
        "keywords": "smart pointers, unique_ptr, shared_ptr, weak_ptr, new, delete, dynamic memory, cpp, c++"
    },
    "CPP/15-stl": {
        "topic": "C++ Standard Template Library (STL)",
        "keywords": "stl, containers, vector, list, map, set, iterators, algorithms, cpp, c++"
    },

    # Python Standalone & Modules
    "Python/01-setup-python.html": {
        "topic": "Python Environment Setup",
        "keywords": "python, setup, python3, pip, venv, vscode, interpreter"
    },
    "Python/02-introduction-to-python.html": {
        "topic": "Introduction to Python",
        "keywords": "python, introduction, guido van rossum, interpreted language, dynamic typing"
    },
    "Python/04-input-output.html": {
        "topic": "Input & Output in Python",
        "keywords": "python, print, input, f-strings, format, console io"
    },
    "Python/14-list-comprehensions.html": {
        "topic": "List Comprehensions",
        "keywords": "array, list, list comprehension, iteration, filtering, python"
    },
    "Python/15-lambda-map-filter-reduce.html": {
        "topic": "Lambda & Functional Programming",
        "keywords": "lambda, map, filter, reduce, functional programming, anonymous functions, python"
    },
    "Python/21-enums.html": {
        "topic": "Enumerations (Enum)",
        "keywords": "enum, enumerations, constants, IntEnum, python"
    },
    "Python/22-context-managers.html": {
        "topic": "Context Managers & with Statement",
        "keywords": "context manager, with statement, __enter__, __exit__, resource management, python"
    },
    "Python/23-regular-expressions.html": {
        "topic": "Regular Expressions (regex)",
        "keywords": "regex, regular expressions, re module, pattern matching, search, findall, python"
    },
    "Python/24-datetime.html": {
        "topic": "Date & Time Handling",
        "keywords": "datetime, date, time, timedelta, timezone, strftime, python"
    },
    "Python/25-json-and-data-serialization.html": {
        "topic": "JSON & Data Serialization",
        "keywords": "json, serialization, dumps, loads, pickle, python"
    },
    "Python/26-working-with-csv.html": {
        "topic": "CSV File Operations",
        "keywords": "csv, csv reader, csv writer, DictReader, data parsing, python"
    },
    "Python/27-type-hints-and-dataclasses.html": {
        "topic": "Type Hints & Dataclasses",
        "keywords": "type hints, typing, dataclass, static type checking, mypy, python"
    },
    "Python/29-virtual-environments-and-pip.html": {
        "topic": "Virtual Environments & Package Management",
        "keywords": "virtualenv, venv, pip, requirements.txt, packages, python"
    },
    "Python/32-asynchronous-programming-asyncio.html": {
        "topic": "Asynchronous Programming (asyncio)",
        "keywords": "asyncio, async, await, event loop, coroutines, concurrency, python"
    },
    "Python/03-variables-and-data-types": {
        "topic": "Variables & Dynamic Typing",
        "keywords": "variable, dynamic typing, data types, type casting, python"
    },
    "Python/05-operators": {
        "topic": "Python Operators",
        "keywords": "operators, arithmetic, comparison, logical, bitwise, assignment, python"
    },
    "Python/06-conditionals": {
        "topic": "Conditionals in Python",
        "keywords": "conditionals, if elif else, ternary operator, python"
    },
    "Python/07-loops": {
        "topic": "Loops in Python",
        "keywords": "loops, for loop, while loop, range, enumerate, break, continue, python"
    },
    "Python/08-functions": {
        "topic": "Functions in Python",
        "keywords": "functions, def, args, kwargs, lambda, scope, return, python"
    },
    "Python/09-lists": {
        "topic": "Lists & Arrays",
        "keywords": "array, list, sequence, dynamic array, list comprehension, slicing, python"
    },
    "Python/10-tuples": {
        "topic": "Tuples",
        "keywords": "tuple, immutable sequence, packing, unpacking, python"
    },
    "Python/11-sets": {
        "topic": "Sets",
        "keywords": "set, set operations, union, intersection, difference, python"
    },
    "Python/12-dictionaries": {
        "topic": "Dictionaries & Maps",
        "keywords": "dictionary, dict, hashmap, key value, map, python"
    },
    "Python/13-strings": {
        "topic": "Strings in Python",
        "keywords": "string, f-strings, slicing, string methods, python"
    },
    "Python/19-object-oriented-programming": {
        "topic": "Python OOP",
        "keywords": "oop, class, object, self, dunder methods, inheritance, python"
    },
    "Python/33-command-line-arguments-argparse.html": {
        "topic": "Command Line Arguments & Argparse",
        "keywords": "python, argparse, sys.argv, CLI, flags, arguments"
    },
    "Python/34-collections-itertools-functools.html": {
        "topic": "Collections, Itertools & Functools",
        "keywords": "python, collections, itertools, functools, lru_cache, counter, defaultdict, chain"
    },
    "Python/35-logging-framework.html": {
        "topic": "Logging Framework in Python",
        "keywords": "python, logging, logger, handlers, formatters, debug, info, warning, error"
    },
    "Python/36-threading-and-multiprocessing.html": {
        "topic": "Threading & Multiprocessing",
        "keywords": "python, threading, multiprocessing, GIL, lock, pool, concurrency, parallel"
    },
    "Python/37-subprocess-management.html": {
        "topic": "Subprocess Management",
        "keywords": "python, subprocess, popen, run, stdout, stderr, system commands"
    },
    "Python/38-networking-sockets.html": {
        "topic": "Networking & Sockets in Python",
        "keywords": "python, socket, tcp, udp, networking, client, server, port, stream"
    },
    "Python/39-sqlite-database-connectivity.html": {
        "topic": "SQLite Database Connectivity",
        "keywords": "python, sqlite3, database, sql, cursor, connect, commit, query"
    },
    "Python/40-python-packaging-and-distribution.html": {
        "topic": "Python Packaging & Distribution",
        "keywords": "python, setup.py, pyproject.toml, build, wheel, pypi, twine, package"
    },

    # Java Standalone & Modules
    "Java/01-setup-java.html": {
        "topic": "Java Environment Setup",
        "keywords": "java, jdk, jre, javac, environment variables, setup"
    },
    "Java/02-java-program-structure.html": {
        "topic": "Java Program Structure",
        "keywords": "java, main method, class structure, public static void main, packages"
    },
    "Java/03-variables-and-data-types": {
        "topic": "Variables & Primitive Types",
        "keywords": "variable, data types, primitives, int, double, boolean, type casting, java"
    },
    "Java/04-input-and-output": {
        "topic": "Input & Output in Java",
        "keywords": "scanner, system.out.println, system.err, formatting, java"
    },
    "Java/05-operators": {
        "topic": "Java Operators",
        "keywords": "operators, arithmetic, relational, logical, bitwise, assignment, java"
    },
    "Java/06-conditionals": {
        "topic": "Conditionals in Java",
        "keywords": "conditionals, if else, switch statement, ternary operator, java"
    },
    "Java/07-loops": {
        "topic": "Loops in Java",
        "keywords": "loops, for loop, while loop, do while, for-each loop, java"
    },
    "Java/08-methods": {
        "topic": "Methods in Java",
        "keywords": "methods, parameters, return values, method overloading, recursion, java"
    },
    "Java/09-arrays": {
        "topic": "Arrays in Java",
        "keywords": "array, single-dimensional array, multidimensional array, jagged array, arrays class, java"
    },
    "Java/10-strings": {
        "topic": "Strings in Java",
        "keywords": "string, stringbuilder, stringbuffer, string pool, immutability, java"
    },
    "Java/11-collections-framework": {
        "topic": "Java Collections Framework",
        "keywords": "collections, list, arraylist, linkedlist, set, hashset, map, hashmap, java"
    },
    "Java/14-oop-concepts": {
        "topic": "Java OOP Concepts",
        "keywords": "oop, class, object, inheritance, interface, polymorphism, abstraction, encapsulation, java"
    },

    # JavaScript Standalone & Modules
    "JS/01-setup-js.html": {
        "topic": "JavaScript Environment Setup",
        "keywords": "javascript, setup, node.js, console, developer tools, script tag, js"
    },
    "JS/02-introduction-to-js.html": {
        "topic": "Introduction to JavaScript",
        "keywords": "javascript, introduction, ECMAScript, dynamic language, web development, js"
    },
    "JS/24-mini-projects.html": {
        "topic": "JavaScript Capstone Mini Projects",
        "keywords": "javascript, mini projects, DOM projects, web applications, js"
    },
    "JS/03-variables": {
        "topic": "Variables in JavaScript",
        "keywords": "variable, var, let, const, scope, hoisting, js, javascript"
    },
    "JS/04-data-types": {
        "topic": "Data Types in JavaScript",
        "keywords": "data types, primitives, reference types, type conversion, js, javascript"
    },
    "JS/05-operators": {
        "topic": "JavaScript Operators",
        "keywords": "operators, arithmetic, comparison, logical, assignment, ternary, js, javascript"
    },
    "JS/06-conditionals": {
        "topic": "Conditionals in JavaScript",
        "keywords": "conditionals, if else, switch, truthy falsy, js, javascript"
    },
    "JS/07-loops": {
        "topic": "Loops in JavaScript",
        "keywords": "loops, for loop, while loop, for...of, for...in, break, continue, js, javascript"
    },
    "JS/08-functions": {
        "topic": "Functions in JavaScript",
        "keywords": "functions, arrow functions, parameters, return values, callbacks, js, javascript"
    },
    "JS/09-arrays": {
        "topic": "Arrays in JavaScript",
        "keywords": "array, array methods, map, filter, reduce, push, pop, slice, splice, js, javascript"
    },
    "JS/10-objects": {
        "topic": "Objects in JavaScript",
        "keywords": "object, key-value, properties, methods, prototype, destructuring, js, javascript"
    },
    "JS/11-es6-scope-and-features": {
        "topic": "ES6+ Modern Features",
        "keywords": "es6, arrow functions, destructuring, rest spread, template literals, modules, js, javascript"
    },
    "JS/15-async-javascript": {
        "topic": "Async JavaScript",
        "keywords": "async, promises, async await, fetch, event loop, callbacks, js, javascript"
    },
    "JS/19-dom-and-events": {
        "topic": "DOM & Event Engine",
        "keywords": "dom, queryselector, event listener, event delegation, dom manipulation, js, javascript"
    },

    # Git & GitHub Standalone & Modules
    "Git-and-GitHub/01-introduction-to-version-control.html": {
        "topic": "Version Control Fundamentals",
        "keywords": "git, version control, VCS, distributed, history tracking"
    },
    "Git-and-GitHub/02-installation-and-setup.html": {
        "topic": "Git Installation & Setup",
        "keywords": "git, setup, installation, git bash, terminal"
    },
    "Git-and-GitHub/03-git-configuration.html": {
        "topic": "Git Configuration",
        "keywords": "git, git config, user.name, user.email, global settings"
    },
    "Git-and-GitHub/04-initializing-a-repository.html": {
        "topic": "Initializing Repositories",
        "keywords": "git, git init, repository, .git directory"
    },
    "Git-and-GitHub/05-git-file-states-and-lifecycle.html": {
        "topic": "Git File States & Lifecycle",
        "keywords": "git, untracked, modified, staged, committed, git status"
    },
    "Git-and-GitHub/08-ignoring-files-with-gitignore.html": {
        "topic": "Ignoring Files (.gitignore)",
        "keywords": "git, gitignore, pattern matching, exclusion rules"
    },
    "Git-and-GitHub/09-git-diff-and-inspecting-changes.html": {
        "topic": "Inspecting Changes (git diff)",
        "keywords": "git, git diff, unstaged changes, staged diff"
    },
    "Git-and-GitHub/10-undoing-changes-and-git-restore.html": {
        "topic": "Undoing Changes (git restore)",
        "keywords": "git, git restore, discard changes, unstage"
    },
    "Git-and-GitHub/12-branching-basics.html": {
        "topic": "Git Branching",
        "keywords": "git, git branch, git switch, git checkout, feature branches"
    },
    "Git-and-GitHub/13-merging-branches.html": {
        "topic": "Merging Branches",
        "keywords": "git, git merge, fast-forward merge, 3-way merge"
    },
    "Git-and-GitHub/15-git-rebase.html": {
        "topic": "Git Rebase",
        "keywords": "git, git rebase, linear history, interactive rebase"
    },
    "Git-and-GitHub/16-git-stash.html": {
        "topic": "Git Stash",
        "keywords": "git, git stash, stash pop, temporary save"
    },
    "Git-and-GitHub/17-remote-repositories-and-remotes.html": {
        "topic": "Remote Repositories",
        "keywords": "git, git remote, origin, github remotes"
    },
    "Git-and-GitHub/18-git-push-and-git-pull.html": {
        "topic": "Git Push & Git Pull",
        "keywords": "git, git push, git pull, remote sync, origin main"
    },
    "Git-and-GitHub/19-git-fetch-and-remote-branches.html": {
        "topic": "Git Fetch & Tracking Branches",
        "keywords": "git, git fetch, tracking branches, upstream"
    },
    "Git-and-GitHub/20-introduction-to-github.html": {
        "topic": "Introduction to GitHub",
        "keywords": "github, cloud repository, web interface, developer profile"
    },
    "Git-and-GitHub/22-ssh-keys-and-github-authentication.html": {
        "topic": "SSH Keys & GitHub Auth",
        "keywords": "github, ssh keys, authentication, security, id_rsa, pub"
    },
    "Git-and-GitHub/23-github-issues-and-project-boards.html": {
        "topic": "GitHub Issues & Projects",
        "keywords": "github, issues, project boards, kanban, tracking"
    },
    "Git-and-GitHub/24-github-pages-and-hosting.html": {
        "topic": "GitHub Pages Hosting",
        "keywords": "github pages, hosting, static deployment, web hosting, gh-pages"
    },
    "Git-and-GitHub/25-git-tags-and-releases.html": {
        "topic": "Git Tags & GitHub Releases",
        "keywords": "git, git tag, releases, versioning, semver"
    },
    "Git-and-GitHub/27-git-aliases-and-shortcuts.html": {
        "topic": "Git Aliases & Productivity Shortcuts",
        "keywords": "git, aliases, shortcuts, terminal workflow"
    },
    "Git-and-GitHub/28-git-workflows-gitflow-and-trunk-based.html": {
        "topic": "Git Workflows (GitFlow & Trunk-Based)",
        "keywords": "git, gitflow, trunk-based development, branching strategies"
    },
    "Git-and-GitHub/29-git-best-practices-and-security.html": {
        "topic": "Git Best Practices & Security",
        "keywords": "git, security, commit messages, secret scanning, best practices"
    },
    "Git-and-GitHub/06-staging-and-committing": {
        "topic": "Git Staging & Commits",
        "keywords": "git, git add, git commit, staging area, version control"
    },
    "Git-and-GitHub/11-git-reset-and-git-revert": {
        "topic": "Git History Rewriting",
        "keywords": "git, git reset, git revert, head pointer, version control"
    },
    "Git-and-GitHub/14-merge-conflicts": {
        "topic": "Git Merge Conflicts",
        "keywords": "git, git merge, merge conflicts, resolution, version control"
    }
}

def clean_term(term):
    term = re.sub(r'<[^>]+>', '', term)
    term = re.sub(r'[^a-zA-Z0-9\s:_-]', ' ', term)
    term = re.sub(r'\s+', ' ', term).strip().lower()
    return term

def extract_file_specific_keywords(content, filename):
    tokens = set()

    # 1. Title / H1
    h1_match = re.search(r'<h1[^>]*>(.*?)</h1>', content, re.IGNORECASE | re.DOTALL)
    if h1_match:
        h1_text = clean_term(h1_match.group(1))
        for w in h1_text.split():
            if len(w) > 2: tokens.add(w)

    # 2. H2 Subheadings
    h2_matches = re.findall(r'<h2[^>]*>(.*?)</h2>', content, re.IGNORECASE | re.DOTALL)
    for h2 in h2_matches:
        h2_text = clean_term(h2)
        for w in h2_text.split():
            if len(w) > 2: tokens.add(w)

    # 3. Code Tags
    code_matches = re.findall(r'<code>(.*?)</code>', content, re.IGNORECASE | re.DOTALL)
    for c in code_matches[:15]:
        c_text = clean_term(c)
        if len(c_text) > 1 and len(c_text) < 30:
            tokens.add(c_text)

    # 4. Filename
    fname_clean = clean_term(filename.replace('.html', ''))
    for w in fname_clean.split():
        if len(w) > 2: tokens.add(w)

    return tokens

def process_html_file(html_path):
    rel_path = os.path.relpath(html_path, ROOT_DIR).replace('\\', '/')
    parts = rel_path.split('/')
    course_dir = parts[0]
    
    # 1. Direct standalone file key (e.g., "C/01-setup-c.html" or "Git-and-GitHub/24-github-pages-and-hosting.html")
    file_key = rel_path

    # 2. Module directory key (e.g., "C/09-arrays")
    module_key = "/".join(parts[:2]) if len(parts) > 2 else "/".join(parts[:1])

    # Lookup in MODULE_META
    meta_info = MODULE_META.get(file_key) or MODULE_META.get(module_key)
    if not meta_info and len(parts) > 1:
        parent_key = "/".join(parts[:-1])
        meta_info = MODULE_META.get(parent_key)

    with open(html_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Extract H1/Title for dynamic fallback topic if not explicitly in MODULE_META
    h1_match = re.search(r'<h1[^>]*>(.*?)</h1>', content, re.IGNORECASE | re.DOTALL)
    title_text = ""
    if h1_match:
        title_text = re.sub(r'<[^>]+>', '', h1_match.group(1)).strip()
    if not title_text:
        t_match = re.search(r'<title[^>]*>(.*?)</title>', content, re.IGNORECASE | re.DOTALL)
        if t_match:
            title_text = re.sub(r'<[^>]+>', '', t_match.group(1)).strip()
    if not title_text:
        title_text = os.path.basename(html_path).replace('.html', '').replace('-', ' ').title()

    default_topic = meta_info["topic"] if meta_info else title_text
    default_keywords = meta_info["keywords"] if meta_info else f"{course_dir.lower()}, {re.sub(r'[^a-zA-Z0-9]', ' ', os.path.basename(html_path).replace('.html', ''))}"

    # Extract specific file tokens
    file_tokens = extract_file_specific_keywords(content, os.path.basename(html_path))

    # Combine module/file keywords + file tokens
    combined_kw = [k.strip() for k in default_keywords.split(',') if k.strip()]
    for tok in file_tokens:
        if tok not in combined_kw:
            combined_kw.append(tok)

    # Clean and deduplicate
    final_kw_str = ", ".join(combined_kw[:18])
    final_topic_str = default_topic

    # Construct HTML Meta Tags
    topic_tag = f'<meta name="topic" content="{final_topic_str}">'
    keywords_tag = f'<meta name="keywords" content="{final_kw_str}">'

    # Replace or Insert
    new_content = content

    if 'name="topic"' in new_content or "name='topic'" in new_content:
        new_content = re.sub(r'<meta\s+name=["\']topic["\']\s+content=["\'][^"\']*["\']\s*/?>', topic_tag, new_content, flags=re.IGNORECASE)
    else:
        new_content = re.sub(r'</head>', f'  {topic_tag}\n</head>', new_content, flags=re.IGNORECASE, count=1)

    if 'name="keywords"' in new_content or "name='keywords'" in new_content:
        new_content = re.sub(r'<meta\s+name=["\']keywords["\']\s+content=["\'][^"\']*["\']\s*/?>', keywords_tag, new_content, flags=re.IGNORECASE)
    else:
        new_content = re.sub(r'</head>', f'  {keywords_tag}\n</head>', new_content, flags=re.IGNORECASE, count=1)

    if new_content != content:
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True
    return False

def auto_detect_modified_courses():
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

        courses = ['C', 'CPP', 'HTML', 'CSS', 'JS', 'Java', 'Python', 'SQL', 'MongoDB', 'Git-and-GitHub']
        detected = set()

        for line in lines:
            if len(line) < 4:
                continue
            path = line[3:].strip()
            parts = path.replace('\\', '/').split('/')
            first_part = parts[0]

            for c in courses:
                if first_part.lower() == c.lower():
                    detected.add(c)
                    break

        return detected if detected else None
    except Exception:
        return None

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Add meta tags to HTML files.")
    parser.add_argument("--course", "-c", type=str, help="Specific course directory to target")
    parser.add_argument("--all", "-a", action="store_true", help="Force scan all courses")
    args = parser.parse_args()

    all_courses = ['C', 'CPP', 'HTML', 'CSS', 'JS', 'Java', 'Python', 'SQL', 'MongoDB', 'Git-and-GitHub']
    target_courses = all_courses

    if args.course:
        target_courses = [c for c in all_courses if c.lower() == args.course.lower()]
    elif not args.all:
        detected = auto_detect_modified_courses()
        if detected:
            target_courses = list(detected)

    print(f"=== STARTING AUTOMATED META TAG INJECTION FOR: {', '.join(target_courses)} ===")
    updated_count = 0
    total_files = 0

    for c in target_courses:
        c_path = os.path.join(ROOT_DIR, c)
        if not os.path.exists(c_path): continue

        for root, dirs, files in os.walk(c_path):
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['assets', 'node_modules']]
            for file in files:
                if file.endswith('.html') and not file.startswith('.'):
                    total_files += 1
                    full_p = os.path.join(root, file)
                    if process_html_file(full_p):
                        updated_count += 1

    print(f"Meta Tag Injection Complete! Processed {total_files} HTML files in [{', '.join(target_courses)}]. Updated {updated_count} files.")

if __name__ == '__main__':
    main()
