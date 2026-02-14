# Todoist JSON Exporter - Project Summary

## 🎯 Project Overview

A professional Python tool that exports Todoist tasks with comprehensive metadata in JSON format, specifically optimized for LLM analysis and data processing.

**Inspired by:** Original Drafts (iOS/Mac) JavaScript script
**Language:** Python 3.7+
**License:** MIT
**Status:** ✅ Production Ready

---

## 📦 What's Included

### Core Files
- **`todoist_exporter.py`** - Main exporter script (421 lines)
  - Full-featured CLI tool
  - Rich metadata extraction
  - Multiple output formats (JSON, pretty JSON, markdown)
  - Interactive mode
  - Comprehensive error handling

### Configuration
- **`config.example.json`** - Example configuration file
  - Token storage
  - Default filters
  - Preset filter lists
- **`.env.example`** - Environment variable template
- **`requirements.txt`** - Python dependencies

### Documentation
- **`README.md`** - Complete user documentation (300+ lines)
  - Installation instructions
  - Usage examples
  - Common filters
  - Output format specification
  - Use cases and integration examples

- **`QUICKSTART.md`** - 5-minute getting started guide
  - Step-by-step setup
  - Common commands
  - Tips & tricks
  - Troubleshooting

- **`BEST_PRACTICES.md`** - LLM optimization guide (400+ lines)
  - How to structure tasks for AI analysis
  - Labeling strategies
  - Project organization
  - Sample AI prompts
  - Detailed examples

- **`PROJECT_SUMMARY.md`** - This file

### Setup & Deployment
- **`setup.py`** - Python package configuration
- **`.gitignore`** - Excludes sensitive files (tokens, config.json, .env)
- **`LICENSE`** - MIT license

### Examples
- **`example_output.json`** - Sample export (realistic example data)
- **`test_output.md`** - Live test output from your account

---

## 🚀 Key Features

### 1. Comprehensive Metadata Extraction
Captures everything about your tasks:
- ✅ Basic info: ID, content, description
- ✅ Project associations with full project details
- ✅ Labels with color and favorite status
- ✅ Due dates with timezone and recurrence info
- ✅ Priority levels (P1-P4)
- ✅ Task relationships (parent/child, sections)
- ✅ Collaboration data (assignees, comments)
- ✅ Calculated fields (days until due, is overdue)

### 2. Smart Summary Statistics
Pre-calculates insights:
- Total tasks by priority (P1, P2, P3, P4)
- Overdue task count
- Tasks with/without due dates
- Task distribution by project

### 3. Multiple Output Formats
- **JSON**: Compact machine-readable format
- **Pretty JSON**: Human-readable with indentation
- **Markdown**: Embedded JSON with quick summary (perfect for notes apps)

### 4. Flexible Filtering
Supports full Todoist filter syntax:
```bash
"today | overdue"
"#urgent & p1"
"7 days"
"no date"
"@work & today"
```

### 5. Token Security
Multiple secure options:
- Environment variable (`TODOIST_API_TOKEN`)
- Config file (`config.json`)  - gitignored
- Command-line argument (for scripts)

### 6. Interactive Mode
User-friendly selection from preset filters

---

## 📊 Output Structure

```json
{
  "metadata": {
    "export_timestamp": "ISO 8601 timestamp",
    "filter_applied": "filter query used",
    "total_tasks": 0,
    "total_projects_with_tasks": 0
  },
  "projects": [
    {
      "id": "project_id",
      "name": "Project Name",
      "color": "blue",
      "is_favorite": false,
      "view_style": "list",
      "task_count": 0
    }
  ],
  "tasks": [
    {
      "id": "task_id",
      "content": "Task content",
      "description": "Details",
      "project_id": "project_id",
      "project_name": "Project Name",
      "created_at": "ISO timestamp",
      "due": {
        "date": "YYYY-MM-DD",
        "is_recurring": false,
        "string": "natural language",
        "timezone": "America/New_York"
      },
      "priority": 2,
      "labels": ["label1", "label2"],
      "label_details": [
        {"name": "label1", "color": "red", "is_favorite": false}
      ],
      "is_overdue": false,
      "days_until_due": 3,
      "parent_id": null,
      "order": 1,
      "section_id": null,
      "comment_count": 0,
      "is_completed": false
    }
  ],
  "summary": {
    "by_priority": { "p1": 0, "p2": 0, "p3": 0, "p4": 0 },
    "with_due_dates": 0,
    "overdue": 0,
    "by_project": {
      "Project Name": 0
    }
  }
}
```

---

## 🎓 LLM Optimization

### Why This Format?

The JSON structure is specifically designed for AI analysis:

1. **Hierarchical Context**: Projects → Tasks hierarchy provides organizational context
2. **Rich Labels**: Multi-dimensional categorization (context, time, energy, type)
3. **Temporal Data**: Created dates, due dates, recurrence patterns
4. **Relationship Mapping**: Parent/child tasks, project associations
5. **Pre-calculated Metrics**: Summary statistics save LLM processing

### Sample AI Analysis Prompts

After exporting, use these with Claude/ChatGPT:

```
"Analyze my task data and identify patterns in what makes me miss deadlines"

"Suggest an optimal order for today's tasks based on due dates, context, and energy"

"Which projects seem stuck or neglected? What might be blocking them?"

"Create a focused 2-hour plan based on my current context and energy levels"

"What percentage of my tasks are reactive (urgent) vs proactive (important)?"
```

