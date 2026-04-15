import pytest
from httpx import AsyncClient
from app.models.blog.blog_model import BlogModel
from app.models.like.like_model import LikeModel
from sqlalchemy import select

from app.config.database import TestAsyncSessionLocal

@pytest.mark.asyncio
async def test_toggle_like(async_client: AsyncClient, test_db, user_token, create_user):
    # Create a blog post first
    blog_response = await async_client.post(
        "/api/v1/blog/post-blog",
        json={"title": "Test Blog", "content": "Test Content"},
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert blog_response.status_code == 201
    
    # Get the blog ID from the database
    async with TestAsyncSessionLocal() as session:
        result = await session.execute(select(BlogModel).where(BlogModel.title == "Test Blog"))
        blog = result.scalar_one()
        blog_id = str(blog.id)

    # Like the blog
    response = await async_client.post(
        f"/api/v1/like/toggle-like/{blog_id}",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 201
    assert response.json()["data"]["is_liked"] is True

    # Unlike the blog
    response = await async_client.post(
        f"/api/v1/like/toggle-like/{blog_id}",
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 201
    assert response.json()["data"]["is_liked"] is False
