# Best Practices for LLM-Ready Task Management

This guide helps you structure your Todoist data for optimal AI analysis and insights.

## Why Structure Matters for AI

When you export your tasks for LLM analysis, well-structured data enables the AI to:
- 🎯 Identify patterns in your productivity
- ⚡ Suggest optimizations and prioritization strategies
- 📊 Generate meaningful insights about workload distribution
- 🔄 Detect recurring bottlenecks or overdue patterns
- 🎨 Understand context across different life domains

## 1. Use Descriptive Project Names

**Good Practice:**
```
✅ Client Work - Acme Corp
✅ Home Renovation - Kitchen
✅ Learning - Python Development
✅ Health & Fitness
```

**Avoid:**
```
❌ Misc
❌ Project 1
❌ TODO
❌ Stuff
```

**Why it helps AI:**
- Clear project names allow the AI to understand the domain and context
- Hierarchical naming (Category - Specific) helps group related work
- Descriptive names enable better categorization and insight generation

## 2. Leverage Labels Strategically

Labels are **critical** for AI analysis. They provide dimensional data that enriches task context.

### Context Labels (Where/How)
Use labels to indicate the context needed to complete a task:

```
#online - requires internet connection
#offline - can do without connectivity
#home - needs to be at home
#office - needs to be at office
#errands - out and about tasks
#phone - requires phone calls
#computer - needs a computer
#deep-work - requires focused concentration
```

### Time/Energy Labels
Help AI understand your energy and time requirements:

```
#quick - 5-15 minutes
#medium - 30-60 minutes
#long - 2+ hours
#high-energy - requires peak mental state
#low-energy - can do when tired
#morning - best done in AM
#evening - best done in PM
```

### Type/Category Labels
Categorize by nature of work:

```
#planning - strategic thinking
#execution - doing the work
#review - checking/evaluating
#communication - emails, calls, messages
#creative - requires creative thinking
#administrative - routine admin tasks
#learning - educational/skill-building
```

### Priority Context Labels
Beyond Todoist's P1-P4, use labels for nuance:

```
#urgent - time-sensitive
#important - high impact but not urgent
#waiting - blocked by someone/something
#someday - nice to have, no deadline
#batch - do together with similar tasks
```

### Example of Well-Labeled Task

```
Task: "Prepare Q1 financial report for board meeting"
Project: Client Work - Acme Corp
Labels: #office #computer #deep-work #long #planning #urgent
Priority: P1
Due: Friday 5pm
```

**What the AI can infer:**
- This requires focused office time with a computer
- Needs 2+ hours of uninterrupted work
- Should be scheduled during peak productivity hours
- Time-sensitive with clear deadline
- High cognitive load task

## 3. Write Descriptive Task Names

**Good Practice:**
```
✅ Review and approve marketing budget proposal from Sarah
✅ Call Dr. Smith to reschedule annual checkup (555-1234)
✅ Research React state management patterns for dashboard refactor
✅ Buy ingredients for Saturday dinner party (check pantry first)
```

**Avoid:**
```
❌ Review thing
❌ Call doctor
❌ Research
❌ Shopping
```

**Why it helps AI:**
- Detailed tasks allow AI to understand dependencies
- Action verbs make it clear what needs to happen
- Context in parentheses provides helpful reminders
- AI can better categorize and suggest scheduling

## 4. Use Due Dates Consistently

**Best Practice:**
- Set due dates for time-sensitive items
- Use recurring due dates for habits and routines
- Leave non-urgent items without due dates (use "no date" filter)
- Use natural language ("tomorrow at 2pm", "every Monday")

**Example Structure:**
```
# Time-sensitive
"Submit expense report" - Due: Last day of month, recurring
"Reply to client proposal" - Due: Tomorrow 10am

# Routine/Habits
"Morning workout" - Due: Every weekday at 7am
"Weekly planning review" - Due: Every Sunday at 6pm

# Important but flexible
"Organize home office" - No due date, label: #someday #home
```

**What AI can detect:**
- Tasks consistently overdue → workload/prioritization issues
- Patterns in when you complete certain types of tasks
- Optimal scheduling based on your completion history

