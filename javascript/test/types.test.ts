import { PineDramaClient } from "../src/index.js";

const client = new PineDramaClient({ apiKey: "test-key" });
void client.drama({"collection_id": "sample"});
void client.request("pinedrama-drama", {"collection_id": "sample"});
const streamResponse: Promise<Response> = client.request("pinedrama-drama", {"collection_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("pinedrama-drama", {"collection_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.drama({"collection_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("pinedrama-drama", {"collection_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("pinedrama-drama", {"collection_id": "sample"}, { responseType: "text" });
void rawText;


void client.browse();
void client.request("pinedrama-browse");
// @ts-expect-error The selected operation requires its documented params.
void client.drama();
