import argparse

from rich.console import Console
from rich.table import Table

from utils.storage import load_data, save_data

console = Console()

# ===================================
# ARGPARSE SETUP
# ===================================

parser = argparse.ArgumentParser(
    description="Project Management CLI Tool"
)

subparsers = parser.add_subparsers(dest="command")

# ===================================
# ADD USER
# ===================================

add_user_parser = subparsers.add_parser(
    "add-user",
    help="Add a new user"
)

add_user_parser.add_argument(
    "--name",
    required=True
)

add_user_parser.add_argument(
    "--email",
    required=True
)

# ===================================
# LIST USERS
# ===================================

subparsers.add_parser(
    "list-users",
    help="Display all users"
)

# ===================================
# ADD PROJECT
# ===================================

add_project_parser = subparsers.add_parser(
    "add-project",
    help="Add a project"
)

add_project_parser.add_argument(
    "--user",
    required=True
)

add_project_parser.add_argument(
    "--title",
    required=True
)

add_project_parser.add_argument(
    "--description",
    required=True
)

add_project_parser.add_argument(
    "--due-date",
    required=True
)

# ===================================
# LIST PROJECTS
# ===================================

subparsers.add_parser(
    "list-projects",
    help="Display all projects"
)

# ===================================
# SEARCH PROJECTS
# ===================================

search_project_parser = subparsers.add_parser(
    "search-projects",
    help="Search projects by user"
)

search_project_parser.add_argument(
    "--user",
    required=True
)

# ===================================
# UPDATE PROJECT
# ===================================

update_project_parser = subparsers.add_parser(
    "update-project",
    help="Update a project title"
)

update_project_parser.add_argument(
    "--old-title",
    required=True
)

update_project_parser.add_argument(
    "--new-title",
    required=True
)

# ===================================
# DELETE USER
# ===================================

delete_user_parser = subparsers.add_parser(
    "delete-user",
    help="Delete a user"
)

delete_user_parser.add_argument(
    "--email",
    required=True
)

# ===================================
# ADD TASK
# ===================================

add_task_parser = subparsers.add_parser(
    "add-task",
    help="Add a task"
)

add_task_parser.add_argument(
    "--project",
    required=True
)

add_task_parser.add_argument(
    "--title",
    required=True
)

add_task_parser.add_argument(
    "--assigned-to",
    required=True
)

# ===================================
# COMPLETE TASK
# ===================================

complete_task_parser = subparsers.add_parser(
    "complete-task",
    help="Mark task as completed"
)

complete_task_parser.add_argument(
    "--task-id",
    required=True
)

# ===================================
# LOAD DATA
# ===================================

args = parser.parse_args()

data = load_data()

# ===================================
# ADD USER
# ===================================

if args.command == "add-user":

    user = {
        "name": args.name,
        "email": args.email
    }

    data["users"].append(user)

    save_data(data)

    console.print(
        f"[green]User {args.name} added successfully[/green]"
    )

# ===================================
# LIST USERS
# ===================================

elif args.command == "list-users":

    table = Table(title="Users")

    table.add_column("Name")
    table.add_column("Email")

    for user in data["users"]:
        table.add_row(
            user["name"],
            user["email"]
        )

    console.print(table)

# ===================================
# ADD PROJECT
# ===================================

elif args.command == "add-project":

    project = {
        "user": args.user,
        "title": args.title,
        "description": args.description,
        "due_date": args.due_date,
        "tasks": []
    }

    data["projects"].append(project)

    save_data(data)

    console.print(
        f"[green]Project '{args.title}' added[/green]"
    )

# ===================================
# LIST PROJECTS
# ===================================

elif args.command == "list-projects":

    table = Table(title="Projects")

    table.add_column("User")
    table.add_column("Title")
    table.add_column("Due Date")

    for project in data["projects"]:
        table.add_row(
            project["user"],
            project["title"],
            project["due_date"]
        )

    console.print(table)

# ===================================
# SEARCH PROJECTS
# ===================================

elif args.command == "search-projects":

    table = Table(
        title=f"{args.user}'s Projects"
    )

    table.add_column("Project")
    table.add_column("Due Date")

    found = False

    for project in data["projects"]:

        if project["user"].lower() == args.user.lower():

            table.add_row(
                project["title"],
                project["due_date"]
            )

            found = True

    if found:
        console.print(table)
    else:
        console.print(
            "[red]No projects found[/red]"
        )

# ===================================
# UPDATE PROJECT
# ===================================

elif args.command == "update-project":

    updated = False

    for project in data["projects"]:

        if project["title"] == args.old_title:

            project["title"] = args.new_title

            updated = True

            break

    if updated:

        save_data(data)

        console.print(
            "[green]Project updated successfully[/green]"
        )

    else:

        console.print(
            "[red]Project not found[/red]"
        )

# ===================================
# DELETE USER
# ===================================

elif args.command == "delete-user":

    original_count = len(data["users"])

    data["users"] = [
        user
        for user in data["users"]
        if user["email"] != args.email
    ]

    if len(data["users"]) < original_count:

        save_data(data)

        console.print(
            "[green]User deleted successfully[/green]"
        )

    else:

        console.print(
            "[red]User not found[/red]"
        )

# ===================================
# ADD TASK
# ===================================

elif args.command == "add-task":

    found = False

    for project in data["projects"]:

        if project["title"] == args.project:

            task = {
                "id": len(project["tasks"]) + 1,
                "title": args.title,
                "assigned_to": args.assigned_to,
                "status": "Pending"
            }

            project["tasks"].append(task)

            found = True

            save_data(data)

            console.print(
                "[green]Task added successfully[/green]"
            )

            break

    if not found:

        console.print(
            "[red]Project not found[/red]"
        )

# ===================================
# COMPLETE TASK
# ===================================

elif args.command == "complete-task":

    task_id = int(args.task_id)

    found = False

    for project in data["projects"]:

        for task in project["tasks"]:

            if task["id"] == task_id:

                task["status"] = "Completed"

                found = True

                save_data(data)

                console.print(
                    "[green]Task completed[/green]"
                )

                break

    if not found:

        console.print(
            "[red]Task not found[/red]"
        )

else:

    parser.print_help()