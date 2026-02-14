#!/usr/bin/env python3
"""
Todoist JSON Exporter
Export Todoist tasks with comprehensive metadata in JSON format for LLM analysis.
"""

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any

try:
    from todoist_api_python.api import TodoistAPI
except ImportError:
    print("Error: todoist-api-python is not installed.")
    print("Install it with: pip install todoist-api-python")
    sys.exit(1)


class TodoistExporter:
    """Export Todoist tasks to JSON with rich metadata."""

    def __init__(self, api_token: str):
        """Initialize the exporter with an API token."""
        self.api = TodoistAPI(api_token)
        self.projects_cache = None
        self.labels_cache = None

    def get_projects(self) -> Dict[str, Dict[str, Any]]:
        """Fetch and cache all projects."""
        if self.projects_cache is None:
            projects = self.api.get_projects()
            # Handle ResultsPaginator - it returns pages as lists
            projects_list = []
            for page in projects:
                if isinstance(page, list):
                    projects_list.extend(page)
                else:
                    projects_list.append(page)

            self.projects_cache = {
                project.id: {
                    "name": project.name,
                    "color": project.color,
                    "is_favorite": project.is_favorite,
                    "view_style": project.view_style if hasattr(project, 'view_style') else None,
                }
                for project in projects_list
            }
        return self.projects_cache

    def get_labels(self) -> Dict[str, Dict[str, Any]]:
        """Fetch and cache all labels."""
        if self.labels_cache is None:
            labels = self.api.get_labels()
            # Handle ResultsPaginator - it returns pages as lists
            labels_list = []
            for page in labels:
                if isinstance(page, list):
                    labels_list.extend(page)
                else:
                    labels_list.append(page)

            self.labels_cache = {
                label.id: {
                    "name": label.name,
                    "color": label.color,
                    "is_favorite": label.is_favorite,
                }
                for label in labels_list
            }
        return self.labels_cache

    def calculate_days_until_due(self, due_date_str: str) -> Optional[int]:
        """Calculate days until due date."""
        try:
            # Parse the due date (handle both date and datetime formats)
            if 'T' in due_date_str:
                due_date = datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
            else:
                due_date = datetime.fromisoformat(due_date_str).replace(tzinfo=timezone.utc)

            now = datetime.now(timezone.utc)
            diff = due_date - now
            return diff.days
        except (ValueError, AttributeError):
            return None

    def export_tasks(self, filter_query: str, include_completed: bool = False) -> Dict[str, Any]:
        """
        Export tasks matching the filter with comprehensive metadata.

        Args:
            filter_query: Todoist filter string (e.g., "today", "p1", "#urgent")
            include_completed: Whether to include completed tasks

        Returns:
            Dictionary containing projects, tasks, metadata, and summary statistics
        """
        # Fetch data
        projects_map = self.get_projects()
        labels_map = self.get_labels()

        # Get tasks using filter
        try:
            tasks_response = self.api.filter_tasks(query=filter_query)
            # Handle ResultsPaginator - it returns pages as lists
            tasks = []
            for page in tasks_response:
                if isinstance(page, list):
                    tasks.extend(page)
                else:
                    tasks.append(page)
        except Exception as e:
            raise Exception(f"Error fetching tasks with filter '{filter_query}': {str(e)}")

        # Initialize output structure
        output = {
            "metadata": {
                "export_timestamp": datetime.now(timezone.utc).isoformat(),
                "filter_applied": filter_query,
                "total_tasks": len(tasks),
                "total_projects_with_tasks": 0,
            },
            "projects": [],
            "tasks": [],
            "summary": {
                "by_priority": {"p1": 0, "p2": 0, "p3": 0, "p4": 0},
                "with_due_dates": 0,
                "overdue": 0,
                "by_project": {},
            },
        }

        # Track projects with tasks
        projects_with_tasks = set()

        # Process each task
        for task in tasks:
            # Skip completed tasks if not requested
            if task.is_completed and not include_completed:
                continue

            project_id = task.project_id
            project_info = projects_map.get(project_id, {"name": "Unknown"})
            project_name = project_info["name"]
            projects_with_tasks.add(project_id)

            # Build task object
            task_obj = {
                "id": task.id,
                "content": task.content,
                "description": task.description or "",
                "project_id": project_id,
                "project_name": project_name,
                "created_at": task.created_at.isoformat() if hasattr(task.created_at, 'isoformat') else str(task.created_at),
                "due": None,
                "priority": task.priority,
                "labels": task.labels,
                "label_details": [
                    labels_map.get(label_id, {"name": label_id})
                    for label_id in task.labels
                ],
                "parent_id": task.parent_id,
                "order": task.order,
                "section_id": task.section_id if hasattr(task, 'section_id') else None,
                "assignee_id": task.assignee_id if hasattr(task, 'assignee_id') else None,
                "assigner_id": task.assigner_id if hasattr(task, 'assigner_id') else None,
                "comment_count": task.comment_count if hasattr(task, 'comment_count') else 0,
                "is_completed": task.is_completed,
                "is_overdue": False,
                "days_until_due": None,
            }

            # Process due date
            if task.due:
                due_date = task.due.date
                # Convert date to string if it's a date object
                date_str = due_date.isoformat() if hasattr(due_date, 'isoformat') else str(due_date)

                task_obj["due"] = {
                    "date": date_str,
                    "is_recurring": task.due.is_recurring,
                    "string": task.due.string,
                    "timezone": task.due.timezone,
                }

                # Calculate days until due
                days_until = self.calculate_days_until_due(date_str)
                task_obj["days_until_due"] = days_until

                if days_until is not None and days_until < 0:
                    task_obj["is_overdue"] = True
                    output["summary"]["overdue"] += 1

                output["summary"]["with_due_dates"] += 1

            # Update summary statistics
            priority_key = f"p{task.priority}"
            output["summary"]["by_priority"][priority_key] += 1

            if project_name not in output["summary"]["by_project"]:
                output["summary"]["by_project"][project_name] = 0
            output["summary"]["by_project"][project_name] += 1

            output["tasks"].append(task_obj)

        # Add project information
        output["metadata"]["total_projects_with_tasks"] = len(projects_with_tasks)

        for project_id in projects_with_tasks:
            project_info = projects_map.get(project_id, {"name": "Unknown"})
            project_name = project_info["name"]
            output["projects"].append({
                "id": project_id,
                "name": project_name,
                "color": project_info.get("color"),
                "is_favorite": project_info.get("is_favorite", False),
                "view_style": project_info.get("view_style"),
                "task_count": output["summary"]["by_project"].get(project_name, 0),
            })

        return output


