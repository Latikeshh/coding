import os
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

EXCLUDED_DIRS = {'node_modules', '.git', '.idea', 'scratch', 'assets'}

def clean_html_file(file_path):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    original_content = content

    # 1. Replace <p>---</p> or <p> --- </p> with <hr>
    content = re.sub(r'<p>\s*---\s*</p>', '<hr>', content, flags=re.IGNORECASE)

    # 2. Replace standalone lines with '---' outside <script>, <style>, <pre> blocks
    lines = content.splitlines()
    new_lines = []
    in_code_block = False

    for line in lines:
        stripped = line.strip()
        
        # Track pre / code / script / style block status
        if re.search(r'<(pre|code|script|style)\b', line, re.IGNORECASE):
            in_code_block = True
        
        if not in_code_block and stripped == '---':
            new_lines.append('<hr>')
        else:
            new_lines.append(line)

        if re.search(r'</(pre|code|script|style)>', line, re.IGNORECASE):
            in_code_block = False

    new_content = '\n'.join(new_lines)

    if new_content != original_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True

    return False

def main():
    total_files = 0
    updated_files = 0

    for root, dirs, files in os.walk(ROOT_DIR):
        dirs[:] = [d for d in dirs if d not in EXCLUDED_DIRS and not d.startswith('.')]
        for file in files:
            if file.endswith('.html'):
                total_files += 1
                full_path = os.path.join(root, file)
                if clean_html_file(full_path):
                    updated_files += 1

    print(f"Markdown HR Cleaner Complete! Total HTML files: {total_files}, Updated files: {updated_files}")

if __name__ == '__main__':
    main()
