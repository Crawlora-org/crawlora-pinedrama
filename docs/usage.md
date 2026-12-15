# PineDrama API endpoint reference and client usage

This reference lists all 6 public PineDrama API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/pinedrama`, `crawlora-pinedrama`, and `crawlora-pinedrama` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape PineDrama locally; Crawlora is independent from and not endorsed by PineDrama or its owners.

The package tracks the public API contract revision `sha256:e525f014cf71bdc48c54fb7bf8d2d6255dea839c0139cab5177d3f671bf08840` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `pinedrama`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `browse` | `browse` | `pinedrama.browse` | `GET /pinedrama/browse` | `cursor` (query, optional), `count` (query, optional) | List one page of PineDrama's whole catalogue |
| `drama` | `drama` | `pinedrama.drama` | `GET /pinedrama/drama` | `collection_id` (query, required) | Get one PineDrama title's episode list |
| `filters` | `filters` | `pinedrama.filters` | `GET /pinedrama/filters` | — | List PineDrama's filter taxonomy |
| `home` | `home` | `pinedrama.home` | `GET /pinedrama/home` | `scene` (query, optional; values: `1`, `5`), `cursor` (query, optional) | Get PineDrama's centre shelf |
| `recent` | `recent` | `pinedrama.recent` | `GET /pinedrama/recent` | `days` (query, optional; values: `7`, `30`), `cursor` (query, optional), `count` (query, optional) | List one page of PineDrama's newest titles |
| `scenes` | `scenes` | `pinedrama.scenes` | `GET /pinedrama/scenes` | — | List PineDrama's complete scene enum with availability |

## Client forms

- JavaScript: import `PineDramaClient` (also exported as `Client`) from `@crawlora-org/pinedrama`; use `new PineDramaClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `PineDramaClient` (also exported as `Client`) from `crawlora_pinedrama`; use `with PineDramaClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncPineDramaClient`, used with `async with` and `await`.
- Rust: add `crawlora-pinedrama` with Cargo; import `Client` and the generated operation parameter struct, then call `client.pinedrama.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
