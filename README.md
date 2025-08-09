# 🧚‍♀️ Fake Name & Address Generator API

![UI Screenshot](app/static/demo-screenshot.png)

A dreamy, pastel-themed **Fake Data Generator API** built with **FastAPI** + **Faker**, perfect for demos, testing, or just sprinkling a little fairy magic into your workflow. ✨

## 🌸 Features

- 🌍 **Locale support** (`tr_TR`, `en_US`, `de_DE`, `fr_FR`, …)
- 🎲 **Seed support** for reproducible data
- 📋 **Field selection** (`id`, `name`, `email`, `address`, `phone`)
- 📦 Export as **JSON** or **CSV**
- 🪄 Prebuilt **Fairycore themed UI** at `/demo`
- 🐳 **Docker support** for instant deployment

## 🚀 Quick Start

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/YOUR-USERNAME/fake-name-address-api.git
cd fake-name-address-api
````

### 2️⃣ Run with Docker (Recommended)

```bash
docker build -t fake-gen .
docker run -p 9000:8000 fake-gen
```

🌐 **UI:** [http://localhost:9000/demo](http://localhost:9000/demo)
📜 **Docs:** [http://localhost:9000/docs](http://localhost:9000/docs)


### 3️⃣ Run Locally (Python)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

🌐 **UI:** [http://127.0.0.1:8000/demo](http://127.0.0.1:8000/demo)
📜 **Docs:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)


## 🛠 API Usage

**Endpoint:**

```
GET /v1/generate
```

**Query Parameters:**

| Name     | Type       | Default | Description                                                   |
| -------- | ---------- | ------- | ------------------------------------------------------------- |
| `count`  | int        | 1       | Number of records (1–100)                                     |
| `locale` | str        | tr\_TR  | Locale for data generation                                    |
| `seed`   | int (opt.) | null    | Set seed for reproducible output                              |
| `fields` | list\[str] | all     | Fields to include (`id`, `name`, `email`, `address`, `phone`) |


**Example Request:**

```bash
curl "http://localhost:9000/v1/generate?count=3&fields=name&fields=email&locale=en_US"
```

**Example Response:**

```json
{
  "count": 3,
  "locale": "en_US",
  "seed": null,
  "data": [
    {"name": "John Smith", "email": "jsmith@example.com"},
    {"name": "Alice Cooper", "email": "alicec@example.net"},
    {"name": "Mark Benson", "email": "markb@example.org"}
  ]
}
```


## 🎨 Fairycore Demo UI

The `/demo` route includes a soft pastel UI for instantly generating & exporting fake data.

✨ **UI Features:**

* Choose **count**, **locale**, and optional **seed**
* Pick which fields to include
* Export results as **JSON** or **CSV**
* **Copy JSON** to clipboard in one click
* Switch between **Table view** and **JSON view**
* Fully responsive & 🌸 fairycore themed

📍 **Access:**
[http://localhost:9000/demo](http://localhost:9000/demo)
*(Replace `9000` with your mapped port if different)*

---

## 📦 Tech Stack

* **Backend:** [FastAPI](https://fastapi.tiangolo.com/) + [Faker](https://faker.readthedocs.io/en/master/)
* **Frontend:** Vanilla JS + CSS (**Fairycore Theme**)
* **Containerization:** Docker
* **Testing:** pytest


## 🧑‍💻 Development

Run tests:

```bash
pytest -q
```

Watch mode:

```bash
uvicorn app.main:app --reload
```


## ⭐ Why Fork This?

* Clean, minimal, and **ready-to-use API** for generating fake data
* Easy to extend with extra fields (`company`, `job`, `iban`, …)
* UI included — works right after starting
* Perfect for demos, testing, and teaching API basics
* Runs **anywhere** — local Python or Docker container


## 📜 License

MIT — free to use, modify, and share. 🌷

