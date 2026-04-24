from fastapi import FastAPI, HTTPException
from app.schemas import PostCreate


app = FastAPI()

posts = {
    1: {
        'title': 'First Post',
        'content': 'This is the content of the first post.'
    }
}

@app.get("/posts")
def get_posts(limit: int | None = None):
    if limit is not None:
        return list(posts.values())[:limit]
    return posts

@app.get("/posts/{post_id}")
def get_post(post_id: int):
    if post_id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    
    return posts.get(post_id)


@app.post("/posts")
def create_post(post: PostCreate) -> PostCreate:
    new_id = max(posts.keys()) + 1 if posts else 1
    posts[new_id] = {"title": post.title, "content": post.content}
    return posts[new_id]

@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    if post_id not in posts:
        raise HTTPException(status_code=404, detail="Post not found")
    
    del posts[post_id]
    return {"detail": "Post deleted successfully"}

