class Project:
    """
    Represents a project belonging to a user.
    """

    id_counter = 1

    def __init__(self, title, description, due_date):
        self.id = Project.id_counter
        Project.id_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date

        # A project can have many tasks
        self.tasks = []

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value.strip():
            raise ValueError("Project title cannot be empty")

        self._title = value

    def add_task(self, task):
        """
        Add a task to this project.
        """
        self.tasks.append(task)

    def __str__(self):
        return (
            f"Project ID: {self.id} | "
            f"Title: {self.title} | "
            f"Due Date: {self.due_date}"
        )