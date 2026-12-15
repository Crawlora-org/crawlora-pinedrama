# Crawlora PineDrama API client for PHP (`crawlora/pinedrama`)

This PHP package calls Crawlora's hosted PineDrama API at `https://api.crawlora.net/api/v1`. It exposes 6 endpoints covering short-drama browsing, filters, recent releases, title details, and scenes. It does not call or scrape PineDrama directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-php-pricing)

## Install

```sh
composer require crawlora/pinedrama
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Pinedrama\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("pinedrama-browse", ['count' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 6 API operations.

## Supported PineDrama API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pinedrama/browse` | `pinedrama-browse` | List one page of PineDrama's whole catalogue |
| `GET` | `/pinedrama/drama` | `pinedrama-drama` | Get one PineDrama title's episode list |
| `GET` | `/pinedrama/filters` | `pinedrama-filters` | List PineDrama's filter taxonomy |
| `GET` | `/pinedrama/home` | `pinedrama-home` | Get PineDrama's centre shelf |
| `GET` | `/pinedrama/recent` | `pinedrama-recent` | List one page of PineDrama's newest titles |
| `GET` | `/pinedrama/scenes` | `pinedrama-scenes` | List PineDrama's complete scene enum with availability |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-pinedrama). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/docs/usage.md).
