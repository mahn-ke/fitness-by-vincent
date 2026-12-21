# Settings the image's settings.main doesn't read from the environment.
# Copied into the web image as settings/fitness.py (config/Dockerfile).

from settings.main import *  # noqa: F403

# allauth binds the app's refresh tokens to a Django session, so the session
# has to live as long as the refresh token (REFRESH_TOKEN_LIFETIME in
# prod.env). Every token refresh saves the session and extends it again.
SESSION_COOKIE_AGE = REFRESH_TOKEN_LIFETIME_HOURS * 3600  # noqa: F405

# Keep the refresh token across refreshes. With rotation, a refresh whose
# response never reaches the phone (timeout, flaky mobile data) leaves the app
# holding the old, already invalidated token, and its next refresh ends the
# session. The session is still saved and extended on every refresh, and a
# logout still invalidates the token by ending the session it is bound to.
HEADLESS_JWT_ROTATE_REFRESH_TOKEN = False

# Serve the REST API as JSON only, without DRF's browsable HTML API. Its filter
# forms render a <select> holding every row of a filtered foreign key, and
# /api/v2/ingredientweightunit/ and /api/v2/ingredient-image/ filter on the
# ingredient (about 3 million rows). A crawler opening those pages in HTML on
# 2026-12-17 grew web from 0.4 to 9 GB in ten minutes and froze the Docker VM.
# The apps and the web UI request JSON; the API docs under /api/v2/schema/ are
# rendered by drf-spectacular and keep working.
REST_FRAMEWORK['DEFAULT_RENDERER_CLASSES'] = (  # noqa: F405
    'rest_framework.renderers.JSONRenderer',
)
