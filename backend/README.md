Backend FastAPI implementation for the PIM project.

Endpoints:
- POST /studies/  -> create a study (requires auth token)
- GET  /studies/{id} -> fetch a study (requires auth token)
- GET  /audit/ -> audit log (requires auth token)
- GET  /health/ -> health check

Auth (implementation):
- Use the auth module to authenticate users in tests. This implementation includes sample users admin and researcher.
