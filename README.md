# Task CLI - Command Line Task Manager

A simple yet powerful command-line task manager built with Python that helps you organize your to-do list efficiently.  Built per requirements of https://roadmap.sh/projects/task-tracker.

## Features

- ✅ **Add tasks** with descriptions
- ✏️ **Update existing tasks**
- 🗑️ **Delete tasks** by ID
- 🔄 **Mark tasks** as "To Do", "In Progress", or "Done"
- 📋 **List tasks** with filtering by status
- 💾 **Persistent storage** using JSON file
- 📊 **Formatted table output** for easy reading
- ⏰ **Automatic timestamps** for creation and updates

## Installation

1. Ensure you have Python 3.x installed on your system
2. Download or clone the script file
3. Make the script executable:
   ```bash
   chmod +x task-cli.py
   ```

## Usage

### Basic Commands

```bash
# Add a new task
task-cli add "Buy groceries"

# Update a task description
task-cli update 1 "Buy groceries and cook dinner"

# Delete a task
task-cli delete 1

# Mark a task as in progress
task-cli mark-in-progress 1

# Mark a task as done
task-cli mark-done 1

# List all tasks
task-cli list

# List tasks by status
task-cli list todo
task-cli list in-progress
task-cli list done
```

### Command Details

#### Add a Task
```bash
task-cli add "Your task description here"
```
- Creates a new task with status "todo"
- Automatically assigns a unique ID
- Stores creation and update timestamps

#### Update a Task
```bash
task-cli update <id> "New description"
```
- Updates the description of an existing task
- Updates the modification timestamp
- Requires the task ID and new description

#### Delete a Task
```bash
task-cli delete <id>
```
- Permanently removes a task from the list
- Requires the task ID

#### Change Task Status
```bash
task-cli mark-in-progress <id>
task-cli mark-done <id>
```
- Changes task status to "in-progress" or "done"
- Updates the modification timestamp
- Requires the task ID

#### List Tasks
```bash
task-cli list [status]
```
- Displays tasks in a formatted table
- Optional status filter: `todo`, `in-progress`, or `done`
- Shows ID, status, description, creation date, and last update date

## Data Storage

Tasks are stored in a JSON file (`tasks.json`) in the same directory as the script. The file format is human-readable:

```json
[
  {
    "id": 1,
    "description": "Buy groceries",
    "status": "todo",
    "createdAt": "2023-12-07 14:30:45",
    "updatedAt": "2023-12-07 14:30:45"
  }
]
```

## Output Format

When listing tasks, the CLI displays a formatted table:

```
| ID # | Status      | Description          | Date Created        | Date Updated        |
|    1 | To Do       | Buy groceries        | 2023-12-07 14:30:45 | 2023-12-07 14:30:45 |
|    2 | In Progress | Write documentation  | 2023-12-07 14:35:22 | 2023-12-07 14:40:15 |
```

## Error Handling

The CLI includes basic error handling:
- Prevents operations on non-existent tasks
- Validates status values for filtering
- Handles missing data files gracefully

## Requirements

- Python 3.x
- No external dependencies are required

## Files

```
task-cli.py    # Main script file
tasks.json     # Data storage file (auto-created)
```

## Examples

### Workflow Example

```bash
# Add some tasks
task-cli add "Complete project proposal"
task-cli add "Review team submissions"
task-cli add "Schedule meeting with client"

# Mark one as in progress
task-cli mark-in-progress 1

# Update a task description
task-cli update 2 "Review and provide feedback on team submissions"

# List all tasks
task-cli list

# List only completed tasks
task-cli list done
```

## Troubleshooting

- If the script can't find the tasks file, it will create a new one automatically
- Task IDs are auto-incremented and preserved even when tasks are deleted
- All timestamps are in local time using the system's timezone

## License
This program is available under the GNU General Public License v3.

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <http://www.gnu.org/licenses/>.
