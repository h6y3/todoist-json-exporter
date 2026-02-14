# Quick Start Guide

Get up and running with Todoist JSON Exporter in 5 minutes.

## Step 1: Install Dependencies

```bash
cd todoist-json-exporter
pip install -r requirements.txt
```

## Step 2: Get Your API Token

1. Visit [Todoist Integrations Settings](https://todoist.com/prefs/integrations)
2. Scroll to "Developer" section
3. Copy your API token

## Step 3: Configure Your Token

**Option A: Environment Variable (Recommended)**
```bash
export TODOIST_API_TOKEN="your_token_here"
```

Add to your `~/.bashrc` or `~/.zshrc` to make it permanent:
```bash
echo 'export TODOIST_API_TOKEN="your_token_here"' >> ~/.bashrc
source ~/.bashrc
```

**Option B: Config File**
```bash
cp config.example.json config.json
# Edit config.json and add your token
```

## Step 4: Run Your First Export

```bash
# Export today's tasks
python todoist_exporter.py --filter "today" --pretty

# Save to file
python todoist_exporter.py --filter "today" --output tasks.json

# Interactive mode
python todoist_exporter.py --interactive
```

## Step 5: Analyze with AI

Export your tasks and feed them to an LLM:

```bash
# Export to JSON
python todoist_exporter.py --filter "today | overdue" --output today.json

# Export in markdown format (great for pasting into AI chat)
python todoist_exporter.py --filter "today | overdue" --markdown --output today.md
```

Then copy the JSON content and paste it into Claude, ChatGPT, or your favorite LLM with a prompt like:

```
Here are my current tasks from Todoist. Please analyze them and:
1. Identify the most critical items I should focus on
2. Suggest an optimal order to tackle them
3. Flag any tasks that seem overdue or at risk
4. Recommend any that could be delegated or deleted

[paste JSON here]
```

## Common Filters

```bash
# Today and overdue
python todoist_exporter.py -f "today | overdue"

# This week
python todoist_exporter.py -f "7 days"

# High priority only
python todoist_exporter.py -f "p1"

# Specific label
python todoist_exporter.py -f "#urgent"

# Project-specific
python todoist_exporter.py -f "#work & today"

# Tasks without due dates
python todoist_exporter.py -f "no date"

# Multiple conditions
python todoist_exporter.py -f "#urgent & (today | overdue) & p1"
```

## Improve Your Data Quality

Before running exports for AI analysis, consider improving your task structure:

1. **Add Labels**: Tag tasks with context (`#online`, `#office`, `#quick`, `#deep-work`)
2. **Use Descriptions**: Add details about scope and requirements
3. **Set Due Dates**: Only for truly time-sensitive items
4. **Organize Projects**: Use clear, descriptive project names

See [BEST_PRACTICES.md](BEST_PRACTICES.md) for detailed guidance.

## Tips & Tricks

### Create Aliases

Add to your `~/.bashrc` or `~/.zshrc`:

```bash
alias todo-today="python ~/path/to/todoist_exporter.py -f 'today | overdue' -m -o ~/Desktop/tasks.md"
alias todo-week="python ~/path/to/todoist_exporter.py -f '7 days' -p"
alias todo-urgent="python ~/path/to/todoist_exporter.py -f 'p1' -p"
```

### Schedule Daily Exports

Add to cron for daily exports:

```bash
# Export tasks daily at 6am
0 6 * * * cd ~/todoist-json-exporter && python todoist_exporter.py -f "today | overdue" -o ~/tasks-$(date +\%Y\%m\%d).json
```

### Use with Obsidian, Notion, etc.

Export in markdown format and paste into your notes:

```bash
python todoist_exporter.py -f "today" -m -o ~/Obsidian/Daily/tasks-today.md
```

## Troubleshooting

### "No module named 'todoist_api_python'"
```bash
pip install todoist-api-python
```

### "Error: No API token provided"
Make sure you've set the environment variable or created config.json with your token.

### "Error fetching tasks with filter"
Check your filter syntax using [Todoist's filter guide](https://todoist.com/help/articles/introduction-to-filters).

### No tasks returned
- Verify the filter matches some tasks in your Todoist
- Try a simpler filter like `"today"` to test
- Use `--verbose` flag to see what's happening

## Next Steps

- Read [BEST_PRACTICES.md](BEST_PRACTICES.md) to optimize your tasks for AI analysis
- Explore advanced filters in [Todoist's filter documentation](https://todoist.com/help/articles/introduction-to-filters)
- Create custom scripts using the exported JSON data
- Build automations with the JSON output

Happy exporting! 🚀
