import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class PineDramaClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-pinedrama-js/0.1.0" });
    this["browse"] = (...args) => this.request("pinedrama-browse", ...args);
    this["drama"] = (...args) => this.request("pinedrama-drama", ...args);
    this["filters"] = (...args) => this.request("pinedrama-filters", ...args);
    this["home"] = (...args) => this.request("pinedrama-home", ...args);
    this["recent"] = (...args) => this.request("pinedrama-recent", ...args);
    this["scenes"] = (...args) => this.request("pinedrama-scenes", ...args);
  }
}

export { PineDramaClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default PineDramaClient;
