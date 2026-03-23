# Hangarin: Task & To-Do Manager

> A modern, Django-based task management system designed to help students break down large goals into manageable subtasks.

Hangarin is built with a custom **Palawan State University (PSU) Student Theme**, featuring a soft peach and navy palette to match the university's visual identity. It serves as a focused academic dashboard for tracking portfolios, daily assignments, and long-term academic projects.

---

## 🎯 Core Features & Architecture

Hangarin is structured around 5 key entities to manage workload efficiently:

* **Tasks:** The core assignments or projects. Each task tracks a title, detailed description, deadline, status, category, and priority level.
* **SubTasks:** A connected checklist for each Task. Essential for breaking down large academic papers or projects into step-by-step actions.
* **Notes:** A vertical ledger of quick thoughts, links, or research snippets attached directly to a Task.
* **Categories:** Organizes Tasks into portfolios (e.g., *Academics, Personal, Projects*).
* **Priorities:** Defines urgency (e.g., *Critical, High, Medium, Low*).

### ⏱️ Audit Trails (The BaseModel)
Under the hood, every entity inherits from a custom abstract `BaseModel`. This ensures a robust metadata audit trail by automatically tracking:
* `created_at` — When the record was first entered into the system.
* `updated_at` — The exact timestamp of the last modification.

### 🛡️ Custom Admin Interface
The Django admin portal is heavily customized for rapid task management:
* **Task Filters & Search:** Filter by Status, Priority, and Category. Search instantly across Titles and Descriptions.
* **Custom Columns:** SubTasks display a custom `parent_task_name` column for immediate context.

---

## 💻 Local Setup Instructions

Follow these steps to get Hangarin running on your local machine.

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd Hangarin
```

### 2. Create and Activate a Virtual Environment
```bash
# Create the environment
python -m venv venv

# Activate (Linux/macOS)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install django faker
```

### 4. Run Migrations & Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser (Admin Access)
```bash
python manage.py createsuperuser
```

### 6. Seed the Database (Optional but Recommended)
Populate the database with sample Categories, Priorities, and 10 fully populated Faker-generated tasks:
```bash
python manage.py seed_data
```

### 7. Run the Local Development Server
```bash
python manage.py runserver
```
Navigate to `http://127.0.0.1:8000` to view the Student Dashboard!

---

## 📁 Project Structure

```text
Hangarin/
├── core/                   # Main Django project configuration
│   ├── settings.py         # Global settings (Database, Templates, Installed Apps)
│   ├── urls.py             # Root URL routing
│   ├── wsgi.py             # Production WSGI application
│   └── asgi.py
├── hangarin/               # The core Task Management app
│   ├── migrations/         # Database schema changes
│   ├── management/         # Custom management commands
│   │   └── commands/
│   │       └── seed_data.py # Faker DB seeding script
│   ├── models.py           # Database entities (Task, SubTask, Note, etc.)
│   ├── views.py            # CRUD logic and Class-Based Views
│   ├── urls.py             # App-level routing
│   ├── forms.py            # Styled Tailwind ModelForms
│   ├── admin.py            # Customized admin interface
│   └── context_processors.py # Injects Sidebar data globally
├── templates/              # PSU Theme HTML Templates
│   ├── base.html           # Main layout (Sidebar, Header, Nav)
│   └── hangarin/
│       ├── task_list.html           # The Dashboard Grid
│       ├── task_detail.html         # Rich detail view (Checklist & Notes)
│       ├── task_form.html           # Create & Edit views
│       └── task_confirm_delete.html # Deletion modal
├── db.sqlite3              # Local SQLite Database
├── manage.py               # Django CLI utility
└── README.md               # You are here
```

---

## 🎨 UI/UX Style Guide

Hangarin eschews standard "dark mode" tech aesthetics for a formal, clean **University Student Portal** layout.

* **The PSU Peach Palette:** The primary brand color is `#E9967A`. This is used for the prominent top header banner, primary action buttons, and active checklist states.
* **Secondary Navy:** Text, headings, and sidebars utilize a crisp Slate/Navy (`#1E293B`) against an off-white background (`#F8F9FA`) to maximize academic readability.
* **Card-Based Architecture:** Tasks are displayed as white, soft-shadowed cards with a 4px left-border accent defining their visual Priority.
* **Academic Status Badges:** Instead of neon indicators, statuses use muted tones:
  * `⏳ Pending` — Light Tan (`#FFF3CD`)
  * `✏️ In Progress` — Soft Orange (`#FFE4D6`)
  * `✅ Completed` — Sage Green (`#D4EDDA`)
