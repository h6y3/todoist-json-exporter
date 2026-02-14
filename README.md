# Todoist JSON Exporter

A Python tool to export Todoist tasks with comprehensive metadata in JSON format, optimized for LLM analysis and data processing.

## Features

- 🎯 **Flexible Filtering**: Export tasks using Todoist's powerful filter syntax
- 📊 **Rich Metadata**: Captures all task details including labels, priorities, due dates, and relationships
- 🤖 **LLM-Ready**: Structured JSON output optimized for AI analysis
- 📈 **Analytics**: Built-in summary statistics and insights
- 🔒 **Secure**: Token management via environment variables or config file
- 🎨 **Multiple Output Formats**: JSON, pretty-printed JSON, or markdown-wrapped

## Installation

### Prerequisites

- Python 3.7+
- pip

### Setup

1. Clone this repository:
```bash
git clone https://github.com/yourusername/todoist-json-exporter.git
cd todoist-json-exporter
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure your Todoist API token:

   **Option 1: Environment Variable (Recommended)**
   ```bash
   export TODOIST_API_TOKEN="your_token_here"
   ```

   **Option 2: Configuration File**
   ```bash
   cp config.example.json config.json
   # Edit config.json and add your token
   ```

   You can get your API token from [Todoist Settings → Integrations → Developer](https://todoist.com/prefs/integrations).

## Usage

### Basic Usage

```bash
# Export today's tasks
python todoist_exporter.py --filter "today"

# Export overdue tasks
python todoist_exporter.py --filter "overdue"

# Export with custom filter
python todoist_exporter.py --filter "#work & p1"
```

### Common Filters

```bash
# Today and overdue tasks
python todoist_exporter.py --filter "today | overdue"

# This week's tasks
python todoist_exporter.py --filter "7 days"

# High priority tasks
python todoist_exporter.py --filter "p1"

# Tasks with specific label
python todoist_exporter.py --filter "#urgent"

# Tasks without due date
python todoist_exporter.py --filter "no date"
```

### Output Options

```bash
# Save to file
python todoist_exporter.py --filter "today" --output tasks.json

# Pretty print to console
python todoist_exporter.py --filter "today" --pretty

# Markdown format (for notes apps)
python todoist_exporter.py --filter "today" --markdown --output tasks.md

# Interactive mode (select from preset filters)
python todoist_exporter.py --interactive
```

### Advanced Usage

```bash
# Include completed tasks
python todoist_exporter.py --filter "today" --include-completed

# Export all tasks (warning: may be large)
python todoist_exporter.py --filter "all"

# Verbose output for debugging
python todoist_exporter.py --filter "today" --verbose
```

## Output Format

The JSON output includes:

```json
{
  "metadata": {
    "export_timestamp": "2024-01-15T10:30:00Z",
    "filter_applied": "today | overdue",
    "total_tasks": 15,
    "total_projects_with_tasks": 4
  },
  "projects": [
    {
      "id": "123456",
      "name": "Work",
      "color": "blue",
      "is_favorite": true,
      "task_count": 8
    }
  ],
  "tasks": [
    {
      "id": "789012",
      "content": "Complete quarterly report",
      "description": "Include metrics from Q4",
      "project_id": "123456",
      "project_name": "Work",
      "created_at": "2024-01-10T09:00:00Z",
      "due": {
        "date": "2024-01-15",
        "is_recurring": false,
        "datetime": "2024-01-15T17:00:00Z",
        "string": "today at 5pm",
        "timezone": "America/New_York"
      },
      "priority": 1,
      "labels": ["urgent", "review"],
      "is_overdue": false,
      "days_until_due": 0
    }
  ],
  "summary": {
    "by_priority": { "p1": 3, "p2": 5, "p3": 7, "p4": 0 },
    "with_due_dates": 12,
    "overdue": 2,
    "by_project": { "Work": 8, "Personal": 7 }
  }
}
```

## 📚 Best Practices for AI Analysis

**The quality of AI insights depends heavily on how you structure your Todoist data.**

For detailed guidance on optimizing your tasks for LLM analysis, see **[BEST_PRACTICES.md](BEST_PRACTICES.md)**.

### Quick Tips for Better AI Insights

1. **Use Descriptive Labels**: Add context labels like `#online`, `#deep-work`, `#quick`, `#urgent`
   - Labels provide dimensional data that helps AI understand task requirements
   - Example: A task labeled `#office #computer #deep-work #long` tells AI it needs 2+ hours of focused office time

