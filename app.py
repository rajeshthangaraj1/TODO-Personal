#!/usr/bin/env python3
"""
Personal Todo List App with SQLite Database
Features:
- Add tasks with title, description (bullet points), and date
- Move tasks between: Todo -> In Progress -> Completed
- Edit and Delete tasks
- Search and filter tasks
- SQLite database in same folder
- Beautiful drag-and-drop style UI with full-width layout
"""

import streamlit as st
import sqlite3
from datetime import datetime
import json

# ============================================================
# PAGE CONFIGURATION - Full Width Layout
# ============================================================
st.set_page_config(
    page_title="My Personal Todo List",
    page_icon="📋",
    layout="wide",  # Full width layout
    initial_sidebar_state="expanded"
)

# Database setup
DB_FILE = "todo.db"

# ============================================================
# DATABASE FUNCTIONS
# ============================================================

def init_db():
    """Initialize SQLite database with todo table"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'todo',
            created_date TEXT DEFAULT CURRENT_TIMESTAMP,
            updated_date TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def add_task(title, description, status='todo'):
    """Add a new task to database"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    created_date = datetime.now().strftime("%Y-%m-%d %H:%M")
    cursor.execute(
        "INSERT INTO tasks (title, description, status, created_date) VALUES (?, ?, ?, ?)",
        (title, description, status, created_date)
    )
    conn.commit()
    conn.close()

def get_all_tasks():
    """Get all tasks from database"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, status, created_date FROM tasks ORDER BY created_date DESC")
    tasks = cursor.fetchall()
    conn.close()
    return tasks

def get_task_by_id(task_id):
    """Get a single task by ID"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, status, created_date FROM tasks WHERE id = ?", (task_id,))
    task = cursor.fetchone()
    conn.close()
    return task

def update_task_status(task_id, new_status):
    """Update task status"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    updated_date = datetime.now().strftime("%Y-%m-%d %H:%M")
    cursor.execute(
        "UPDATE tasks SET status = ?, updated_date = ? WHERE id = ?",
        (new_status, updated_date, task_id)
    )
    conn.commit()
    conn.close()

def update_task(task_id, title, description):
    """Update task title and description"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    updated_date = datetime.now().strftime("%Y-%m-%d %H:%M")
    cursor.execute(
        "UPDATE tasks SET title = ?, description = ?, updated_date = ? WHERE id = ?",
        (title, description, updated_date, task_id)
    )
    conn.commit()
    conn.close()

