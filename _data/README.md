
# IT-Journey Data Directory

This directory contains data files for the IT-Journey Jekyll site. These YAML files are consumed by Jekyll's Liquid templates via `site.data.*`.

> **Note:** Generation scripts have been moved to `scripts/generation/`. See the [scripts README](../scripts/README.md) for details.

## 📊 Content Statistics System

The content statistics system automatically analyzes all posts and generates comprehensive metrics that can be displayed throughout the site.

### Data Files

- **`content_statistics.yml`** — Auto-generated statistics data file (updated when scripts run)
- **`statistics_config.yml`** — Configuration file defining categories, mappings, and display preferences
- **`posts_organization.yml`** — Configuration for organizing posts by section/category
- **`prerequisites.yml`** — Prerequisite definitions for quests and content
- **`ui-text.yml`** — UI text strings and labels for the site theme

### Usage

#### Generating Statistics

Run the statistics generator from the project root:
```bash
# Using Make
make stats

# Or directly
bash scripts/generation/generate_statistics.sh

# Or with Ruby
ruby scripts/generation/generate_statistics.rb
```

#### Displaying Statistics

Three display templates are available:

1. **Simple Display** (recommended for most uses):
   ```liquid
   {% include content_statistics/simple.html %}
   ```

2. **Summary Cards** (visual card layout):
   ```liquid
   {% include content_statistics/summary.html %}
   ```

3. **Detailed Analysis** (full statistical breakdown):
   ```liquid
   {% include content_statistics/detailed.html %}
   ```

### Configuration

Edit `statistics_config.yml` to customize:

- **Focus area mappings** - Keywords that map to content categories
- **Skill level detection** - Terms that indicate difficulty levels
- **Content type classification** - Rules for categorizing content
- **Display preferences** - Limits and highlighting options

Example configuration:
```yaml
focus_areas:
  "AI & Machine Learning":
    - ai
    - machine-learning
    - artificial-intelligence
  "Web Development":
    - web
    - javascript
    - jekyll
```

### Data Structure

The generated `content_statistics.yml` contains:

```yaml
generated_at: timestamp
total_posts: number
published: number
drafts: number
categories: 
  category_name: count
tags:
  tag_name: count
focus_areas:
  area_name: count
skill_levels:
  level_name: count
content_types:
  type_name: count
date_range:
  earliest: year
  latest: year
  span_years: number
# ... and more
```

### Automation

To automatically update statistics:

1. **With Git Hooks** - Add to `.git/hooks/pre-commit`:
   ```bash
   #!/bin/bash
   cd "$(git rev-parse --show-toplevel)"
   bash scripts/generation/generate_statistics.sh
   git add _data/content_statistics.yml
   ```

2. **With GitHub Actions** - Add to workflow:
   ```yaml
   - name: Generate Statistics
     run: |
       bash scripts/generation/generate_statistics.sh
       git add _data/content_statistics.yml
       git commit -m "Update content statistics" || exit 0
   ```

3. **With Make** - Use the convenience command:
   ```bash
   make stats-update
   ```

### Extending the System

#### Adding New Focus Areas

1. Edit `statistics_config.yml`
2. Add new area with keywords:
   ```yaml
   focus_areas:
     "New Technology Area":
       - keyword1
       - keyword2
   ```

#### Custom Analysis

The Ruby script can be extended with new analysis methods:

```ruby
def analyze_custom_metric(frontmatter)
  # Custom analysis logic
  if meets_criteria(frontmatter)
    @stats['custom_metric'] ||= 0
    @stats['custom_metric'] += 1
  end
end
```

#### New Display Templates

Create custom templates in `_includes/content_statistics/`:

```liquid
<!-- _includes/content_statistics/chart.html -->
{% assign stats = site.data.content_statistics %}
<!-- Custom visualization logic -->
```

### Troubleshooting

#### Common Issues

1. **Ruby not found**: Install Ruby 2.6+ 
2. **YAML parsing errors**: Check post frontmatter syntax
3. **File permissions**: Ensure scripts are executable
4. **Missing content**: Verify the content collections under `pages/` exist (`pages/_quests`, `pages/_docs`, …)