def load_config() -> Dict[str, Any]:
    """Load configuration from config.json if it exists."""
    config_path = os.path.join(os.path.dirname(__file__), "config.json")
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            return json.load(f)
    return {}


def get_api_token() -> Optional[str]:
    """Get API token from environment or config file."""
    # Try environment variable first
    token = os.environ.get("TODOIST_API_TOKEN")
    if token:
        return token

    # Try config file
    config = load_config()
    return config.get("todoist_token")


def format_markdown_output(data: Dict[str, Any], filter_query: str) -> str:
    """Format JSON data as markdown with embedded JSON."""
    summary = data["summary"]
    metadata = data["metadata"]

    markdown = f"""# Todoist Export - {filter_query}

```json
{json.dumps(data, indent=2)}
```

---

## Quick Summary

- **Total Tasks**: {metadata['total_tasks']}
- **Projects**: {metadata['total_projects_with_tasks']}
- **Overdue**: {summary['overdue']}
- **With Due Dates**: {summary['with_due_dates']}
- **Priority Breakdown**: P1({summary['by_priority']['p1']}) P2({summary['by_priority']['p2']}) P3({summary['by_priority']['p3']}) P4({summary['by_priority']['p4']})

### By Project
"""

    for project_name, count in summary["by_project"].items():
        markdown += f"- **{project_name}**: {count} tasks\n"

    return markdown


