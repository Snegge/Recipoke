# Endpunktnachweise

Generiert aus `openapi.yaml`; alle Zeilen werden von `tests/api_contract_smoke.py` gegen echte HTTP-Antworten geprüft. 204: leerer Body; JSON: Schema plus fachliche Assertions; Bilder: erwartete Bytes. Der Coverage-Abgleich verlangt jede der untenstehenden Operationen.

| Operation | Beispielblock in requests.http | Automatisierter Nachweis |
|---|---|---|
| `DELETE /api/account/avatar` | `delete_api_account_avatar` | Erfolgscode + Antwortinhalt |
| `PUT /api/account/avatar` | `put_api_account_avatar` | Erfolgscode + Antwortinhalt |
| `PUT /api/account/profile` | `put_api_account_profile` | Erfolgscode + Antwortinhalt |
| `GET /api/accounts/{id}/avatar` | `get_api_accounts_id_avatar` | Erfolgscode + Antwortinhalt |
| `GET /api/admin/accounts` | `get_api_admin_accounts` | Erfolgscode + Antwortinhalt |
| `PUT /api/admin/accounts/{id}/status` | `put_api_admin_accounts_id_status` | Erfolgscode + Antwortinhalt |
| `GET /api/admin/invitations` | `get_api_admin_invitations` | Erfolgscode + Antwortinhalt |
| `POST /api/admin/invitations` | `post_api_admin_invitations` | Erfolgscode + Antwortinhalt |
| `DELETE /api/admin/invitations/{id}` | `delete_api_admin_invitations_id` | Erfolgscode + Antwortinhalt |
| `POST /api/auth/login` | `post_api_auth_login` | Erfolgscode + Antwortinhalt |
| `POST /api/auth/logout` | `post_api_auth_logout` | Erfolgscode + Antwortinhalt |
| `GET /api/auth/me` | `get_api_auth_me` | Erfolgscode + Antwortinhalt |
| `POST /api/auth/password` | `post_api_auth_password` | Erfolgscode + Antwortinhalt |
| `GET /api/cookbook-invitations` | `get_api_cookbook_invitations` | Erfolgscode + Antwortinhalt |
| `POST /api/cookbook-invitations/{id}` | `post_api_cookbook_invitations_id` | Erfolgscode + Antwortinhalt |
| `GET /api/cookbooks` | `get_api_cookbooks` | Erfolgscode + Antwortinhalt |
| `POST /api/cookbooks` | `post_api_cookbooks` | Erfolgscode + Antwortinhalt |
| `GET /api/cookbooks/{cookbookId}/recipes` | `get_api_cookbooks_cookbookId_recipes` | Erfolgscode + Antwortinhalt |
| `POST /api/cookbooks/{cookbookId}/recipes` | `post_api_cookbooks_cookbookId_recipes` | Erfolgscode + Antwortinhalt |
| `DELETE /api/cookbooks/{cookbookId}/recipes/{id}` | `delete_api_cookbooks_cookbookId_recipes_id` | Erfolgscode + Antwortinhalt |
| `GET /api/cookbooks/{cookbookId}/recipes/{id}` | `get_api_cookbooks_cookbookId_recipes_id` | Erfolgscode + Antwortinhalt |
| `PUT /api/cookbooks/{cookbookId}/recipes/{id}` | `put_api_cookbooks_cookbookId_recipes_id` | Erfolgscode + Antwortinhalt |
| `DELETE /api/cookbooks/{cookbookId}/recipes/{id}/image` | `delete_api_cookbooks_cookbookId_recipes_id_image` | Erfolgscode + Antwortinhalt |
| `GET /api/cookbooks/{cookbookId}/recipes/{id}/image` | `get_api_cookbooks_cookbookId_recipes_id_image` | Erfolgscode + Antwortinhalt |
| `PUT /api/cookbooks/{cookbookId}/recipes/{id}/image` | `put_api_cookbooks_cookbookId_recipes_id_image` | Erfolgscode + Antwortinhalt |
| `DELETE /api/cookbooks/{id}` | `delete_api_cookbooks_id` | Erfolgscode + Antwortinhalt |
| `GET /api/cookbooks/{id}` | `get_api_cookbooks_id` | Erfolgscode + Antwortinhalt |
| `PUT /api/cookbooks/{id}` | `put_api_cookbooks_id` | Erfolgscode + Antwortinhalt |
| `DELETE /api/cookbooks/{id}/image` | `delete_api_cookbooks_id_image` | Erfolgscode + Antwortinhalt |
| `GET /api/cookbooks/{id}/image` | `get_api_cookbooks_id_image` | Erfolgscode + Antwortinhalt |
| `PUT /api/cookbooks/{id}/image` | `put_api_cookbooks_id_image` | Erfolgscode + Antwortinhalt |
| `DELETE /api/cookbooks/{id}/invitations/{userId}` | `delete_api_cookbooks_id_invitations_userId` | Erfolgscode + Antwortinhalt |
| `POST /api/cookbooks/{id}/leave` | `post_api_cookbooks_id_leave` | Erfolgscode + Antwortinhalt |
| `GET /api/cookbooks/{id}/members` | `get_api_cookbooks_id_members` | Erfolgscode + Antwortinhalt |
| `POST /api/cookbooks/{id}/members` | `post_api_cookbooks_id_members` | Erfolgscode + Antwortinhalt |
| `DELETE /api/cookbooks/{id}/members/{userId}` | `delete_api_cookbooks_id_members_userId` | Erfolgscode + Antwortinhalt |
| `PUT /api/cookbooks/{id}/members/{userId}` | `put_api_cookbooks_id_members_userId` | Erfolgscode + Antwortinhalt |
| `POST /api/invitations/redeem` | `post_api_invitations_redeem` | Erfolgscode + Antwortinhalt |
| `POST /api/invitations/validate` | `post_api_invitations_validate` | Erfolgscode + Antwortinhalt |
| `POST /api/recipes/import` | `post_api_recipes_import` | 503 + `code=ai_not_configured` (lokaler Anbieter-Ausfall) |
| `GET /api/shopping-list-invitations` | `get_api_shopping_list_invitations` | Erfolgscode + Antwortinhalt |
| `GET /api/shopping-lists` | `get_api_shopping_lists` | Erfolgscode + Antwortinhalt |
| `POST /api/shopping-lists` | `post_api_shopping_lists` | Erfolgscode + Antwortinhalt |
| `DELETE /api/shopping-lists/{listId}` | `delete_api_shopping_lists_listId` | Erfolgscode + Antwortinhalt |
| `GET /api/shopping-lists/{listId}` | `get_api_shopping_lists_listId` | Erfolgscode + Antwortinhalt |
| `PUT /api/shopping-lists/{listId}` | `put_api_shopping_lists_listId` | Erfolgscode + Antwortinhalt |
| `POST /api/shopping-lists/{listId}/invitations` | `post_api_shopping_lists_listId_invitations` | Erfolgscode + Antwortinhalt |
| `DELETE /api/shopping-lists/{listId}/invitations/{id}` | `delete_api_shopping_lists_listId_invitations_id` | Erfolgscode + Antwortinhalt |
| `POST /api/shopping-lists/{listId}/invitations/{id}/respond` | `post_api_shopping_lists_listId_invitations_id_respond` | Erfolgscode + Antwortinhalt |
| `POST /api/shopping-lists/{listId}/items` | `post_api_shopping_lists_listId_items` | Erfolgscode + Antwortinhalt |
| `DELETE /api/shopping-lists/{listId}/items/{id}` | `delete_api_shopping_lists_listId_items_id` | Erfolgscode + Antwortinhalt |
| `PUT /api/shopping-lists/{listId}/items/{id}` | `put_api_shopping_lists_listId_items_id` | Erfolgscode + Antwortinhalt |
| `PUT /api/shopping-lists/{listId}/items/{id}/purchased` | `put_api_shopping_lists_listId_items_id_purchased` | Erfolgscode + Antwortinhalt |
| `DELETE /api/shopping-lists/{listId}/items/{id}/reservation` | `delete_api_shopping_lists_listId_items_id_reservation` | Erfolgscode + Antwortinhalt |
| `POST /api/shopping-lists/{listId}/items/{id}/reservation` | `post_api_shopping_lists_listId_items_id_reservation` | Erfolgscode + Antwortinhalt |
| `POST /api/shopping-lists/{listId}/items/{id}/restore` | `post_api_shopping_lists_listId_items_id_restore` | Erfolgscode + Antwortinhalt |
| `POST /api/shopping-lists/{listId}/leave` | `post_api_shopping_lists_listId_leave` | Erfolgscode + Antwortinhalt |
| `DELETE /api/shopping-lists/{listId}/members/{userId}` | `delete_api_shopping_lists_listId_members_userId` | Erfolgscode + Antwortinhalt |
| `POST /api/shopping-lists/{listId}/transfer` | `post_api_shopping_lists_listId_transfer` | Erfolgscode + Antwortinhalt |
| `GET /api/units` | `get_api_units` | Erfolgscode + Antwortinhalt |
| `GET /health` | `get_health` | Erfolgscode + Antwortinhalt |
