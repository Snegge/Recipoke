# Quellen und Beleggrenzen

Stand: 18.11.2026. B = aktuelles Backend-Repository; F = eindeutig zugehöriges lokales Schwester-Repository `RecipeAtlasFrontend`. Dateipfade benennen die untersuchten Quellen; Repository-Links zeigen die jeweilige aktuelle Fassung. F-Quellen waren lokal, teils uncommittet und nicht mit veröffentlicht. Der historische Ausgangsstand wurde bei der Übernahme anhand von 437 Datei-Hashes geprüft; die einmalige lokale Hashdatei wurde danach entfernt. Keine Geheimnisdateien oder Datenbankinhalte wurden ausgewertet.

## Q-01 – Produkt, Vorlagen und Architektur

- B: [README](../../../README.md), [Architektur](../../architecture/README.md), [ADR 001](../../architecture/adr/001-modular-monolith.md), [ADR 005](../../architecture/adr/005-sqlite-images.md), [ADR 017](../../architecture/adr/017-cloud-deployment.md).
- F: README (`RecipeAtlasFrontend/README.md`), Architektur (`RecipeAtlasFrontend/docs/architecture.md`).
- Hochschulvorlagen: Beispielprojekt (`Hochschulvorlagen/Beispielprojekt Produktvision und User Stories.pdf`), Story-Template (`Hochschulvorlagen/Template User Stories.pdf`), Szenario-Spickzettel (`Hochschulvorlagen/Szenario-Spickzettel v02.pdf`).
- Lokale Textauszüge: [Beispiel](Beispielprojekt%20Produktvision%20und%20User%20Stories.txt), [Template](Template%20User%20Stories.txt), [Spickzettel](Szenario-Spickzettel%20v02.txt). Mit Python-Standardbibliothek aus PDF-Textströmen und eingebetteten Unicode-Tabellen extrahiert, keine Installation. Layout, Fettmarkierungen und Seitenumbrüche werden nicht vollständig reproduziert. Insbesondere wurde keine konkrete Core-Auswahl aus der Fettmarkierung des fachfremden Beispiels abgeleitet.

## Q-02 – Routen und Sitzungen

- F: Hauptrouten (`RecipeAtlasFrontend/src/app/app-routing.module.ts`), Rezeptrouten (`RecipeAtlasFrontend/src/app/features/recipes/recipes-routing.module.ts`), Kochbuch-Guard (`RecipeAtlasFrontend/src/app/core/guards/cookbook.guard.ts`), AuthService (`RecipeAtlasFrontend/src/app/core/services/auth.service.ts`), Login (`RecipeAtlasFrontend/src/app/features/auth/pages/login/login.component.ts`), Login-Template (`RecipeAtlasFrontend/src/app/features/auth/pages/login/login.component.html`).
- B: [Auth-Endpunkte](../../../backend/RecipeAtlas.Api/Features/Authentication/Api/AuthenticationEndpoints.cs), [LoginInput](../../../backend/RecipeAtlas.Api/Features/Authentication/Api/AuthenticationContracts.cs), [Konto-DTOs](../../../backend/RecipeAtlas.Api/Features/Accounts/Application/AccountContracts.cs), [Programmstart und Identity](../../../backend/RecipeAtlas.Api/Program.cs), [Einladung und persönliches Kochbuch](../../../backend/RecipeAtlas.Api/Features/Accounts/Application/Invitations.cs).

## Q-03 – Kochbuchkontext und Rechte

- B: [Endpunkte](../../../backend/RecipeAtlas.Api/Features/Cookbooks/Api/CookbookEndpoints.cs), [DTOs und Validierung](../../../backend/RecipeAtlas.Api/Features/Cookbooks/Application/CookbookContracts.cs), [Zugriff](../../../backend/RecipeAtlas.Api/Features/Cookbooks/Application/CookbookAccess.cs), [Domain und Rollen](../../../backend/Recipoke.Domain/Cookbooks/Cookbook.cs).
- F: Übersicht (`RecipeAtlasFrontend/src/app/features/cookbooks/pages/cookbook-overview/cookbook-overview.component.ts`), Template (`RecipeAtlasFrontend/src/app/features/cookbooks/pages/cookbook-overview/cookbook-overview.component.html`), CookbookService (`RecipeAtlasFrontend/src/app/core/services/cookbook.service.ts`).

## Q-04 – Rezeptvertrag, Speicherung und Suche

- B: [Endpunkte](../../../backend/RecipeAtlas.Api/Features/Recipes/Api/RecipeEndpoints.cs), [DTOs](../../../backend/RecipeAtlas.Api/Features/Recipes/Application/RecipeContracts.cs), [Validierung](../../../backend/RecipeAtlas.Api/Features/Recipes/Application/RecipeValidation.cs), [Suche und Seiteneinteilung](../../../backend/RecipeAtlas.Api/Features/Recipes/Application/ListRecipes.cs), [Domain](../../../backend/Recipoke.Domain/Recipes/Recipe.cs), [OpenAPI-Datenstand](../../../contracts/recipoke.openapi.json).
- F: API-Service (`RecipeAtlasFrontend/src/app/core/services/recipe-api.service.ts`), Modelle (`RecipeAtlasFrontend/src/app/core/models/recipe.model.ts`), Liste (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-list/recipe-list.component.ts`), Listen-Template (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-list/recipe-list.component.html`).

## Q-05 – Editor, Bild und Konflikte