2. **Write Clear Task Names**: Include action verbs and context
   - ✅ "Review Q4 budget proposal from finance team"
   - ❌ "Review thing"

3. **Organize Projects Meaningfully**: Use descriptive, hierarchical project names
   - ✅ "Client Work - Acme Corp"
   - ❌ "Misc" or "Project 1"

4. **Add Task Descriptions**: Include scope, stakeholders, and requirements
   - Helps AI understand complexity and dependencies

5. **Use Priorities Consistently**:
   - P1: Urgent & important
   - P2: Important, not urgent
   - P3: Urgent, not important
   - P4: Nice to have

**Example of well-structured task for AI:**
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

From this, an LLM can infer: requires computer + internet, takes 30-60 min, best done at office, important but not urgent, involves security considerations.

See [BEST_PRACTICES.md](BEST_PRACTICES.md) for the complete guide on structuring tasks for optimal AI analysis.

---

## Use Cases

### LLM Analysis
```bash
# Export and analyze with an LLM
python todoist_exporter.py --filter "today | overdue" --output tasks.json
# Feed tasks.json to your favorite LLM for insights
```

**Sample AI prompts to try:**
- "Analyze my task patterns and identify what makes me miss deadlines"
- "Suggest an optimal order for today's tasks based on context and energy"
- "Which projects seem stuck? What might be blocking them?"
- "Create a focused 2-hour plan based on my current context"

### Task Analytics
```python
import json

with open('tasks.json', 'r') as f:
    data = json.load(f)

# Analyze overdue tasks
overdue = [t for t in data['tasks'] if t['is_overdue']]
print(f"You have {len(overdue)} overdue tasks")

# Find high-priority items
urgent = [t for t in data['tasks'] if t['priority'] == 1]
```

### Integration with Other Tools
The JSON output can be easily integrated with:
- Data analysis tools (pandas, numpy)
- Visualization libraries (matplotlib, plotly)
- Productivity dashboards
- Custom automation scripts
- Note-taking apps (Obsidian, Notion, etc.)

## Configuration

Create a `config.json` file:

```json
{
  "todoist_token": "your_token_here",
  "default_filter": "today | overdue",
  "output_format": "json",
  "include_completed": false,
  "preset_filters": [
    "today | overdue",
    "7 days",
    "#urgent & today",
    "p1",
    "no date"
  ]
}
```

## Development

### Running Tests
```bash
python -m pytest tests/
```

### Code Style
```bash
black todoist_exporter.py
flake8 todoist_exporter.py
```

## Troubleshooting

### Authentication Error
- Verify your API token is correct
- Check that the token is properly set in environment or config file
- Ensure you have an active internet connection

### No Tasks Returned
- Verify your filter syntax using [Todoist's filter documentation](https://todoist.com/help/articles/introduction-to-filters)
- Try a simpler filter like "today" to test
- Use `--verbose` flag for debugging information

### Rate Limiting
- Todoist API has rate limits (450 requests per 15 minutes)
- The tool includes automatic retry with exponential backoff
- For large exports, consider using more specific filters

## License

MIT License - See [LICENSE](LICENSE) file for details

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- Inspired by the original Drafts script by @FlohGro
- Built with the [Todoist API](https://developer.todoist.com/)
- Uses [todoist-api-python](https://github.com/Doist/todoist-api-python)

## Links

- [Todoist API Documentation](https://developer.todoist.com/rest/v2/)
- [Filter Guide](https://todoist.com/help/articles/introduction-to-filters)
- [Report Issues](https://github.com/yourusername/todoist-json-exporter/issues)
