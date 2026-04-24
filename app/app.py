from fastapi import FastAPI, HTTPException,File, UploadFile, Form, Depends
from app.schemas import PostCreate
from app.db import create_db_and_tables, get_async_session, Post
from sqlalchemy import select

from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield



app = FastAPI(lifespan=lifespan)


@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    caption: str = Form(...),
    session: AsyncSession = Depends(get_async_session)
):
    post = Post(
        caption=caption,
        url=f"/files",
        file_type = "photo",
        file_name = "DN"
    )
    session.add(post)
    await session.commit()
    await session.refresh(post)
    return post

@app.get("/feed")
async def get_feed(
    session: AsyncSession = Depends(get_async_session)
    ):
    result = await session.execute(select(Post).order_by(Post.created_at.desc()) )
    posts = [row[0] for row in result.all()]
    post_data = [{
        "id": str(post.id),
        "caption": post.caption,
        "url": post.url,
        "file_type": post.file_type,
        "file_name": post.file_name,
        "created_at": post.created_at.isoformat()
    } for post in posts]

    return { "posts": post_data }