- F: Editor-Template (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-editor/recipe-editor.component.html`), Koordinator (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-editor/recipe-editor-coordinator.ts`), Formular (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-editor/recipe-editor-form.ts`), Bildzustand (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-editor/recipe-editor-photo.ts`), Bildaufbereitung (`RecipeAtlasFrontend/src/app/core/utils/photo.ts`), Konfliktvergleich (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-editor/recipe-conflict-review.ts`).
- B: [Update](../../../backend/RecipeAtlas.Api/Features/Recipes/Application/UpdateRecipe.cs), [Delete](../../../backend/RecipeAtlas.Api/Features/Recipes/Application/DeleteRecipe.cs), [Bild-Upload](../../../backend/RecipeAtlas.Api/Common/Application/ImageUpload.cs), [Versionsvorbedingung](../../../backend/RecipeAtlas.Api/Common/Application/VersionPrecondition.cs), [Konflikt-Betriebsanleitung](../../shared-editing.md).

## Q-06 – Kochen und lokale Interaktion

- F: Detail-Komponente (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-detail/recipe-detail.component.ts`), Template (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-detail/recipe-detail.component.html`), Mengenberechnung (`RecipeAtlasFrontend/src/app/core/utils/quantity.ts`).
- B: [Mengenvertrag](../../quantity-strings.md), [Einheiten](../../../backend/Recipoke.Domain/Quantities/MeasurementUnits.json).

## Q-07 – Erweiterungen

- B: [Importvertrag](../../../backend/RecipeAtlas.Api/Features/RecipeImports/Contracts/RecipeImportContracts.cs), [Import-Endpunkt](../../../backend/RecipeAtlas.Api/Features/RecipeImports/Api/RecipeImportEndpoints.cs), [Social-Import](../../social-description-import.md), [Konten und Kochbücher](../../accounts-and-cookbooks.md), [Shopping-Endpunkte](../../../backend/RecipeAtlas.Api/Features/Shopping/Api/ShoppingEndpoints.cs), [Einkaufslisten-Anleitung](../../shared-shopping-lists.md), [PWA-ADR](../../architecture/adr/016-installable-webapp.md).
- F: PWA (`RecipeAtlasFrontend/docs/pwa.md`), Darstellung – lokale Änderungen (`RecipeAtlasFrontend/docs/appearance.md`), Importdialog (`RecipeAtlasFrontend/src/app/features/recipes/components/recipe-import-dialog/recipe-import-dialog.component.ts`).

## Q-08 – Stack und historische Prüfberichte

- B: [API-Projekt](../../../backend/RecipeAtlas.Api/Recipoke.Api.csproj), [Domain-Projekt](../../../backend/Recipoke.Domain/Recipoke.Domain.csproj), [Providerwahl](../../../backend/RecipeAtlas.Api/Infrastructure/Persistence/PersistenceRegistration.cs), [yt-dlp-Pins](../../../tools/requirements-yt-dlp.txt), [Cloud-Prüfbericht vom 29.10.2026](../../verification/cloud-deployment.md), [Shared-Editing-Nachweise](../../verification/shared-editing-fixes.md).
- F: package.json (`RecipeAtlasFrontend/package.json`), Lockfile (`RecipeAtlasFrontend/package-lock.json`), Darstellungs-Prüfbericht (`RecipeAtlasFrontend/docs/verification/appearance.md`).
- Vorhandene Tests, nur als Quelltext-/Dateinachweis: [RecipeOperationTests](../../../tests/Recipoke.Tests/RecipeOperationTests.cs), [ConcurrencyTests](../../../tests/Recipoke.Tests/ConcurrencyTests.cs), [AccountBoundaryTests](../../../tests/Recipoke.Tests/AccountBoundaryTests.cs), Frontend-Detailtests (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-detail/recipe-detail.component.spec.ts`), Frontend-Editortests (`RecipeAtlasFrontend/src/app/features/recipes/pages/recipe-editor/recipe-editor.component.spec.ts`).
- Visuell gelesene bestehende Screenshots: mobiler Editor (`RecipeAtlasFrontend/docs/verification/appearance/generated/mobile-recipe-editor-dark.png`), mobile Detailseite (`RecipeAtlasFrontend/docs/verification/appearance/generated/mobile-recipe-detail-dark.png`). Diese synthetischen historischen Ansichten belegen keine neue Laufzeitprüfung.

Historische Testzahlen gelten nur für die jeweils dort angegebenen Revisionen. Sie wurden für diesen Projektentwurf weder wiederholt noch auf den aktuellen, lokal geänderten Frontend-Stand übertragen.

## Q-09 – Gemeinsame Einkaufsliste: neuer Main-Nachweis

- B: [Endpunkte](../../../backend/RecipeAtlas.Api/Features/Shopping/Api/ShoppingEndpoints.cs), [DTOs](../../../backend/RecipeAtlas.Api/Features/Shopping/Application/ShoppingContracts.cs), [Transaktionen](../../../backend/RecipeAtlas.Api/Infrastructure/Persistence/WriteTransaction.cs), [Domänentests](../../../tests/Recipoke.Tests/ShoppingTests.cs), [HTTP-Prüfungen](../../../tests/shopping_integration.py), [Live-Events](../../../tests/shopping_events.mjs), [Browserablauf](../../../tests/shopping_browser.mjs).
- F: aktuelles origin/main 92785e5c095518ea6f9947ad1585dc09e412edb9, separates Test-Checkout; Shopping-State, Service, Events und Komponenten stimmen mit Feature 2ccb6fd überein. Die uncommitteten Frontend-Arbeiten wurden nicht als Main-Nachweis verwendet oder verändert.
- [Ausgeführte Ergebnisse und Grenzen](../../verification/shared-shopping-main.md), [neuer mobiler Screenshot](../../verification/screenshots/shopping-main-mobile.png), [API-Zuordnung](../SHARED-SHOPPING-API.md).

Q-09 ergänzt die statische Bestandsaufnahme, ohne ältere Prüfstände umzudeuten.
