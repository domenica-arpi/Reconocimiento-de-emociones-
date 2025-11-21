# Reporte inicial de pruebas

Este archivo contiene un resumen inicial de la ejecución de pruebas creadas en la carpeta `pruebas/`.

Tests añadidos:

- `tests_unit.py` — Pruebas unitarias para helpers de Spotify (token y playlists) usando mocks.
- `tests_integration.py` — Pruebas de integración que validan acceso a vistas principales de `assessment` y redirecciones.
- `tests_functional.py` — Pruebas funcionales que realizan un flujo de inicio de sesión y guardan HTML como evidencia en `pruebas/evidence/`.

Ejecución:

Para ejecutar la suite de pruebas desde la raíz del proyecto (virtualenv activado):

```bash
python manage.py test pruebas
```

Resultados: (rellenar tras ejecutar). Aquí se puede pegar la salida de pytest/django test o capturas.

Ejecución real realizada el 21/11/2025:

```
Found 5 test(s).
Creating test database for alias 'default' ('file:memorydb_default?mode=memory&cache=shared')...
...
System check identified no issues (0 silenced).
test_login_and_detection_page_flow (pruebas.tests_functional.FunctionalTests.test_login_and_detection_page_flow) .. ok
test_access_assessment_views (pruebas.tests_integration.IntegrationTests.test_access_assessment_views) ... ok
test_spotify_login_redirect (pruebas.tests_integration.IntegrationTests.test_spotify_login_redirect) ... ok
test_obtener_token_spotify_success (pruebas.tests_unit.SpotifyUnitTests.test_obtener_token_spotify_success) ... ok
test_spotify_playlists_success (pruebas.tests_unit.SpotifyUnitTests.test_spotify_playlists_success) ... ok

----------------------------------------------------------------------
Ran 5 tests in 3.874s

OK
```

Notas importantes:
- Los tests unitarios para Spotify usan mocks; durante la ejecución los mocks imprimieron trazas de depuración simuladas dentro de la función `spotify_playlists` (esto es esperado y no indica llamadas reales a la API).
- Las pruebas funcionales guardaron dos archivos HTML de evidencia en `pruebas/evidence/`: `app_page.html` y `detectar_page.html`.

Recomendaciones:

- Para pruebas funcionales completas con ejecución de JS (detección en video) integrar Selenium o Playwright y un navegador headless.
- Añadir mocks más completos para Spotify y pruebas de error de red.
