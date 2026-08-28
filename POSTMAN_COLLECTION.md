# API smoke-test flow
1. GET /health
2. Create the primary resources with POST endpoints.
3. Use returned IDs in subsequent GET/PATCH/POST workflow endpoints.
4. Verify error paths (409 conflicts, 400 validation, 404 missing resources).
