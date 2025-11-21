from django.test import TestCase
from django.contrib.auth import get_user_model
import os


class FunctionalTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.username = 'functester'
        self.password = 'functestpw'
        self.user = User.objects.create_user(username=self.username, password=self.password)
        # Folder para guardar evidencias
        self.evidence_dir = os.path.join(os.path.dirname(__file__), 'evidence')
        os.makedirs(self.evidence_dir, exist_ok=True)

    def test_login_and_detection_page_flow(self):
        # Iniciar sesión y recorrer la interfaz principal -> detectar
        # Forzar login para evitar dependencias del backend de autenticación
        self.client.force_login(self.user)

        # Acceder a la app principal
        resp = self.client.get('/assessment/')
        self.assertEqual(resp.status_code, 200)
        # Guardar HTML como evidencia
        path_app = os.path.join(self.evidence_dir, 'app_page.html')
        with open(path_app, 'wb') as f:
            f.write(resp.content)

        # Acceder a la página de detección
        resp2 = self.client.get('/assessment/detectar/')
        self.assertEqual(resp2.status_code, 200)
        html = resp2.content.decode('utf-8')

        # Verificar que exista el botón que dispara la detección client-side
        self.assertIn('btnDetectar', html)

        # Guardar HTML de la página de detección como evidencia
        path_detect = os.path.join(self.evidence_dir, 'detectar_page.html')
        with open(path_detect, 'wb') as f:
            f.write(resp2.content)
