## Plan: FastAPI backend tests

Voeg een aparte `tests/`-map toe met routegerichte tests voor de bestaande FastAPI-app. Gebruik `pytest` als test runner en voeg het toe aan `requirements.txt`. Gebruik FastAPI `TestClient` (via de al aanwezige `httpx`) en reset de globale activiteiten-data per test.

**Stappen**
1. Voeg `pytest` toe aan `requirements.txt`; `pytest.ini` configureert al `pythonpath = .`, dus geen extra import- of pytest-configuratie nodig.
2. Maak `tests/conftest.py` met fixtures voor `TestClient` en een verse `deepcopy` van `src.app.activities` die via `monkeypatch` op de module wordt gezet. Daarmee blijven state-mutaties per test geïsoleerd en herstelt pytest de oorspronkelijke modulewaarde na afloop.
3. Maak `tests/test_app.py` met tests voor `GET /`, `GET /activities`, `POST /activities/{activity_name}/signup` en `DELETE /activities/{activity_name}/participants`, allemaal expliciet opgebouwd volgens Arrange-Act-Assert. Arrange zet benodigde fixtures/staat klaar, Act voert precies één request uit, Assert controleert statuscode, response body/redirect header en relevante state-mutatie. Dek succesvolle signup/unregister, onbekende activiteit, dubbele signup en unregister van een niet-ingeschreven student af.
4. Houd tests bij het huidige API-contract; wijzig `src/app.py` of voeg niet-bestaande validatie zoals deelnemerslimieten toe.

**Relevante bestanden**
- `/workspaces/skills-getting-started-with-github-copilot/src/app.py` — bestaand app-object, de `activities`-dict en de vier route-handlers vormen het testdoel.
- `/workspaces/skills-getting-started-with-github-copilot/pytest.ini` — bestaande root-importconfiguratie hergebruiken.
- `/workspaces/skills-getting-started-with-github-copilot/requirements.txt` — `pytest` toevoegen; `httpx` is al aanwezig voor `TestClient`.
- `/workspaces/skills-getting-started-with-github-copilot/tests/conftest.py` — gedeelde client- en state-isolatiefixtures.
- `/workspaces/skills-getting-started-with-github-copilot/tests/test_app.py` — tests van de API-routes.

**Verificatie**
1. `pytest --collect-only -q` — controleer dat alle tests uit de aparte map gevonden worden.
2. `pytest -q` — voer de volledige testsuite uit.

**Besluiten**
- `pytest` wordt toegevoegd aan `requirements.txt`, op verzoek gekozen boven een afzonderlijke dev-requirementsfile.
- Test uitsluitend bestaand backendgedrag; capaciteit-/volzetcontrole, frontendbrowsergedrag, CI-aanpassingen en refactors vallen buiten scope.
- Rootredirect expliciet testen zonder redirect automatisch te volgen, zodat status `307` en `Location: /static/index.html` toetsbaar zijn.
