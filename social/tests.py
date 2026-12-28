from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from .models import Post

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