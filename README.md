<<<<<<< HEAD
# AI Crop Disease Detection API

A FastAPI service that accepts crop images, checks and resizes them, requests a
structured diagnosis from a local Ollama vision model, and stores each result
in MySQL.

## Requirements

- Python 3.10 or newer
- MySQL server
- Ollama with the `qwen3.5:4b` model available

## Setup

From the project root, create and activate a virtual environment, then install
the dependencies:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and set the MySQL connection values for your
machine. Keep `.env` private; it is excluded from Git. Start MySQL, then
download the model and start Ollama:

```powershell
ollama pull qwen3.5:4b
```

Start the API from the project root:

```powershell
uvicorn app.main:app --reload
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.
The application creates its database tables at startup.

## API endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| `POST` | `/analyze_image/analyze_image` | Analyze one uploaded image (`file` form field). |
| `POST` | `/analyze_image/analyse/image/multi` | Analyze multiple uploaded images (`files` form field). |
| `GET` | `/analyze_image/analyze_image` | List saved analysis records. |
| `GET` | `/analyze_image/analyze_image/{analyze_id}` | Retrieve one saved analysis record. |
| `GET` | `/` | Return API name, version, and endpoint information. |

The upload validator accepts JPEG, PNG, and GIF images up to 15 MB. Images are
resized so neither dimension exceeds 1024 pixels before analysis.

## Project file guide

- `app/main.py` — creates the FastAPI application, initializes database tables,
  and registers the analysis router.
- `app/database.py` — reads MySQL settings, creates the SQLModel engine, and
  provides request-scoped database sessions.
- `app/model.py` — defines the SQL table that stores image paths and analysis
  results.
- `app/router/analyse_image.py` — implements image upload, batch analysis, and
  analysis retrieval endpoints.
- `app/services/image_processing.py` — validates, resizes, and saves uploaded
  image files.
- `app/services/ai_vision.py` — sends images to Ollama and validates its
  structured JSON response.
- `requirements.txt` — lists the Python packages needed by the application.
- `.env.example` — safe template for local database configuration.

Uploaded images in `uploads/`, the virtual environment, and local environment
files are intentionally excluded from Git.

## Request flow

```mermaid
flowchart TD
    A[Client uploads image] --> B[FastAPI upload endpoint]
    B --> C{Allowed image and size?}
    C -- No --> D[Return HTTP 400]
    C -- Yes --> E[Resize to at most 1024 pixels]
    E --> F[Save image under uploads/]
    F --> G[Send image to Ollama vision model]
    G --> H{Valid structured JSON?}
    H -- No or request error --> I[Return HTTP 502]
    H -- Yes --> J[Save image path and result in MySQL]
    J --> K[Return diagnosis to client]
    L[GET analysis endpoint] --> M[Read saved record(s) from MySQL]
```

## Preparing a Git upload

The ignore rules keep `.env`, virtual environments, Python cache files, and
uploaded images out of the commit. Git has been initialized locally. After
reviewing the files to be shared, connect the repository you created on GitHub:

```powershell
git add .
git status
git commit -m "Prepare crop disease detection API"
git branch -M main
git remote add origin https://github.com/OWNER/REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your own repository URL. Confirm `git status`
contains no secrets or private images before committing or pushing.
=======
# Crop_Disease_Detection
This API allows users to detect crop diseases using AI models. Users can upload images of crops, and the API will analyse the images to identify potential diseases and provide recommendations for treatment.
>>>>>>> a077151c67095ca11fb2c1fb56e252c4ed59e4fd
