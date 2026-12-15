import os

from crawlora_pinedrama import PineDramaClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PineDramaClient(api_key=api_key) as client:
    browse = client.browse(count=3)
    print('browse', browse)
    scenes = client.scenes()
    print('scenes', scenes)