## 5. Utilize Task Descriptions

Add details in the description field that provide context:

```
Task: "Prepare presentation for sales kickoff"
Description: |
  - 20 minute slot
  - Audience: 50 sales reps
  - Topics: Q4 product launches, competitive landscape
  - Need to coordinate with Product team for slides
  - Rehearsal scheduled for Jan 10
```

**AI Benefits:**
- Understands scope and complexity
- Can identify dependencies between tasks
- Recognizes stakeholder relationships
- Better estimates of time/effort required

## 6. Create Parent-Child Task Relationships

Break complex tasks into subtasks:

```
Parent: "Launch new website"
  ├─ "Finalize design mockups with designer"
  ├─ "Write all page copy"
  ├─ "Set up hosting and domain"
  ├─ "Implement design in code"
  ├─ "Test on mobile devices"
  └─ "Deploy to production"
```

**AI Insights:**
- Tracks project progress as a percentage
- Identifies bottlenecks in multi-step projects
- Suggests reordering for better workflow
- Detects blocked tasks waiting on dependencies

## 7. Use Sections Within Projects

Organize tasks within projects using sections:

```
Project: "Home Renovation - Kitchen"

  Section: Planning
    - Get contractor quotes
    - Choose cabinet style

  Section: Shopping
    - Order appliances
    - Buy cabinet hardware

  Section: Execution
    - Remove old cabinets
    - Install new countertops
```

**AI Value:**
- Understands workflow stages
- Identifies tasks stuck in certain phases
- Suggests next actions based on current phase

## 8. Consistent Priority Usage

**Framework:**
- **P1** (Urgent & Important): Must do today, high impact
- **P2** (Important, Not Urgent): Significant but flexible timing
- **P3** (Urgent, Not Important): Timely but low impact
- **P4** (Neither): Nice to have, low priority

**Example:**
```
P1: "Fix production bug affecting customers" #urgent #important
P2: "Draft Q2 strategic plan" #important #planning
P3: "Respond to survey request" #urgent #quick
P4: "Organize digital photos" #someday #low-energy
```

**AI Can:**
- Alert you if too many P1 tasks (unsustainable)
- Suggest promoting P2s that are aging
- Identify P3s that could be delegated/deleted
- Find P4s that have been pending for months

## Example: Well-Structured Task Export

Here's what a well-structured export looks like for AI analysis:

```json
{
  "task": {
    "content": "Review and merge pull request for authentication feature",
    "project_name": "SaaS Product - User Management",
    "labels": ["online", "computer", "review", "medium", "office"],
    "priority": 2,
    "due": {
      "date": "2024-01-15",
      "string": "tomorrow at 2pm"
    },
    "description": "PR #247 from Alex - adds OAuth2 support. Need to check security implications and test coverage."
  }
}
```

**What AI learns:**
- This is a code review task requiring computer and internet
- Medium time commitment (30-60 min)
- Best done at office during work hours
- Important but not urgent (P2)
- Has a specific deadline
- Involves security considerations (can prioritize accordingly)

## Sample Prompts for AI Analysis

Once you've exported your tasks, try these prompts:

```
"Analyze my task data and identify patterns in what makes me miss deadlines"

"What's the optimal order to tackle my tasks today based on due dates,
energy levels, and context?"

"Are there any projects that seem stuck or neglected? What might be blocking them?"

"Suggest a weekly schedule based on my task labels and priorities"

"Which tasks could be delegated or deleted based on their age and priority?"

"What percentage of my tasks are reactive (urgent) vs proactive (important)?"

"Create a focused plan for the next 2 hours based on my current context and energy"
```

## Quick Wins

Start with these three improvements for immediate AI benefits:

1. **Add 3-5 labels to each task** from the categories above
2. **Write specific task names** with verbs and context
3. **Use due dates intentionally** - only when truly needed

These changes will dramatically improve the quality of insights an LLM can provide about your productivity patterns and opportunities for optimization.

---

Remember: The goal isn't perfection, but **consistency and intentionality**. Even small improvements in task structure lead to significantly better AI analysis.