def delete_task(task_id):
    """Delete a task from database"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

# ============================================================
# CUSTOM CSS - Full Width & Enhanced Design
# ============================================================

st.markdown("""
<style>
    /* Main container - full width */
    .block-container {
        max-width: 95% !important;
        padding: 2rem 1rem !important;
    }

    .main-header {
        text-align: center;
        padding: 1.5rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }

    /* Stats box styling */
    .stats-container {
        display: flex;
        justify-content: center;
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    .stat-box {
        background: white;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        flex: 1;
        max-width: 200px;
        transition: transform 0.2s;
    }
    .stat-box:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(0,0,0,0.12);
    }
    .stat-number {
        font-size: 1.8rem;
        font-weight: bold;
        display: block;
    }
    .stat-label {
        font-size: 0.85rem;
        color: #666;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .column {
        background: white;
        border-radius: 10px;
        padding: 1.5rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        min-height: 400px;
    }
    .column-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.8rem 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
        color: white;
        font-weight: bold;
    }
    .todo-header { background: linear-gradient(135deg, #667eea, #764ba2); }
    .progress-header { background: linear-gradient(135deg, #f093fb, #f5576c); }
    .done-header { background: linear-gradient(135deg, #4facfe, #00f2fe); }

    .task-card {
        background: #f8f9fa;
        border-left: 4px solid #667eea;
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 1rem;
        transition: all 0.3s;
    }
    .task-card:hover {
        box-shadow: 0 4px 10px rgba(0,0,0,0.15);
        transform: translateY(-2px);
    }
    .task-card.in-progress { border-left-color: #f5576c; }
    .task-card.completed { border-left-color: #00f2fe; opacity: 0.8; }

    .task-title {
        font-weight: bold;
        font-size: 1.1rem;
        color: #333;
        margin-bottom: 0.5rem;
    }
    .task-desc {
        color: #666;
        font-size: 0.9rem;
        white-space: pre-wrap;
        margin-bottom: 0.5rem;
    }
    .task-date {
        color: #999;
        font-size: 0.8rem;
    }

    /* Sidebar styling */
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea11 0%, #764ba211 100%);
    }

    /* Filter section styling */
    .filter-section {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# INITIALIZE APP
# ============================================================

# Initialize database
init_db()

# Initialize session state for edit mode
if 'edit_mode' not in st.session_state:
    st.session_state.edit_mode = False
if 'editing_task_id' not in st.session_state:
    st.session_state.editing_task_id = None

# ============================================================
# SIDEBAR - Add Task & Actions
# ============================================================

with st.sidebar:
    st.markdown("### ⚙️ Actions")

    # Add Task Section - Collapsible
    with st.expander("➕ Add New Task", expanded=True):
        with st.form("add_task_form", clear_on_submit=True):
            title = st.text_input("Task Title *", placeholder="Enter task title...", key="add_title")
            description = st.text_area(
                "Description (Optional)",
                placeholder="• First point\n• Second point\n• Third point",
                height=120,
                key="add_desc"
            )
            submitted = st.form_submit_button("Add Task", use_container_width=True, type="primary")

            if submitted and title:
                add_task(title, description)
                st.success("Task added successfully!")
                st.rerun()
            elif submitted and not title:
                st.error("Please enter a task title!")

    st.markdown("---")

    # Edit Task Section (only show when editing)
    if st.session_state.edit_mode and st.session_state.editing_task_id:
        st.markdown("### ✏️ Edit Task")
        task = get_task_by_id(st.session_state.editing_task_id)

        if task:
            with st.form("edit_task_form"):
                edit_title = st.text_input("Task Title *", value=task[1], key="edit_title")
                edit_description = st.text_area(
                    "Description",
                    value=task[2] or "",
                    height=120,
                    key="edit_desc"
                )

                col1, col2 = st.columns(2)
                with col1:
                    if st.form_submit_button("💾 Save", use_container_width=True, type="primary"):
                        update_task(task[0], edit_title, edit_description)
                        st.session_state.edit_mode = False
                        st.session_state.editing_task_id = None
                        st.success("Task updated!")
                        st.rerun()
                with col2:
                    if st.form_submit_button("❌ Cancel", use_container_width=True):
                        st.session_state.edit_mode = False
                        st.session_state.editing_task_id = None
                        st.rerun()
        else:
            st.error("Task not found!")
            if st.button("Close Edit Mode"):
                st.session_state.edit_mode = False
                st.session_state.editing_task_id = None
                st.rerun()

    st.markdown("---")

    # Quick Actions
    st.markdown("### 🎯 Quick Stats")
    tasks = get_all_tasks()
    st.metric("Total Tasks", len(tasks))
    st.metric("Pending", sum(1 for t in tasks if t[3] == 'todo'))
    st.metric("In Progress", sum(1 for t in tasks if t[3] == 'inprogress'))
    st.metric("Completed", sum(1 for t in tasks if t[3] == 'completed'))

# ============================================================
# MAIN CONTENT
# ============================================================

# Page title
st.markdown("""
<div class="main-header">
    <h1>📋 My Personal Todo List</h1>
</div>
""", unsafe_allow_html=True)

# Get all tasks
tasks = get_all_tasks()

# Filter & Search Section
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    search_term = st.text_input("🔍 Search tasks...", placeholder="Search by title or description...", key="search")
with col2:
    status_filter = st.selectbox("Filter by Status", ["All", "Todo", "In Progress", "Completed"], key="status_filter")
with col3:
    sort_by = st.selectbox("Sort by", ["Newest First", "Oldest First", "Title A-Z"], key="sort_by")

# Apply filters
filtered_tasks = tasks

# Search filter
if search_term:
    search_term = search_term.lower()
    filtered_tasks = [t for t in filtered_tasks if search_term in t[1].lower() or (t[2] and search_term in t[2].lower())]

# Status filter
if status_filter != "All":
    if status_filter == "Todo":
        filtered_tasks = [t for t in filtered_tasks if t[3] == 'todo']
    elif status_filter == "In Progress":
        filtered_tasks = [t for t in filtered_tasks if t[3] == 'inprogress']
    elif status_filter == "Completed":
        filtered_tasks = [t for t in filtered_tasks if t[3] == 'completed']

# Sort
if sort_by == "Oldest First":
    filtered_tasks = list(reversed(filtered_tasks))
elif sort_by == "Title A-Z":
    filtered_tasks = sorted(filtered_tasks, key=lambda x: x[1].lower())

# Update counts based on filtered results
todo_count = sum(1 for t in filtered_tasks if t[3] == 'todo')
progress_count = sum(1 for t in filtered_tasks if t[3] == 'inprogress')
completed_count = sum(1 for t in filtered_tasks if t[3] == 'completed')

# Display Stats
st.markdown("""
<div class="stats-container">
    <div class="stat-box">
        <span class="stat-number">{}</span>
        <span class="stat-label" style="color: #667eea;">Total</span>
    </div>
    <div class="stat-box">
        <span class="stat-number">{}</span>
        <span class="stat-label" style="color: #667eea;">To Do</span>
    </div>
    <div class="stat-box">
        <span class="stat-number">{}</span>
        <span class="stat-label" style="color: #f5576c;">In Progress</span>
    </div>
    <div class="stat-box">
        <span class="stat-number">{}</span>
        <span class="stat-label" style="color: #00f2fe;">Completed</span>
    </div>
</div>
""".format(len(filtered_tasks), todo_count, progress_count, completed_count), unsafe_allow_html=True)

# ============================================================
# TASK COLUMNS - Kanban Board
# ============================================================

# Display Tasks in 3 Columns
st.markdown("---")
col1, col2, col3 = st.columns(3)

# TODO COLUMN
with col1:
    st.markdown("""
    <div class="column">
        <div class="column-header todo-header">
            <span>📝 To Do</span>
            <span>{}</span>
        </div>
    """.format(todo_count), unsafe_allow_html=True)

    todo_tasks = [t for t in filtered_tasks if t[3] == 'todo']
    if not todo_tasks:
        st.info("No tasks yet")

    for task in todo_tasks:
        task_id, title, desc, status, created_date = task
        with st.expander(f"**{title}**", expanded=True):
            st.markdown(f"<div class='task-date'>📅 Created: {created_date}</div>", unsafe_allow_html=True)
            if desc:
                st.markdown(f"<div class='task-desc'>{desc}</div>", unsafe_allow_html=True)

            c1, c2, c3, c4 = st.columns(4)
            with c1:
                if st.button("▶️ Start", key=f"start_{task_id}", use_container_width=True):
                    update_task_status(task_id, 'inprogress')
                    st.rerun()
            with c2:
                if st.button("✅ Done", key=f"done_{task_id}", use_container_width=True):
                    update_task_status(task_id, 'completed')
                    st.rerun()
            with c3:
                if st.button("✏️ Edit", key=f"edit_{task_id}", use_container_width=True):
                    st.session_state.edit_mode = True
                    st.session_state.editing_task_id = task_id
                    st.rerun()
            with c4:
                if st.button("🗑️", key=f"del_{task_id}", use_container_width=True):
                    delete_task(task_id)
                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# IN PROGRESS COLUMN
with col2:
    st.markdown("""
    <div class="column">
        <div class="column-header progress-header">
            <span>🔄 In Progress</span>
            <span>{}</span>
        </div>
    """.format(progress_count), unsafe_allow_html=True)

    progress_tasks = [t for t in filtered_tasks if t[3] == 'inprogress']
    if not progress_tasks:
        st.info("No tasks in progress")

    for task in progress_tasks:
        task_id, title, desc, status, created_date = task
        with st.expander(f"**{title}**", expanded=True):
            st.markdown(f"<div class='task-date'>📅 Created: {created_date}</div>", unsafe_allow_html=True)
            if desc:
                st.markdown(f"<div class='task-desc'>{desc}</div>", unsafe_allow_html=True)

            c1, c2, c3, c4 = st.columns(4)
            with c1:
                if st.button("⬅️ Back", key=f"back_{task_id}", use_container_width=True):
                    update_task_status(task_id, 'todo')
                    st.rerun()
            with c2:
                if st.button("✅ Done", key=f"pdone_{task_id}", use_container_width=True):
                    update_task_status(task_id, 'completed')
                    st.rerun()
            with c3:
                if st.button("✏️ Edit", key=f"pedit_{task_id}", use_container_width=True):
                    st.session_state.edit_mode = True
                    st.session_state.editing_task_id = task_id
                    st.rerun()
            with c4:
                if st.button("🗑️", key=f"pdels_{task_id}", use_container_width=True):
                    delete_task(task_id)
                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# COMPLETED COLUMN
with col3:
    st.markdown("""
    <div class="column">
        <div class="column-header done-header">
            <span>✅ Completed</span>
            <span>{}</span>
        </div>
    """.format(completed_count), unsafe_allow_html=True)

    done_tasks = [t for t in filtered_tasks if t[3] == 'completed']
    if not done_tasks:
        st.info("No completed tasks")

    for task in done_tasks:
        task_id, title, desc, status, created_date = task
        with st.expander(f"~~{title}~~", expanded=False):
            st.markdown(f"<div class='task-date'>📅 Created: {created_date}</div>", unsafe_allow_html=True)
            if desc:
                st.markdown(f"<div class='task-desc'>{desc}</div>", unsafe_allow_html=True)

            c1, c2, c3 = st.columns(3)
            with c1:
                if st.button("↩️ Reopen", key=f"reopen_{task_id}", use_container_width=True):
                    update_task_status(task_id, 'todo')
                    st.rerun()
            with c2:
                if st.button("✏️ Edit", key=f"cedit_{task_id}", use_container_width=True):
                    st.session_state.edit_mode = True
                    st.session_state.editing_task_id = task_id
                    st.rerun()
            with c3:
                if st.button("🗑️", key=f"cdel_{task_id}", use_container_width=True):
                    delete_task(task_id)
                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("<div style='text-align: center; color: #999;'>💾 Data saved to SQLite database: <code>todo.db</code></div>", unsafe_allow_html=True)
