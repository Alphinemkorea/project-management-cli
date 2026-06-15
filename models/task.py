class Task:
    """
    Represents a task.
    """

    id_counter = 1

    def __init__(self, title, assigned_to):
        self.id = Task.id_counter
        Task.id_counter += 1

        self.title = title
        self.assigned_to = assigned_to
        self.status = "Pending"

    def complete(self):
        self.status = "Completed"

    def __str__(self):
        return (
            f"Task ID: {self.id} | "
            f"{self.title} | "
            f"{self.status}"
        )