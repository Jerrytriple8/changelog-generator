#!/usr/bin/env python3
"""
Changelog Generator - Automatically generate CHANGELOG.md from git history
"""

import argparse
import re
import subprocess
from datetime import datetime
from collections import defaultdict
from typing import Dict, List, Optional, Tuple


class ChangelogGenerator:
    """Generate changelog from git commits following conventional commits format"""
    
    DEFAULT_TYPES = {
        'feat': 'Added',
        'fix': 'Fixed',
        'docs': 'Documentation',
        'style': 'Styling',
        'refactor': 'Changed',
        'perf': 'Performance',
        'test': 'Testing',
        'chore': 'Maintenance',
        'build': 'Build',
        'ci': 'CI/CD',
        'revert': 'Reverted'
    }
    
    def __init__(self, repo_path: str = '.'):
        self.repo_path = repo_path
        self.types = self.DEFAULT_TYPES
        
    def get_commits(self, from_ref: Optional[str] = None, to_ref: str = 'HEAD') -> List[Dict]:
        """Get commits between two references"""
        if from_ref:
            rev_range = f"{from_ref}..{to_ref}"
        else:
            rev_range = to_ref
            
        cmd = [
            'git', '-C', self.repo_path, 'log', rev_range,
            '--pretty=format:%H|%s|%an|%ae|%ad',
            '--date=short'
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            commits = []
            
            for line in result.stdout.strip().split('\n'):
                if not line:
                    continue
                    
                parts = line.split('|')
                if len(parts) >= 5:
                    commits.append({
                        'hash': parts[0][:7],
                        'message': parts[1],
                        'author': parts[2],
                        'email': parts[3],
                        'date': parts[4]
                    })
                    
            return commits
        except subprocess.CalledProcessError:
            return []
    
    def parse_commit(self, commit: Dict) -> Tuple[Optional[str], str, Optional[str]]:
        """Parse conventional commit message"""
        message = commit['message']
        
        # Pattern: type(scope): description
        pattern = r'^(\w+)(?:\(([^)]+)\))?: (.+)$'
        match = re.match(pattern, message)
        
        if match:
            commit_type = match.group(1)
            scope = match.group(2)
            description = match.group(3)
            return commit_type, description, scope
        
        # Fallback: treat as chore if no type found
        return 'chore', message, None
    
    def get_tags(self) -> List[Tuple[str, str]]:
        """Get all tags with dates"""
        cmd = ['git', '-C', self.repo_path, 'tag', '-l', '--sort=-version:refname', '--format=%(refname:short)|%(creatordate:short)']
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            tags = []
            
            for line in result.stdout.strip().split('\n'):
                if not line:
                    continue
                parts = line.split('|')
                if len(parts) == 2:
                    tags.append((parts[0], parts[1]))
                    
            return tags
        except subprocess.CalledProcessError:
            return []
    
    def generate(self, from_ref: Optional[str] = None, to_ref: str = 'HEAD', 
                 include_unreleased: bool = True) -> str:
        """Generate changelog markdown"""
        lines = [
            "# Changelog",
            "",
            "All notable changes to this project will be documented in this file.",
            "",
            "The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),",
            "and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).",
            ""
        ]
        
        # Get commits
        commits = self.get_commits(from_ref, to_ref)
        
        if not commits:
            lines.append("No commits found.")
            return '\n'.join(lines)
        
        # Group commits by type
        grouped = defaultdict(list)
        
        for commit in commits:
            commit_type, description, scope = self.parse_commit(commit)
            
            if commit_type in self.types:
                section = self.types[commit_type]
                scope_text = f"**{scope}**: " if scope else ""
                grouped[section].append(f"- {scope_text}{description} ([{commit['hash']}])")
        
        # Generate changelog section
        if include_unreleased:
            lines.append(f"## [Unreleased] - {datetime.now().strftime('%Y-%m-%d')}")
            lines.append("")
        
        # Add each section
        for section in ['Added', 'Changed', 'Deprecated', 'Removed', 'Fixed', 
                       'Security', 'Performance', 'Documentation', 'Testing', 
                       'Build', 'CI/CD', 'Styling', 'Maintenance', 'Reverted']:
            if section in grouped:
                lines.append(f"### {section}")
                lines.extend(grouped[section])
                lines.append("")
        
        return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(
        description='Generate CHANGELOG.md from git commit history'
    )
    parser.add_argument(
        '--from', dest='from_ref',
        help='Starting git reference (tag, branch, commit)'
    )
    parser.add_argument(
        '--to', dest='to_ref', default='HEAD',
        help='Ending git reference (default: HEAD)'
    )
    parser.add_argument(
        '--output', '-o', default='CHANGELOG.md',
        help='Output file path (default: CHANGELOG.md)'
    )
    parser.add_argument(
        '--no-unreleased', action='store_false', dest='unreleased',
        help='Do not include unreleased section'
    )
    parser.add_argument(
        '--repo', default='.',
        help='Path to git repository (default: current directory)'
    )
    
    args = parser.parse_args()
    
    generator = ChangelogGenerator(args.repo)
    changelog = generator.generate(
        from_ref=args.from_ref,
        to_ref=args.to_ref,
        include_unreleased=args.unreleased
    )
    
    with open(args.output, 'w') as f:
        f.write(changelog)
    
    print(f"✓ Changelog generated: {args.output}")


if __name__ == '__main__':
    main()
