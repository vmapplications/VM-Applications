# To-Do List Application

A feature-rich, responsive to-do list application with local storage functionality. Organize your tasks efficiently with priority levels, filtering, sorting, and data persistence.

## Features

✅ **Add Tasks** - Create new tasks with priority levels (Low, Medium, High)
✅ **Mark Complete** - Check off tasks as you complete them
✅ **Delete Tasks** - Remove tasks you no longer need
✅ **Priority Levels** - Organize by Low, Medium, or High priority
✅ **Filter Tasks** - View All, Active, Completed, or High Priority tasks
✅ **Sort Tasks** - Sort by Date, Priority, or Alphabetically
✅ **Task Details** - View detailed information about each task
✅ **Real-time Stats** - See total, active, and completed task counts
✅ **Local Storage** - All tasks persist automatically in browser storage
✅ **Export Data** - Download your tasks as a JSON file
✅ **Import Data** - Load tasks from a previously exported JSON file
✅ **Clear Completed** - Remove all completed tasks at once
✅ **Responsive Design** - Works perfectly on desktop, tablet, and mobile
✅ **Dark Theme Support** - Beautiful gradient design

## Installation

No installation required! This is a standalone HTML/CSS/JavaScript application.

1. Download or clone the project
2. Open `index.html` in your web browser
3. Start adding tasks!

## Usage

### Adding a Task

1. Enter task text in the input field
2. Select priority level (Low, Medium, High)
3. Click "Add" or press Enter

### Managing Tasks

- **Mark Complete**: Click the checkbox next to a task
- **View Details**: Click the info icon to see task details
- **Delete**: Click the trash icon to remove a task

### Filtering & Sorting

**Filter by:**
- All - Show all tasks
- Active - Show only incomplete tasks
- Completed - Show only completed tasks
- High Priority - Show only high priority tasks

**Sort by:**
- Date - Most recent first (default)
- Priority - High to Low
- Alphabetically - A to Z

### Data Management

**Export**: Click "Export" to download all tasks as a JSON file
**Import**: Click "Import" to load tasks from a JSON file
**Clear Completed**: Remove all completed tasks
**Reset**: Clear all data and start fresh

## Local Storage

All tasks are automatically saved to your browser's local storage. This means:
- Tasks persist even after closing the browser
- Each browser/device has its own separate data
- Clearing browser data will remove tasks
- No internet connection required

## File Structure

```
todo-app/
├── index.html       # Main HTML file
├── styles.css       # Styling and themes
├── script.js        # Application logic
└── README.md        # This file
```

## Browser Compatibility

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers

## Data Format

Exported tasks follow this JSON structure:

```json
[
  {
    "id": 1234567890,
    "text": "Task description",
    "completed": false,
    "priority": "high",
    "createdAt": "2024-01-15T10:30:00.000Z",
    "dueDate": null,
    "description": ""
  }
]
```

## Keyboard Shortcuts

- **Enter** - Add task (while in input field)
- **Click checkbox** - Toggle completion status
- **Click delete** - Remove task
- **Click info icon** - View task details

## Stats

Real-time statistics show:
- **Total Tasks** - All tasks in the system
- **Active** - Tasks not yet completed
- **Completed** - Tasks marked as done
- **Progress** - Percentage of completed tasks (shown in footer)

## Color Scheme

- **Primary Green**: #1B5E47
- **Secondary Gold**: #D4AF37
- **Light Green**: #2D7A62
- **Danger Red**: #e74c3c
- **Warning Orange**: #f39c12
- **Success Green**: #27ae60
- **Info Blue**: #3498db

## Tips

1. **Use Priority Levels** - Mark important tasks as "High" priority
2. **Regular Export** - Export your data periodically as backup
3. **Organize Often** - Use filters and sorting to find tasks quickly
4. **Complete Tasks** - Check off completed tasks to track progress
5. **Clear Old Tasks** - Remove completed tasks to keep list clean

## Troubleshooting

### Tasks not saving?
- Check if browser allows local storage
- Try clearing browser cache (this will also clear tasks)
- Try a different browser

### Import not working?
- Ensure file is valid JSON format
- Check that file was exported from this app
- Try re-exporting and re-importing

### Performance issues?
- Clear completed tasks regularly
- Export old data and reset if list gets very large
- Try using a different browser

## Privacy

- All data is stored locally on your device
- No data is sent to any server
- No tracking or analytics
- You have complete control over your data

## License

Free to use and modify.

## Support

For issues or suggestions, feel free to reach out to the development team.

---

**Version**: 1.0.0  
**Last Updated**: 2026-07-26  
**Created**: VM Applications Team
