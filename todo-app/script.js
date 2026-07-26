// To-Do List Application with Local Storage

class TodoApp {
    constructor() {
        this.todos = [];
        this.currentFilter = 'all';
        this.currentSort = 'date';
        this.init();
    }

    init() {
        this.loadFromLocalStorage();
        this.attachEventListeners();
        this.render();
    }

    // Local Storage Methods
    loadFromLocalStorage() {
        const stored = localStorage.getItem('todos');
        if (stored) {
            try {
                this.todos = JSON.parse(stored);
            } catch (e) {
                console.error('Error loading todos:', e);
                this.todos = [];
            }
        }
    }

    saveToLocalStorage() {
        localStorage.setItem('todos', JSON.stringify(this.todos));
    }

    // Event Listeners
    attachEventListeners() {
        // Add task
        document.getElementById('addBtn').addEventListener('click', () => this.addTodo());
        document.getElementById('todoInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.addTodo();
        });

        // Filter buttons
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.setFilter(e.target.closest('.filter-btn').dataset.filter));
        });

        // Sort buttons
        document.querySelectorAll('.sort-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.setSort(e.target.closest('.sort-btn').dataset.sort));
        });

        // Footer actions
        document.getElementById('clearCompletedBtn').addEventListener('click', () => this.clearCompleted());
        document.getElementById('exportBtn').addEventListener('click', () => this.exportData());
        document.getElementById('importBtn').addEventListener('click', () => document.getElementById('importFile').click());
        document.getElementById('importFile').addEventListener('change', (e) => this.importData(e));
        document.getElementById('resetBtn').addEventListener('click', () => this.resetApp());

        // Modal
        document.querySelector('.close-btn').addEventListener('click', () => this.closeModal());
        document.getElementById('taskModal').addEventListener('click', (e) => {
            if (e.target === document.getElementById('taskModal')) this.closeModal();
        });
    }

    // Add Todo
    addTodo() {
        const input = document.getElementById('todoInput');
        const text = input.value.trim();
        const priority = document.getElementById('prioritySelect').value;

        if (!text) {
            alert('Please enter a task');
            return;
        }

        const todo = {
            id: Date.now(),
            text: text,
            completed: false,
            priority: priority,
            createdAt: new Date().toISOString(),
            dueDate: null,
            description: ''
        };

        this.todos.unshift(todo);
        this.saveToLocalStorage();
        input.value = '';
        this.render();
    }

    // Toggle Todo Completion
    toggleTodo(id) {
        const todo = this.todos.find(t => t.id === id);
        if (todo) {
            todo.completed = !todo.completed;
            this.saveToLocalStorage();
            this.render();
        }
    }

    // Delete Todo
    deleteTodo(id) {
        if (confirm('Are you sure you want to delete this task?')) {
            this.todos = this.todos.filter(t => t.id !== id);
            this.saveToLocalStorage();
            this.render();
        }
    }

    // Filter Todos
    setFilter(filter) {
        this.currentFilter = filter;
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.classList.toggle('active', btn.dataset.filter === filter);
        });
        this.render();
    }

    getFilteredTodos() {
        return this.todos.filter(todo => {
            switch (this.currentFilter) {
                case 'active':
                    return !todo.completed;
                case 'completed':
                    return todo.completed;
                case 'high':
                    return todo.priority === 'high';
                default:
                    return true;
            }
        });
    }

    // Sort Todos
    setSort(sort) {
        this.currentSort = sort;
        document.querySelectorAll('.sort-btn').forEach(btn => {
            btn.classList.toggle('active', btn.dataset.sort === sort);
        });
        this.render();
    }

    getSortedTodos(todos) {
        const sorted = [...todos];
        switch (this.currentSort) {
            case 'priority':
                const priorityOrder = { high: 1, medium: 2, low: 3 };
                return sorted.sort((a, b) => priorityOrder[a.priority] - priorityOrder[b.priority]);
            case 'alpha':
                return sorted.sort((a, b) => a.text.localeCompare(b.text));
            case 'date':
            default:
                return sorted.sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt));
        }
    }

    // Clear Completed
    clearCompleted() {
        const completedCount = this.todos.filter(t => t.completed).length;
        if (completedCount === 0) {
            alert('No completed tasks to clear');
            return;
        }

        if (confirm(`Clear ${completedCount} completed task(s)?`)) {
            this.todos = this.todos.filter(t => !t.completed);
            this.saveToLocalStorage();
            this.render();
        }
    }

    // Export Data
    exportData() {
        const dataStr = JSON.stringify(this.todos, null, 2);
        const dataBlob = new Blob([dataStr], { type: 'application/json' });
        const url = URL.createObjectURL(dataBlob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `todos-${new Date().toISOString().split('T')[0]}.json`;
        link.click();
        URL.revokeObjectURL(url);
    }

    // Import Data
    importData(event) {
        const file = event.target.files[0];
        if (!file) return;

        const reader = new FileReader();
        reader.onload = (e) => {
            try {
                const imported = JSON.parse(e.target.result);
                if (Array.isArray(imported)) {
                    if (confirm('Replace existing tasks with imported data?')) {
                        this.todos = imported;
                        this.saveToLocalStorage();
                        this.render();
                        alert('Tasks imported successfully!');
                    }
                } else {
                    alert('Invalid file format');
                }
            } catch (err) {
                alert('Error reading file: ' + err.message);
            }
        };
        reader.readAsText(file);
    }

    // Reset App
    resetApp() {
        if (confirm('Are you sure you want to reset all tasks? This cannot be undone.')) {
            this.todos = [];
            this.currentFilter = 'all';
            this.currentSort = 'date';
            localStorage.removeItem('todos');
            this.render();
        }
    }

    // Show Task Details
    showTaskDetails(id) {
        const todo = this.todos.find(t => t.id === id);
        if (!todo) return;

        const modal = document.getElementById('taskModal');
        const modalBody = document.getElementById('modalBody');
        const createdDate = new Date(todo.createdAt).toLocaleDateString('en-US', {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        });

        modalBody.innerHTML = `
            <p><strong>Task:</strong> ${this.escapeHtml(todo.text)}</p>
            <p><strong>Priority:</strong> <span class="priority-badge ${todo.priority}">${todo.priority.charAt(0).toUpperCase() + todo.priority.slice(1)}</span></p>
            <p><strong>Status:</strong> ${todo.completed ? '<span style="color: var(--success-color);">✓ Completed</span>' : '<span style="color: var(--warning-color);">⏳ Active</span>'}</p>
            <p><strong>Created:</strong> ${createdDate}</p>
            <p><strong>ID:</strong> <code style="background: var(--light-gray); padding: 4px 8px; border-radius: 4px;">${todo.id}</code></p>
        `;

        modal.classList.add('show');
    }

    closeModal() {
        document.getElementById('taskModal').classList.remove('show');
    }

    // Render
    render() {
        const filtered = this.getFilteredTodos();
        const sorted = this.getSortedTodos(filtered);
        const todoList = document.getElementById('todoList');
        const emptyState = document.getElementById('emptyState');

        // Update stats
        this.updateStats();

        if (sorted.length === 0) {
            todoList.innerHTML = '';
            emptyState.classList.add('show');
            return;
        }

        emptyState.classList.remove('show');
        todoList.innerHTML = sorted.map(todo => this.createTodoElement(todo)).join('');

        // Attach event listeners to new elements
        todoList.querySelectorAll('.checkbox').forEach(checkbox => {
            checkbox.addEventListener('change', (e) => {
                this.toggleTodo(parseInt(e.target.dataset.id));
            });
        });

        todoList.querySelectorAll('.delete-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                this.deleteTodo(parseInt(e.target.closest('.delete-btn').dataset.id));
            });
        });

        todoList.querySelectorAll('.details-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                this.showTaskDetails(parseInt(e.target.closest('.details-btn').dataset.id));
            });
        });
    }

    createTodoElement(todo) {
        const date = new Date(todo.createdAt).toLocaleDateString('en-US', {
            month: 'short',
            day: 'numeric'
        });

        return `
            <div class="todo-item priority-${todo.priority} ${todo.completed ? 'completed' : ''}">
                <input 
                    type="checkbox" 
                    class="checkbox" 
                    ${todo.completed ? 'checked' : ''}
                    data-id="${todo.id}"
                >
                <div class="todo-content">
                    <div class="todo-text">${this.escapeHtml(todo.text)}</div>
                    <div class="todo-meta">
                        <span class="priority-badge ${todo.priority}">
                            <i class="fas fa-flag"></i> ${todo.priority.charAt(0).toUpperCase() + todo.priority.slice(1)}
                        </span>
                        <span class="todo-date">
                            <i class="fas fa-calendar"></i> ${date}
                        </span>
                    </div>
                </div>
                <div class="todo-actions">
                    <button class="action-btn details-btn" data-id="${todo.id}" title="View details">
                        <i class="fas fa-info-circle"></i>
                    </button>
                    <button class="action-btn delete-btn" data-id="${todo.id}" title="Delete">
                        <i class="fas fa-trash"></i>
                    </button>
                </div>
            </div>
        `;
    }

    updateStats() {
        const total = this.todos.length;
        const completed = this.todos.filter(t => t.completed).length;
        const active = total - completed;
        const completionPercentage = total > 0 ? Math.round((completed / total) * 100) : 0;

        document.getElementById('totalCount').textContent = total;
        document.getElementById('activeCount').textContent = active;
        document.getElementById('completedCount').textContent = completed;
        document.getElementById('footerStats').textContent = `${active} active • ${completed} completed • ${completionPercentage}% done`;
    }

    escapeHtml(text) {
        const map = {
            '&': '&amp;',
            '<': '&lt;',
            '>': '&gt;',
            '"': '&quot;',
            "'": '&#039;'
        };
        return text.replace(/[&<>"']/g, m => map[m]);
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new TodoApp();
});
