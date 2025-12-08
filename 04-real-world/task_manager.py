"""
Mini Project 1: Command Line Task Manager

Build a complete task management application.
Add features incrementally and commit often.
"""

class Task:
    """Represents a single task."""
    
    def __init__(self, title, priority="Medium", due_date=None):
        """Initialize a task."""
        # Your implementation
        pass
    
    def mark_complete(self):
        """Mark this task as complete."""
        # Your implementation
        pass
    
    def update_priority(self, new_priority):
        """Change task priority."""
        # Your implementation
        pass


class TaskManager:
    """Manages all tasks."""
    
    def __init__(self):
        """Initialize the task manager."""
        # Your implementation
        pass
    
    def add_task(self, task):
        """Add a new task."""
        # Your implementation
        pass
    
    def list_tasks(self, filter_by=None):
        """List tasks, optionally filtered."""
        # Your implementation
        pass
    
    def complete_task(self, task_id):
        """Mark a task as complete."""
        # Your implementation
        pass
    
    def save_to_file(self, filename):
        """Save tasks to a file."""
        # Your implementation
        pass
    
    def load_from_file(self, filename):
        """Load tasks from a file."""
        # Your implementation
        pass


def display_menu():
    """Show the main menu."""
    print("\n" + "="*40)
    print("Task Manager")
    print("="*40)
    print("1. Add Task")
    print("2. List All Tasks")
    print("3. List By Priority")
    print("4. Complete Task")
    print("5. Save & Exit")
    print("="*40)


def main():
    """Main application loop."""
    # Your implementation
    # Load existing tasks
    # Show menu
    # Handle user input
    # Save on exit
    pass


if __name__ == "__main__":
    main()