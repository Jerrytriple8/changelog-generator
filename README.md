# Changelog Generator

A Python CLI tool that automatically generates `CHANGELOG.md` files from git commits and pull requests following the [Keep a Changelog](https://keepachangelog.com/) format.

## Features

- 📝 Parse git commit history and group by type (feat, fix, chore, etc.)
- 🏷️ Organize changes by version tags
- 🎨 Generate beautiful markdown with proper formatting
- 🔗 Link to commits and pull requests
- ⚙️ Configurable commit message conventions (Conventional Commits, Angular, etc.)
- 📊 Support for semantic versioning
- 🚀 Easy to integrate into CI/CD pipelines

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Generate changelog from git history

```bash
python changelog_generator.py
```

### Generate changelog between specific versions

```bash
python changelog_generator.py --from v1.0.0 --to v2.0.0
```

### Specify output file

```bash
python changelog_generator.py --output CHANGELOG.md
```

### Include unreleased changes

```bash
python changelog_generator.py --unreleased
```

## Configuration

Create a `.changelogrc` file in your repository root:

```json
{
  "types": {
    "feat": "Added",
    "fix": "Fixed",
    "docs": "Documentation",
    "style": "Styling",
    "refactor": "Changed",
    "perf": "Performance",
    "test": "Testing",
    "chore": "Maintenance"
  },
  "commitUrl": "https://github.com/{owner}/{repo}/commit/{hash}",
  "issueUrl": "https://github.com/{owner}/{repo}/issues/{id}"
}
```

## Example Output

```markdown
# Changelog

All notable changes to this project will be documented in this file.

## [2.0.0] - 2026-06-06

### Added
- New API endpoint for user authentication (#123)
- Support for custom commit message formats

### Fixed
- Memory leak in changelog parser (#124)
- Incorrect version sorting

### Changed
- Refactored core generation logic for better performance

## [1.0.0] - 2026-01-15

### Added
- Initial release with basic changelog generation
```

## Requirements

- Python 3.8+
- git

## License

MIT License - see LICENSE file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