def interactive_mode(exporter: TodoistExporter, config: Dict[str, Any]) -> Dict[str, Any]:
    """Interactive mode to select filter from presets."""
    preset_filters = config.get("preset_filters", [
        "today | overdue",
        "7 days",
        "#urgent & today",
        "p1",
        "no date",
    ])

    print("\n🎯 Select a filter:\n")
    for i, filter_option in enumerate(preset_filters, 1):
        print(f"  {i}. {filter_option}")
    print(f"  {len(preset_filters) + 1}. Custom filter\n")

    try:
        choice = input("Enter choice (1-{}): ".format(len(preset_filters) + 1))
        choice_num = int(choice)

        if 1 <= choice_num <= len(preset_filters):
            selected_filter = preset_filters[choice_num - 1]
        elif choice_num == len(preset_filters) + 1:
            selected_filter = input("Enter custom filter: ")
        else:
            print("Invalid choice.")
            sys.exit(1)

        print(f"\n📥 Fetching tasks for: {selected_filter}")
        return exporter.export_tasks(selected_filter)

    except (ValueError, KeyboardInterrupt):
        print("\nCancelled.")
        sys.exit(0)


def main():
    parser = argparse.ArgumentParser(
        description="Export Todoist tasks to JSON with comprehensive metadata"
    )
    parser.add_argument(
        "-f", "--filter",
        help="Todoist filter query (e.g., 'today', 'p1', '#urgent')",
        default=None
    )
    parser.add_argument(
        "-o", "--output",
        help="Output file path (default: stdout)",
        default=None
    )
    parser.add_argument(
        "-p", "--pretty",
        help="Pretty print JSON output",
        action="store_true"
    )
    parser.add_argument(
        "-m", "--markdown",
        help="Output in markdown format with embedded JSON",
        action="store_true"
    )
    parser.add_argument(
        "-i", "--interactive",
        help="Interactive mode to select from preset filters",
        action="store_true"
    )
    parser.add_argument(
        "-c", "--include-completed",
        help="Include completed tasks",
        action="store_true"
    )
    parser.add_argument(
        "-v", "--verbose",
        help="Verbose output",
        action="store_true"
    )
    parser.add_argument(
        "-t", "--token",
        help="Todoist API token (or set TODOIST_API_TOKEN env var)",
        default=None
    )

    args = parser.parse_args()

    # Get API token
    api_token = args.token or get_api_token()
    if not api_token:
        print("Error: No API token provided.")
        print("Set TODOIST_API_TOKEN environment variable or use --token flag.")
        print("Get your token from: https://todoist.com/prefs/integrations")
        sys.exit(1)

    # Initialize exporter
    try:
        exporter = TodoistExporter(api_token)
    except Exception as e:
        print(f"Error initializing Todoist API: {e}")
        sys.exit(1)

    # Load config
    config = load_config()

    # Interactive mode or filter mode
    if args.interactive:
        data = interactive_mode(exporter, config)
        filter_query = data["metadata"]["filter_applied"]
    elif args.filter:
        filter_query = args.filter
        if args.verbose:
            print(f"📥 Fetching tasks with filter: {filter_query}")
        try:
            data = exporter.export_tasks(filter_query, args.include_completed)
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
    else:
        # Use default filter from config or fallback
        filter_query = config.get("default_filter", "today | overdue")
        if args.verbose:
            print(f"📥 Using default filter: {filter_query}")
        try:
            data = exporter.export_tasks(filter_query, args.include_completed)
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)

    # Format output
    if args.markdown:
        output_text = format_markdown_output(data, filter_query)
    else:
        indent = 2 if args.pretty else None
        output_text = json.dumps(data, indent=indent)

    # Write output
    if args.output:
        with open(args.output, 'w') as f:
            f.write(output_text)
        if args.verbose:
            print(f"✅ Exported {data['metadata']['total_tasks']} tasks to {args.output}")
    else:
        print(output_text)


if __name__ == "__main__":
    main()