#### Debug Mode

Enable verbose output:
```bash
VERBOSE=1 ruby scripts/generation/generate_statistics.rb
```

### Performance

- **Generation time**: ~1-2 seconds for 100+ posts
- **File size**: ~10-20KB for comprehensive statistics
- **Cache**: Consider caching in CI/CD for large sites

## Navigation Data

The `navigation/` directory contains navigation menu configurations for different sections of the site. These are used by the theme's sidebar system.

### Navigation Files

| File | Purpose | Sidebar Config (`_config.yml`) | Collection/Section |
|------|---------|-------------------------------|-------------------|
| `main.yml` | Main site header navigation | Default for all pages | Site-wide header |
| `home.yml` | Home page sidebar navigation | N/A (used in header) | `/home/` page |
| `about.yml` | About section sidebar | `pages/_about` | `/about/` pages |
| `docs.yml` | Documentation sidebar | `pages/_docs` | `/docs/` pages |
| `quests.yml` | Quest system navigation by level | `pages/_quests` | `/quests/` pages |
| `quickstart.yml` | Quick-start guides navigation | `pages/_quickstart` | `/quickstart/` pages |
| `notes.yml` | Notes navigation | `pages/_notes` | `/notes/` pages |

> **Removed in the 2026 overhaul:** `posts.yml` and `hobbies.yml` — the `_posts`/`_drafts` blog moved to the **lifehacker.dev** repo and the `_hobbies` collection was deleted. `notes.yml` was added when the notes set was slimmed.

### Sidebar Navigation Modes

The theme supports multiple sidebar navigation modes configured in `_config.yml`:

| Mode | Description | Navigation Source |
|------|-------------|-------------------|
| `dynamic` | Auto-generated from folder structure | `sidebar-folders.html` |
| `searchCats` | Category-based navigation | `sidebar-categories.html` |
| `<filename>` | Manual navigation file | `_data/navigation/<filename>.yml` |

### Navigation Structure

Each navigation file uses a YAML array structure:
```yaml
- title: Section Name
  icon: icon-name    # Optional Bootstrap icon
  url: /section/     # Main section URL
  sublinks:          # Optional child links
    - title: Child Page
      url: /section/child/
```

### Updating Navigation

When adding new pages or collections:
1. Add the page with proper frontmatter and permalink
2. Update the relevant navigation file in `_data/navigation/`
3. If needed, update sidebar configuration in `_config.yml` defaults
4. Test navigation rendering locally with `bundle exec jekyll serve`

**Last Updated:** 2026-06-25

## Schema Data

The `schema/` directory contains structured data schemas used throughout the site for consistent data formatting.
## Bashcrawl Learning Resources

`bashcrawl/resources.json` is a copy of the learning-resource catalogue that [Bashcrawl](https://github.com/bamr87/bashcrawl) publishes: its guided courses (with lessons, the command that starts each one and the command that copies its practice lab), its Practice Arcade games, the doors of its browser trainer and its own guides, each with a stable `id` and absolute URLs. The contract is [`docs/schemas/learning-resources.v1.md`](https://github.com/bamr87/bashcrawl/blob/main/docs/schemas/learning-resources.v1.md) in that repository. Never edit the copy by hand:

```bash
make bashcrawl-resources                    # fetch from Bashcrawl's main branch, validate, write
make bashcrawl-resources SOURCE=../bashcrawl/docs/generated/learning-resources.json   # from a local checkout
make bashcrawl-resources-check              # offline: the copy is valid and every id a page names exists
```

A page shows the entries that fit its topic with the `bashcrawl-resources.html` include, naming ids from the catalogue (or `all`) in its `courses`, `arcade`, `doors` and `guides` parameters, plus an optional `title`, `intro` and `heading` (`h2` when the panel is a section of its own). The comment at the top of `_includes/bashcrawl-resources.html` has examples. `make content-audit` runs the check, so a page that names an id the catalogue lacks fails CI; a course or guide Bashcrawl removes simply drops out of the panel after the next sync.