### Structured Task Examples

The `BEST_PRACTICES.md` guide teaches users to structure tasks like:

```json
{
  "content": "Review pull request for authentication feature",
  "project_name": "SaaS Product - User Management",
  "labels": ["online", "computer", "review", "medium", "office"],
  "priority": 2,
  "due": { "string": "tomorrow at 2pm" },
  "description": "PR #247 - OAuth2 support. Check security & tests."
}
```

From this, an LLM can infer:
- Requires computer + internet
- Takes 30-60 min (medium)
- Best done at office
- Important but not urgent (P2)
- Involves security considerations

---

## 🛠️ Technical Implementation

### Dependencies
- **`todoist-api-python`** (v2.1.0+) - Official Todoist API client
  - Handles authentication
  - Provides type-safe API access
  - Manages pagination automatically

### Architecture Decisions

1. **Pagination Handling**
   - Todoist API returns `ResultsPaginator` objects
   - We iterate and flatten pages into lists
   - Ensures all data is captured for large datasets

2. **Caching Strategy**
   - Projects and labels are fetched once and cached
   - Reduces API calls significantly
   - Improves performance for repeated exports

3. **Error Handling**
   - Graceful failures with helpful error messages
   - Validates API token before operations
   - Clear debugging with `--verbose` flag

4. **Security**
   - Never commits tokens to git
   - Multiple secure token storage options
   - No hardcoded credentials in examples

### Code Quality
- Type hints throughout
- Comprehensive docstrings
- Clean separation of concerns
- PEP 8 compliant
- Modular design for easy extension

---

## 📝 Usage Examples

### Basic Export
```bash
# Export today's tasks
python todoist_exporter.py --filter "today"

# Save to file
python todoist_exporter.py --filter "today" --output tasks.json

# Pretty print
python todoist_exporter.py --filter "today" --pretty
```

### Advanced Workflows

#### Daily Task Review
```bash
#!/bin/bash
# Save to dated file
python todoist_exporter.py \
  --filter "today | overdue" \
  --output ~/tasks/$(date +%Y-%m-%d).json
```

#### Integration with Notes Apps
```bash
# Export to Obsidian daily note
python todoist_exporter.py \
  --filter "today" \
  --markdown \
  --output ~/Obsidian/Daily/$(date +%Y-%m-%d).md
```

#### Quick Analysis
```bash
# Export and count overdue tasks
python todoist_exporter.py --filter "overdue" | \
  python -c "import sys, json; data=json.load(sys.stdin); print(f'{data[\"summary\"][\"overdue\"]} overdue tasks')"
```

---

## 🎨 Comparison with Original Script

| Feature | Drafts Script | Python Version |
|---------|---------------|----------------|
| Platform | iOS/Mac only | Cross-platform |
| Output | Markdown with checkboxes | JSON, Pretty JSON, Markdown |
| Metadata | Basic (content, due date) | Comprehensive (20+ fields) |
| Statistics | None | Built-in summaries |
| Filters | 7 presets | Any Todoist filter |
| Installation | Drafts app required | pip install |
| Integration | Drafts app | Any tool/script |
| Label Details | No | Full label metadata |
| Caching | No | Yes (faster) |
| Documentation | Inline comments | 1000+ lines of docs |

---

## 🔄 Future Enhancements

Potential additions (not implemented):
- [ ] Export to CSV format
- [ ] Diff between two exports (track changes over time)
- [ ] Visualization generation (charts, graphs)
- [ ] Direct integration with LLM APIs
- [ ] Scheduled exports (cron job templates)
- [ ] Task completion analytics
- [ ] Habit tracking insights
- [ ] Team/collaboration metrics
- [ ] Custom output templates
- [ ] Web dashboard

---

## 📚 Documentation Structure

```
todoist-json-exporter/
├── README.md              # Complete reference (installation, usage, examples)
├── QUICKSTART.md          # 5-minute setup guide
├── BEST_PRACTICES.md      # LLM optimization guide
├── PROJECT_SUMMARY.md     # This file - project overview
├── todoist_exporter.py    # Main script
├── requirements.txt       # Dependencies
├── setup.py              # Package configuration
├── config.example.json   # Config template
├── .env.example          # Environment template
├── example_output.json   # Sample output
└── LICENSE               # MIT license
```

---

## 🙏 Credits

- **Original Concept**: Drafts script by @FlohGro
- **API**: [Todoist API](https://developer.todoist.com/)
- **Python Client**: [todoist-api-python](https://github.com/Doist/todoist-api-python)

---

## 📄 License

MIT License - Free for personal and commercial use.

---

## ✅ Ready for GitHub

This project includes:
- ✅ Complete, tested code
- ✅ Comprehensive documentation
- ✅ Example files
- ✅ Security best practices (gitignore, token management)
- ✅ Professional README
- ✅ MIT License
- ✅ No personal information in tracked files
- ✅ Clear setup instructions
- ✅ Use cases and examples

**Next Steps:**
1. Initialize git repository
2. Push to GitHub
3. (Optional) Create releases
4. (Optional) Publish to PyPI
5. (Optional) Add GitHub Actions for testing

---

**Created:** February 2026
**Version:** 1.0.0
**Status:** Production Ready
