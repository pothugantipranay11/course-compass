# 🧭 Course Compass – TU Wien

> Personalised master programme recommender with a 4-semester roadmap.
> Built with **FastAPI** · **SQLite** · **Jinja2** · **Docker**

---

## Features

* 🎯 Interest-based module recommendations
* 🎓 Optional bachelor background input for more personalised recommendations
* 🔎 Deepen mode: prioritises modules closely aligned with student interests
* 🌍 Explore mode: suggests modules from broader but relevant areas
* 💡 Explainable recommendations with "Why recommended?" descriptions
* ❄️☀️ Winter & Summer start support — roadmap adapts automatically
* 🗺️ 4-semester roadmap: **Intro → Core → Extension → Thesis**
* 📊 ECTS overview per semester
* 📚 Alternative module suggestions for each semester
* 🚀 REST API (`/api/`) + server-rendered HTML pages
* 🐳 Docker-ready with GitLab CI/CD pipeline

---

## Recommendation Logic

Course Compass generates personalised study roadmaps based on:

* Selected master programme
* Student interests
* Optional bachelor background topics
* Semester start (Winter or Summer)
* Recommendation mode (Deepen or Explore)

The system also provides explanations for recommended modules to improve transparency and help students understand why a module appears in their roadmap.

---

## Project Structure

```text
course-compass/
├── app/
│   ├── main.py              ← FastAPI app + page routes
│   ├── database.py          ← SQLite connection (SQLAlchemy)
│   ├── models.py            ← DB models: Program, Module, Interest
│   ├── schemas.py           ← Pydantic request/response schemas
│   ├── routers/
│   │   ├── programs.py      ← GET /api/programs/
│   │   └── recommender.py   ← POST /api/recommend/
│   ├── services/
│   │   └── recommender.py   ← Recommendation engine logic
│   └── data/
│       └── seed.py          ← DB seed (add new programmes here)
├── templates/               ← Jinja2 HTML pages
├── static/css/style.css     ← TU Wien branded stylesheet
├── tests/                   ← pytest unit tests
├── Dockerfile
├── docker-compose.yml
└── .gitlab-ci.yml
```

---

## Quick Start

### 1. Local Development

```bash
# Clone the repo
git clone <your-gitlab-repo-url>
cd course-compass

# Create virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app (auto-seeds DB on first start)
uvicorn app.main:app --reload --port 8000
```

Open http://localhost:8000

Create a roadmap by:

1. Selecting a programme
2. Choosing your interests
3. Optionally entering your bachelor background
4. Choosing either Deepen or Explore recommendation mode

### 2. Docker

```bash
docker-compose up --build
```

---

## API Endpoints

| Method | Endpoint                  | Description                    |
| ------ | ------------------------- | ------------------------------ |
| GET    | `/api/programs/`          | List all programmes            |
| GET    | `/api/programs/{id}`      | Get programme details          |
| GET    | `/api/programs/interests` | List all interest categories   |
| POST   | `/api/recommend/`         | Get personalised roadmap       |
| GET    | `/docs`                   | Interactive API docs (Swagger) |

### Example: POST /api/recommend/

```json
{
  "program_id": 1,
  "start_season": "W",
  "interest_keys": [
    "design",
    "technology",
    "sustainability"
  ],
  "bachelor_background": "machine learning, databases, statistics",
  "mode": "deepen"
}
```

---

## Adding a New Programme

1. Open `app/data/seed.py`
2. Copy an existing programme block
3. Add the new programme information and modules
4. Delete `course_compass.db` (or use a migration)
5. Restart the application to reseed the database

---

## Running Tests

```bash
pytest tests/ -v
```

---

## GitLab CI/CD

The `.gitlab-ci.yml` runs:

1. **test** — pytest on every merge request and push to main
2. **build** — builds and pushes Docker image to GitLab Container Registry
3. **deploy** — manual deployment via SSH

---

## Tech Stack

| Layer      | Technology              |
| ---------- | ----------------------- |
| Backend    | Python 3.11, FastAPI    |
| Database   | SQLite + SQLAlchemy 2.0 |
| Validation | Pydantic v2             |
| Templates  | Jinja2                  |
| Styling    | Vanilla CSS             |
| Container  | Docker + docker-compose |
| CI/CD      | GitLab CI               |
