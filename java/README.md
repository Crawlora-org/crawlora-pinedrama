# Crawlora PineDrama API client for Java

The official Java client for Crawlora's hosted PineDrama API. It exposes 6 endpoints covering short-drama browsing, filters, recent releases, title details, and scenes. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-pinedrama</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-java-console) to get an API key.

```java
import net.crawlora.pinedrama.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.browse(Map.ofEntries(Map.entry("count", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported PineDrama API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pinedrama/browse` | `pinedrama-browse` | List one page of PineDrama's whole catalogue |
| `GET` | `/pinedrama/drama` | `pinedrama-drama` | Get one PineDrama title's episode list |
| `GET` | `/pinedrama/filters` | `pinedrama-filters` | List PineDrama's filter taxonomy |
| `GET` | `/pinedrama/home` | `pinedrama-home` | Get PineDrama's centre shelf |
| `GET` | `/pinedrama/recent` | `pinedrama-recent` | List one page of PineDrama's newest titles |
| `GET` | `/pinedrama/scenes` | `pinedrama-scenes` | List PineDrama's complete scene enum with availability |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-pinedrama)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-java-api-docs)
