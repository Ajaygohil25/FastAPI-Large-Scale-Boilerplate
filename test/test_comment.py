import pytest
from httpx import AsyncClient
from app.models.blog.blog_model import BlogModel
from app.models.comment.comment_model import CommentModel
from sqlalchemy import select

from app.config.database import TestAsyncSessionLocal

@pytest.mark.asyncio
async def test_comment_crud(async_client: AsyncClient, test_db, user_token, create_user):
    # Create a blog post
    blog_response = await async_client.post(
        "/api/v1/blog/post-blog",
        json={"title": "Comment Test Blog", "content": "Content"},
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert blog_response.status_code == 201

    async with TestAsyncSessionLocal() as session:
        result = await session.execute(select(BlogModel).where(BlogModel.title == "Comment Test Blog"))
        blog = result.scalar_one()
        blog_id = str(blog.id)

    # Post Comment
    comment_res = await async_client.post(
        "/api/v1/comment/post-comment",
        json={"comment": "Nice post!", "blog_id": blog_id},
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert comment_res.status_code == 201
    comment_id = comment_res.json()["data"]["id"]

    # Get Comments
    get_res = await async_client.get(f"/api/v1/comment/get-comments/{blog_id}")
    assert get_res.status_code == 200
    assert len(get_res.json()["data"]) > 0

    # Reply to Comment
    reply_res = await async_client.post(
        f"/api/v1/comment/reply-comment/{comment_id}",
        json={"reply": "Thanks!"},
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert reply_res.status_code == 201
    assert reply_res.json()["data"]["reply"] == "Thanks!"

    # Update Comment
    update_res = await async_client.patch(
        f"/api/v1/comment/update-comment/{comment_id}",
        json={"comment": "Updated comment"},
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert update_res.status_code == 200
    assert update_res.json()["data"]["comment"] == "Updated comment"

    # Delete Comment
    delete_res = await async_client.delete(
        f"/api/v1/comment/delete-comment/{comment_id}",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert delete_res.status_code == 200
