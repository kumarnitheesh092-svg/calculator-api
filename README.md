# Calculator API (FastAPI)

A simple calculator with **addition, subtraction, multiplication and division**.
Each operation has a **GET** endpoint (numbers in the URL) and a **POST** endpoint (numbers in JSON).

## Folder structure
```
calculator/
├── app/
│   ├── main.py              # creates the FastAPI app and connects the routers
│   ├── api/routes/          # one file per operation (addition.py, ...)
│   ├── schemas/             # request / response models (Pydantic)
│   └── services/            # calculator logic (pure Python)
├── tests/                   # pytest tests
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup (Windows, VS Code terminal)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run
```
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs to try every endpoint in the browser.

## Endpoints
| Operation      | GET                                          | POST (JSON body `{"a": 10, "b": 5}`) |
|----------------|----------------------------------------------|---------------------------------------|
| Addition       | `/api/v1/addition?a=10&b=5`                  | `/api/v1/addition`                    |
| Subtraction    | `/api/v1/subtraction?a=10&b=5`               | `/api/v1/subtraction`                 |
| Multiplication | `/api/v1/multiplication?a=10&b=5`            | `/api/v1/multiplication`              |
| Division       | `/api/v1/division?a=10&b=5`                  | `/api/v1/division`                    |

Response example:
```json
{"operation": "addition", "a": 10.0, "b": 5.0, "result": 15.0}
```
Dividing by zero returns **400** with a clear message.

## Test
```
pytest
```

## Branches
| Branch    | Purpose                                  |
|-----------|------------------------------------------|
| `main`    | first commit / project base              |
| `dev`     | development (stage 1)                    |
| `sandbox` | development + client testing (stage 2)   |
| `prod`    | final version for the client (stage 3)   |

Feature branches (made from `dev`): `feature/addition`, `feature/subtraction`,
`feature/multiplication`, `feature/division`. Bug fixes: `bug/<name>`.
