# @crawlora-org/pinedrama — PineDrama API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted PineDrama API.
It exposes 6 API endpoints for short-drama browsing, filters, recent releases, title details, and scenes through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-javascript-homepage). It does not run a browser or scrape PineDrama locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by PineDrama or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-javascript-pricing)

## Install

```sh
npm install @crawlora-org/pinedrama
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { PineDramaClient } from "@crawlora-org/pinedrama";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PineDramaClient({ apiKey });
const result1 = await client.browse({ count: 3 });
console.log(result1);
const result2 = await client.scenes({});
console.log(result2);
```

The client also exports `Client` as an alias for `PineDramaClient`. Operation
methods are available directly in camelCase and through the `pinedrama`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported PineDrama API endpoints

This package exposes each route below as a direct method and through the `pinedrama` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pinedrama/browse` | `pinedrama-browse` | List one page of PineDrama's whole catalogue |
| `GET` | `/pinedrama/drama` | `pinedrama-drama` | Get one PineDrama title's episode list |
| `GET` | `/pinedrama/filters` | `pinedrama-filters` | List PineDrama's filter taxonomy |
| `GET` | `/pinedrama/home` | `pinedrama-home` | Get PineDrama's centre shelf |
| `GET` | `/pinedrama/recent` | `pinedrama-recent` | List one page of PineDrama's newest titles |
| `GET` | `/pinedrama/scenes` | `pinedrama-scenes` | List PineDrama's complete scene enum with availability |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
