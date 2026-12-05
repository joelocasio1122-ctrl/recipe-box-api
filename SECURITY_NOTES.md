# Security notes

## 2026-12-05 – Anonymous access baseline

- GET http://127.0.0.1:5000/recipes → 200 OK, returns recipe data (no auth required).
- PATCH http://127.0.0.1:5000/recipes/1 → 200 OK, recipe data is changed (no auth required).
- DELETE http://127.0.0.1:5000/recipes/2 → 204 No Content, recipe is removed; follow-up GET returns 404 (no auth required).