# Crawlora PineDrama JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pinedrama | `pinedrama.browse` | `pinedrama-browse` | `GET /pinedrama/browse` | `cursor` (query string)<br>`count` (query number) | `ApiKeyAuth` | `PinedramaBrowseResponse` |  |
| pinedrama | `pinedrama.drama` | `pinedrama-drama` | `GET /pinedrama/drama` | `collection_id` (query string required) | `ApiKeyAuth` | `PinedramaDramaResponse` |  |
| pinedrama | `pinedrama.filters` | `pinedrama-filters` | `GET /pinedrama/filters` | none | `ApiKeyAuth` | `PinedramaFiltersResponse` |  |
| pinedrama | `pinedrama.home` | `pinedrama-home` | `GET /pinedrama/home` | `scene` (query 1 \| 5)<br>`cursor` (query string) | `ApiKeyAuth` | `PinedramaHomeResponse` |  |
| pinedrama | `pinedrama.recent` | `pinedrama-recent` | `GET /pinedrama/recent` | `days` (query 7 \| 30)<br>`cursor` (query string)<br>`count` (query number) | `ApiKeyAuth` | `PinedramaRecentResponse` |  |
| pinedrama | `pinedrama.scenes` | `pinedrama-scenes` | `GET /pinedrama/scenes` | none | `ApiKeyAuth` | `PinedramaScenesResponse` |  |
