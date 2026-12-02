# Privacy

Workspace owners configure an Ace Data Cloud application key through Dify's secret credential field. The key goes to the fixed destination https://api.acedata.cloud in the Authorization header. Credential validation accesses the model catalog. Document extraction sends the decoded document encoded as inline base64 together with the field schema to the Ace Gemini API, which processes the document through Gemini.

A document or its extracted fields may contain personal or sensitive information. Use only material authorized for this processing. Dify can retain workflow inputs and outputs in its execution history under the workspace's retention settings. Workspace owners control which users can access those workflows and credentials.

The plugin processes bytes and output in memory and keeps no independent persistent store or telemetry. A workflow provides inline bytes. The plugin does not fetch document URLs. Fixed error messages omit credentials, content and upstream response bodies. See the [Ace Data Cloud privacy policy](https://acedata.cloud/privacy) for service-side handling.