* **Typography:** Utilizes standard, highly legible sans-serif stacks (Inter, System-ui) to mirror formal university software.

---

## 🚀 PythonAnywhere Deployment Guide

Deploying Hangarin to production via PythonAnywhere is straightforward. Follow this checklist:

### 1. Account & Console Setup
1. Create a [PythonAnywhere](https://www.pythonanywhere.com/) account.
2. Open a **Bash Console** from your dashboard.

### 2. Git Clone
Drop your code onto the server:
```bash
git clone <your-repo-url> my-project
```

### 3. Virtual Environment
In the Bash console, create and activate a `virtualenv` specifically for your project:
```bash
mkvirtualenv --python=/usr/bin/python3.10 myenv
pip install django faker
```

### 4. Web Tab Configuration
1. Go to the **Web** tab in PythonAnywhere and click **"Add a new web app"**.
2. Select **Manual configuration** (do *not* select Django autoconfig if you want full control).
3. Select your Python version (e.g., Python 3.10).
4. **Source code:** Set to `/home/yourusername/my-project`
5. **Working directory:** Set to `/home/yourusername/my-project`
6. **Virtualenv:** Set the path to the env you created: `/home/yourusername/.virtualenvs/myenv`

### 5. WSGI Configuration
In the Web tab, click the WSGI configuration file link (e.g., `/var/www/yourusername_pythonanywhere_com_wsgi.py`). Replace the contents with:

```python
import os
import sys

# Add your project directory to the sys.path
path = '/home/yourusername/my-project'
if path not in sys.path:
    sys.path.append(path)

# Set the Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'core.settings'

# Serve the application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```
*(Make sure to replace `yourusername` and `my-project` with your actual setup).*

### 6. Static Files Configuration (Web Tab)
To ensure the Django admin and Tailwind styles load correctly:
1. Under the **Static files** header, add:
   * **URL:** `/static/`
   * **Path:** `/home/yourusername/my-project/static`
2. Run collectstatic in your bash console:
```bash
cd ~/my-project
python manage.py collectstatic --noinput
```

### 7. Final Polish
* Ensure `ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']` is set in your `core/settings.py`.
* Ensure `DEBUG = False`.
* Run `python manage.py migrate` and create a superuser on the Bash console one last time if using a fresh production database.
* Return to the Web tab and hit **Reload**. Your site is now live!

---

## 🛠️ Troubleshooting & Deployment

Follow these tips if you encounter issues during local development or after pushing to PythonAnywhere.

### 1. The "Trinity" UI Fix (Broken Styles)
If your site loads but looks like plain HTML (missing Tailwind styles or images), follow these three steps:
1.  **Run collectstatic**: In your terminal/Bash console, run `python manage.py collectstatic --noinput`.
2.  **Verify Web Tab Mappings**: In the PythonAnywhere Web tab, ensure `/static/` is mapped to the correct absolute path (e.g., `/home/yourusername/my-project/static`).
3.  **Reload**: Always click the big green **Reload** button at the top of the Web tab after making changes.

### 2. Database Sync: `makemigrations` vs `migrate`
If you see an error like `no such table: hangarin_task`, your database is out of sync with your models.
*   `python manage.py makemigrations`: Use this when you've changed `models.py`. It creates the "blueprints" for the change.
*   `python manage.py migrate`: Use this to actually apply those blueprints to the `db.sqlite3` file. 

> [!IMPORTANT]
> Always run both commands in sequence when deploying to a new environment for the first time.

### 3. Populating the Dashboard (Seed Data)
To instantly fill your PSU Student Dashboard with 10 professional-looking Faker tasks, run:
```bash
python manage.py seed_data
```
This command manually creates the required **Categories** and **Priorities** before generating 10 tasks with associated **SubTasks** and **Notes**.

### 4. Common Syntax Gotchas: `ALLOWED_HOSTS`
When updating `ALLOWED_HOSTS` in `settings.py`, ensure all entries are strings (wrapped in quotes).
*   **Correct:** `ALLOWED_HOSTS = ['localhost', 'yourusername.pythonanywhere.com']`
*   **Incorrect:** `ALLOWED_HOSTS = [localhost]` (This will cause a `NameError`)

> [!TIP]
> If you are testing locally and want to allow everything, you can use `ALLOWED_HOSTS = ['*']`, but remember to restrict this in production!
