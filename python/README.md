# crawlora-pinedrama — PineDrama API client for Python

Python client for Crawlora's hosted PineDrama API. It exposes 6 API endpoints covering short-drama browsing, filters, recent releases, title details, and scenes. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-python-homepage); the package does not run a browser or scrape
PineDrama locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
PineDrama or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-python-pricing)

## Install

```sh
python -m pip install crawlora-pinedrama
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinedrama-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_pinedrama import PineDramaClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PineDramaClient(api_key=api_key) as client:
    result_1 = client.browse(count=3)
    print(result_1)
    result_2 = client.scenes()
    print(result_2)
```

The package also exports `Client` as an alias for `PineDramaClient`. Operation
methods are available directly in snake_case and through the `pinedrama`
group. The async package client is `AsyncPineDramaClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_pinedrama import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.browse(count=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/examples/python.py) for a complete usage example.

## Supported PineDrama API endpoints

This package exposes every route below through direct snake_case methods and the `pinedrama` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pinedrama/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pinedrama/browse` | `pinedrama-browse` | List one page of PineDrama's whole catalogue |
| `GET` | `/pinedrama/drama` | `pinedrama-drama` | Get one PineDrama title's episode list |
| `GET` | `/pinedrama/filters` | `pinedrama-filters` | List PineDrama's filter taxonomy |
| `GET` | `/pinedrama/home` | `pinedrama-home` | Get PineDrama's centre shelf |
| `GET` | `/pinedrama/recent` | `pinedrama-recent` | List one page of PineDrama's newest titles |
| `GET` | `/pinedrama/scenes` | `pinedrama-scenes` | List PineDrama's complete scene enum with availability |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
