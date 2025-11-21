from django.test import TestCase
from django.contrib.auth import get_user_model
import json


class IntegrationTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.username = 'inttester'
        self.password = 'pass12345'
        self.user = User.objects.create_user(username=self.username, password=self.password)

    def test_access_assessment_views(self):
        # Acceder a las vistas protegidas forzando login
        self.client.force_login(self.user)

        # Vista principal de assessment
        resp = self.client.get('/assessment/')
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Detectar emoción', msg_prefix='La vista principal debe contener el enlace de detectar')

        # Vista de detección
        resp2 = self.client.get('/assessment/detectar/')
        self.assertEqual(resp2.status_code, 200)
        # El HTML de la vista debe incluir el botón de detección
        self.assertContains(resp2, 'id="btnDetectar"')

    def test_spotify_login_redirect(self):
        # La vista de login de Spotify debe redirigir (302) al endpoint de autorización
        self.client.force_login(self.user)
        resp = self.client.get('/assessment/spotify/login/')
        self.assertIn(resp.status_code, (302, 301))
