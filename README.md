# PineDrama clients for Crawlora

Official Crawlora client packages for the hosted PineDrama API. Access 6 API endpoints covering short-drama browsing, filters, recent releases, title details, and scenes from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape PineDrama locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by PineDrama or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/pinedrama`](javascript/README.md)
- Python: [`crawlora-pinedrama`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-pinedrama`](go.mod)
- Ruby: [`crawlora-pinedrama`](ruby/README.md)
- Java: [`net.crawlora:crawlora-pinedrama:0.1.0`](java/README.md)
- PHP: [`crawlora/pinedrama`](php/README.md)
- Rust: [`crawlora-pinedrama`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 6 selected public PineDrama API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pinedrama/browse` | `pinedrama-browse` | List one page of PineDrama's whole catalogue |
| `GET` | `/pinedrama/drama` | `pinedrama-drama` | Get one PineDrama title's episode list |
| `GET` | `/pinedrama/filters` | `pinedrama-filters` | List PineDrama's filter taxonomy |
| `GET` | `/pinedrama/home` | `pinedrama-home` | Get PineDrama's centre shelf |
| `GET` | `/pinedrama/recent` | `pinedrama-recent` | List one page of PineDrama's newest titles |
| `GET` | `/pinedrama/scenes` | `pinedrama-scenes` | List PineDrama's complete scene enum with availability |

## License

MIT. See [LICENSE](LICENSE).
