import { PineDramaClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PineDramaClient({ apiKey });

  const browse = await client.browse({ count: 3 });
  console.log("browse", browse);
  const scenes = await client.scenes({  });
  console.log("scenes", scenes);
