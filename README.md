## FastAPI Social Feed (Learning Project)

A small social media feed backend built while learning FastAPI.
Authenticated users can:
- register/login
- upload image or video posts with captions
- view the feed
- delete their own posts

## Tech Stack

- FastAPI
- fastapi-users (JWT auth)
- SQLAlchemy (async) + SQLite (`aiosqlite`)
- ImageKit (file hosting)

## Project Structure

```text
.
├── main.py
├── pyproject.toml
├── README.md
└── app/
		├── app.py        # FastAPI app + routes
		├── db.py         # DB models and async session setup
		├── images.py     # ImageKit client config
		├── schemas.py    # Pydantic schemas
		└── users.py      # fastapi-users auth setup
```

## Quick Start

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -e .
```

3. Create a `.env` file in the project root:

```env
SECRET=your_jwt_secret
IMAGEKIT_PRIVATE_KEY=your_imagekit_private_key
IMAGEKIT_URL=your_imagekit_url_endpoint
```

4. Run the server:

```bash
python main.py
```

5. Open docs:
- Swagger UI: `http://localhost:8000/docs`

## Main API Endpoints

### Auth (from fastapi-users)
- `POST /auth/register`
- `POST /auth/jwt/login`
- `POST /auth/jwt/logout`
- `GET /auth/me`

### Feed & Posts
- `POST /upload` (auth required, multipart form)
	- fields: `file`, `caption`
- `GET /feed` (auth required)
- `DELETE /posts/{post_id}` (auth required, owner only)

## Example Flow

1. Register user: `POST /auth/register`
2. Login user: `POST /auth/jwt/login`
3. Copy `access_token` and send:

```http
Authorization: Bearer <token>
```

4. Upload a post via `POST /upload`
5. Read feed via `GET /feed`
6. Delete owned post via `DELETE /posts/{post_id}`

## Notes

- Database tables are created on app startup.
- Posts are stored with file metadata (`url`, `file_type`, `file_name`).
- Delete route enforces ownership before removal.

---

Built for practice and learning backend fundamentals with FastAPI.
