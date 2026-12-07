"""Offline package preflight only: never establishes substantive acceptance."""
import argparse
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote

REQUIRED = ['START-HERE.md', 'DECISIONS.md', 'RUNBOOK.md', 'HANDOVER.md', 'REVIEW.md',
            'evidence/01-setup.txt', 'evidence/02-primary.txt', 'evidence/03-negative.txt',
            'evidence/04-diagnosis.md', 'evidence/05-recheck.txt']


def inspect(root, draft=False):
    root = root.resolve()
    errors, placeholders = [], []
    for name in REQUIRED:
        path = root / name
        if path.is_symlink() or root not in path.resolve().parents:
            errors.append(f'{name}: symlink or outside package')
            continue
        if not path.is_file():
            errors.append(f'{name}: missing file')
            continue
        text = path.read_text(encoding='utf-8')
        if not text.strip():
            errors.append(f'{name}: empty file')
        if '[FILL' in text or 'UNFILLED TEMPLATE' in text:
            placeholders.append(name)
        if path.suffix == '.md':
            for link in re.findall(r'\]\(([^\s)]+)', text):
                u = urlsplit(link)
                if u.scheme or u.netloc or link.startswith('#'):
                    continue  # external destinations/fragment semantics NOT verified
                target = path.parent / unquote(u.path)
                if root not in target.resolve().parents and target.resolve() != root:
                    errors.append(f'{name}: outside-package link {link}')
                elif target.is_symlink() or not target.exists():
                    errors.append(f'{name}: missing/symlink target {link}')
    if placeholders and not draft:
        errors += [f'{name}: unfilled template fields' for name in placeholders]
    return errors, placeholders


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('submission', type=Path)
    p.add_argument('--draft', action='store_true', help='Allow template fields; never indicates readiness')
    args = p.parse_args()
    try:
        errors, placeholders = inspect(args.submission, args.draft)
    except (OSError, UnicodeError, ValueError) as error:
        raise SystemExit(f'Cannot inspect package: {error}')
    for error in errors:
        print('ERROR:', error)
    print(f'Template fields remain in {len(placeholders)} required files.')
    print('Scope: required-file presence/nonempty text, template markers, local Markdown paths only.')
    print('NOT checked: evidence truth, commands, external URLs, anchor IDs, secrets, app behavior, access or independent review.')
    if errors:
        raise SystemExit(1)
    print('DRAFT structure checked; NOT READY.' if args.draft else 'Offline preflight only; substantive acceptance still requires actual review.')


if __name__ == '__main__':
    main()
