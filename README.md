# 📋 Personal Todo List App

A beautiful, full-featured personal todo list application built with Streamlit and SQLite. Manage your tasks efficiently with an intuitive Kanban-style interface.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

### Core Functionality
- **Add Tasks**: Create tasks with titles and detailed descriptions (supports bullet points)
- **Edit Tasks**: Modify existing tasks with the inline editor
- **Task Status Management**: Move tasks through three stages:
  - 📝 **To Do** - Tasks waiting to be started
  - 🔄 **In Progress** - Tasks currently being worked on
  - ✅ **Completed** - Finished tasks
- **Delete Tasks**: Remove tasks you no longer need
- **Reopen Tasks**: Move completed tasks back to To Do

### User Experience
- **Full Width Layout**: Optimized for large screens with 95% width utilization
- **Sidebar Actions**: Add/Edit tasks from the collapsible sidebar
- **Search & Filter**: Find tasks quickly with search and status filters
- **Sorting Options**: Sort by newest, oldest, or alphabetically
- **Quick Stats**: Real-time task statistics in sidebar and main view
- **Responsive Design**: Beautiful gradient UI with smooth animations

### Data Management
- **SQLite Database**: All data stored locally in `todo.db`
- **Persistent Storage**: Your tasks survive app restarts
- **Timestamp Tracking**: Track when tasks are created and updated

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Download
```bash
cd /path/to/your/projects
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## 🏃 Running the App

### Method 1: Direct Run
```bash
streamlit run todo_app.py
```

### Method 2: With Custom Port
```bash
streamlit run todo_app.py --server.port 8501
```

### Method 3: With Network Access
```bash
streamlit run todo_app.py --server.address 0.0.0.0
```

The app will open in your browser at `http://localhost:8501`

## 📖 Usage Guide

### Adding a Task
1. Open the sidebar on the left
2. Expand "Add New Task" section
3. Enter a task title (required)
4. Optionally add a description (supports bullet points)
5. Click "Add Task"

### Managing Task Status
- **Start Task**: Click "▶️ Start" to move from To Do → In Progress
- **Complete Task**: Click "✅ Done" to move from In Progress → Completed
- **Reopen Task**: Click "↩️ Reopen" to move from Completed → To Do
- **Move Back**: Click "⬅️ Back" to move from In Progress → To Do

### Editing Tasks
1. Click the "✏️ Edit" button on any task
2. The edit form will appear in the sidebar
3. Modify title and/or description
4. Click "💾 Save" or "❌ Cancel"

### Search and Filter
- **Search**: Type in the search box to filter by title or description
- **Filter by Status**: Select from "All", "Todo", "In Progress", or "Completed"
- **Sort**: Choose between "Newest First", "Oldest First", or "Title A-Z"

## 📁 Project Structure

```
claudetest/
├── todo_app.py              # Main application file
├── todo.db                  # SQLite database (auto-created)
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore patterns
├── .streamlit/
│   └── config.toml         # Streamlit configuration
└── README.md               # This file
```

## 🎨 Customization

### Theme Colors
Edit `.streamlit/config.toml` to customize:
- Primary color
- Background color
- Text color
- Font family

### CSS Styling
Modify the CSS in `todo_app.py` (lines 118-240) to change:
- Card styles
- Button styles
- Header gradients
- Layout spacing

## 🔧 Database Schema

```sql
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT DEFAULT 'todo',
    created_date TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_date TEXT DEFAULT CURRENT_TIMESTAMP
)
```

## 🛠️ Development

### Adding New Features
The code is organized into clear sections:
1. **Page Configuration** (lines 18-26)
2. **Database Functions** (lines 31-112)
3. **Custom CSS** (lines 115-241)
4. **App Initialization** (lines 243-254)
5. **Sidebar UI** (lines 256-327)
6. **Main Content** (lines 329-534)

### Key Functions
- `init_db()` - Initialize the database
- `add_task(title, description)` - Add a new task
- `get_all_tasks()` - Retrieve all tasks
- `get_task_by_id(task_id)` - Get a single task
- `update_task_status(task_id, new_status)` - Change task status
- `update_task(task_id, title, description)` - Edit task details
- `delete_task(task_id)` - Remove a task

## 📝 Notes

- Database file `todo.db` is automatically created on first run
- All timestamps are stored in `YYYY-MM-DD HH:MM` format
- The app uses Streamlit's session state for edit mode management
- Tasks are sorted by creation date (newest first) by default

## 🐛 Troubleshooting

### Port Already in Use
```bash
streamlit run todo_app.py --server.port 8502
```

### Database Locked
Close all browser tabs accessing the app and restart.

### CSS Not Loading
Clear your browser cache or try incognito mode.

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📞 Support

For issues or questions, please create an issue in the repository.

---

**Made with ❤️ using Streamlit**
