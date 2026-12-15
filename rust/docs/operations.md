# Crawlora PineDrama Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pinedrama | `pinedrama.browse` | `pinedrama-browse` | `GET /pinedrama/browse` | `cursor` (query String)<br>`count` (query i64) | `ApiKeyAuth` | `PinedramaBrowseResponse` |  |
| pinedrama | `pinedrama.drama` | `pinedrama-drama` | `GET /pinedrama/drama` | `collection_id` (query String required) | `ApiKeyAuth` | `PinedramaDramaResponse` |  |
| pinedrama | `pinedrama.filters` | `pinedrama-filters` | `GET /pinedrama/filters` | none | `ApiKeyAuth` | `PinedramaFiltersResponse` |  |
| pinedrama | `pinedrama.home` | `pinedrama-home` | `GET /pinedrama/home` | `scene` (query String enum{1, 5})<br>`cursor` (query String) | `ApiKeyAuth` | `PinedramaHomeResponse` |  |
| pinedrama | `pinedrama.recent` | `pinedrama-recent` | `GET /pinedrama/recent` | `days` (query String enum{7, 30})<br>`cursor` (query String)<br>`count` (query i64) | `ApiKeyAuth` | `PinedramaRecentResponse` |  |
| pinedrama | `pinedrama.scenes` | `pinedrama-scenes` | `GET /pinedrama/scenes` | none | `ApiKeyAuth` | `PinedramaScenesResponse` |  |
