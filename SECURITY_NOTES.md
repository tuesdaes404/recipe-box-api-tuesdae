2026-11-28
- GET /recipes → 200 OK, returns all recipes including is_public = false to an anonymous requester.
- PATCH /recipes/3 → 200 OK, lets an anonymous requester change the secret recipe.
- DELETE /recipes/3 → 204 NO CONTENT, lets an anonymous requester permanently delete the secret recipe.
