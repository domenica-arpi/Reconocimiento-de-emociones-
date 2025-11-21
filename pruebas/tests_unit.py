from django.test import TestCase, RequestFactory, override_settings
from unittest.mock import patch, Mock
from Assessment import views as assessment_views
import json


class SpotifyUnitTests(TestCase):
    def setUp(self):
        self.factory = RequestFactory()

    @override_settings(SPOTIFY_CLIENT_ID='id', SPOTIFY_CLIENT_SECRET='secret')
    @patch('Assessment.views.requests.post')
    def test_obtener_token_spotify_success(self, mock_post):
        # Simular respuesta exitosa de Spotify
        mock_resp = Mock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = {"access_token": "token123"}
        mock_post.return_value = mock_resp

        token = assessment_views.obtener_token_spotify()
        self.assertEqual(token, 'token123')

    @override_settings(SPOTIFY_CLIENT_ID='id', SPOTIFY_CLIENT_SECRET='secret')
    @patch('Assessment.views.requests.get')
    @patch('Assessment.views.obtener_token_spotify')
    def test_spotify_playlists_success(self, mock_token, mock_get):
        # Forzar token y simular respuesta de la API de Spotify
        mock_token.return_value = 'token123'

        mock_resp = Mock()
        mock_resp.status_code = 200
        mock_resp.json.return_value = {
            "playlists": {
                "items": [
                    {
                        "name": "Playlist Test",
                        "owner": {"display_name": "Artista Test"},
                        "images": [{"url": "http://example.com/cover.jpg"}],
                        "external_urls": {"spotify": "http://spotify.example/1"}
                    }
                ]
            }
        }
        mock_get.return_value = mock_resp

        request = self.factory.get('/')
        response = assessment_views.spotify_playlists(request, mood='happy')

        self.assertEqual(response.status_code, 200)
        # JsonResponse no expone .json() aquí, usar content
        data = json.loads(response.content)
        self.assertIn('playlists', data)
        self.assertTrue(len(data['playlists']) >= 1)
