# 🧭 Course Compass – TU Wien

> Personalised master programme recommender with a 4-semester roadmap.  
> Built with **FastAPI** · **SQLite** · **Jinja2** · **Docker**

---

## Features

- 🎯 Interest-based module recommendations
- ❄️☀️ Winter & Summer start support — roadmap adapts automatically
- 🗺️ 4-semester roadmap: **Intro → Core → Extension → Thesis**
- 📊 ECTS overview per semester
- 🚀 REST API (`/api/`) + server-rendered HTML pages
- 🐳 Docker-ready with GitLab CI/CD pipeline

---

## Project Structure

```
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

Open [http://localhost:8000](http://localhost:8000)

### 2. Docker

```bash
docker-compose up --build
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | `/api/programs/` | List all programmes |
| GET    | `/api/programs/{id}` | Get programme details |
| GET    | `/api/programs/interests` | List all interest categories |
| POST   | `/api/recommend/` | Get personalised roadmap |
| GET    | `/docs` | Interactive API docs (Swagger) |

### Example: POST /api/recommend/

```json
{
  "program_id": 1,
  "start_season": "W",
  "interest_keys": ["design", "technology", "sustainability"]
}
```

---

## Adding a New Programme

1. Open `app/data/seed.py`
2. Copy the Architecture programme block
3. Fill in the new programme's data and modules
4. Delete `course_compass.db` (or use a migration)
5. Restart — the DB will be re-seeded automatically

---

## Running Tests

```bash
pytest tests/ -v
```

---

## GitLab CI/CD

The `.gitlab-ci.yml` runs:
1. **test** — pytest on every MR and push to `main`
2. **build** — builds & pushes Docker image to GitLab Container Registry
3. **deploy** — manual deploy via SSH (configure `SSH_PRIVATE_KEY`, `DEPLOY_HOST`, `DEPLOY_USER` in GitLab CI Variables)

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11, FastAPI |
| Database | SQLite + SQLAlchemy 2.0 |
| Validation | Pydantic v2 |
| Templates | Jinja2 |
| Styling | Vanilla CSS (TU Wien branded) |
| Container | Docker + docker-compose |
| CI/CD | GitLab CI |
