from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from .models import Post, Like

User = get_user_model()


class PostPermissionTests(APITestCase):
    def setUp(self):
        self.alice = User.objects.create_user(username="alice", password="pass12345")
        self.bob = User.objects.create_user(username="bob", password="pass12345")
        self.post = Post.objects.create(author=self.alice, content="Hello from Alice")
        self.detail_url = f"/api/posts/{self.post.id}/"

    def test_anonymous_can_read_feed(self):
        response = self.client.get("/api/posts/")
        self.assertEqual(response.status_code, 200)

    def test_anonymous_cannot_create_post(self):
        response = self.client.post("/api/posts/", {"content": "sneaky"})
        self.assertIn(response.status_code, [401, 403])
        self.assertEqual(Post.objects.count(), 1)

    def test_logged_in_user_can_create_post(self):
        self.client.force_authenticate(user=self.bob)
        response = self.client.post("/api/posts/", {"content": "Hi from Bob"})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Post.objects.get(id=response.data["id"]).author, self.bob)

    def test_owner_can_edit_own_post(self):
        self.client.force_authenticate(user=self.alice)
        response = self.client.patch(self.detail_url, {"content": "Edited"})
        self.assertEqual(response.status_code, 200)
        self.post.refresh_from_db()
        self.assertEqual(self.post.content, "Edited")

    def test_other_user_cannot_edit_post(self):
        self.client.force_authenticate(user=self.bob)
        response = self.client.patch(self.detail_url, {"content": "Hacked"})
        self.assertEqual(response.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.content, "Hello from Alice")

    def test_other_user_cannot_delete_post(self):
        self.client.force_authenticate(user=self.bob)
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, 403)
        self.assertTrue(Post.objects.filter(id=self.post.id).exists())

    def test_owner_can_delete_post(self):
        self.client.force_authenticate(user=self.alice)
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Post.objects.filter(id=self.post.id).exists())
        
        
class LikeTests(APITestCase):
    def setUp(self):
        self.alice = User.objects.create_user(username="alice", password="pass12345")
        self.bob = User.objects.create_user(username="bob", password="pass12345")
        self.post = Post.objects.create(author=self.alice, content="Like me")
        self.like_url = f"/api/posts/{self.post.id}/like/"
        self.unlike_url = f"/api/posts/{self.post.id}/unlike/"

    def test_anonymous_cannot_like(self):
        response = self.client.post(self.like_url)
        self.assertIn(response.status_code, [401, 403])
        self.assertEqual(Like.objects.count(), 0)

    def test_user_can_like_post(self):
        self.client.force_authenticate(user=self.bob)
        response = self.client.post(self.like_url)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Like.objects.count(), 1)

    def test_liking_twice_does_not_duplicate(self):
        self.client.force_authenticate(user=self.bob)
        self.client.post(self.like_url)
        response = self.client.post(self.like_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Like.objects.count(), 1)

    def test_user_can_unlike_post(self):
        Like.objects.create(user=self.bob, post=self.post)
        self.client.force_authenticate(user=self.bob)
        response = self.client.delete(self.unlike_url)
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Like.objects.count(), 0)

    def test_unliking_when_not_liked_is_harmless(self):
        self.client.force_authenticate(user=self.bob)
        response = self.client.delete(self.unlike_url)
        self.assertEqual(response.status_code, 200)

    def test_post_shows_like_count_and_liked_by_me(self):
        Like.objects.create(user=self.bob, post=self.post)
        self.client.force_authenticate(user=self.bob)
        response = self.client.get(f"/api/posts/{self.post.id}/")
        self.assertEqual(response.data["like_count"], 1)
        self.assertTrue(response.data["liked_by_me"])
        

class PaginationTests(APITestCase):
    def test_page_size_query_param(self):
        user = User.objects.create_user(username="carol", password="pass12345")
        for i in range(15):
            Post.objects.create(author=user, content=f"Post {i}")
        response = self.client.get("/api/posts/?page_size=5")
        self.assertEqual(len(response.data["results"]), 5)
        self.assertEqual(response.data["count"], 15)