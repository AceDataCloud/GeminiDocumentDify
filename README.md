# Gemini Document Fields by Ace Data Cloud

> **Retired standalone Dify plugin.** Standalone Dify development and new submissions have ended. Existing installations can continue using the original plugin. The last author package is [v0.1.2](https://github.com/AceDataCloud/GeminiDocumentDify/releases/tag/v0.1.2) and remains available for workspaces that allow local installation. Export existing drafts and check the required document field definitions and output types before replacing the extraction step. Users who need its current contract can retain the pinned plugin.

Read a PDF, PNG or JPEG in a Dify Workflow and return named fields as typed JSON. A workflow can use this to capture reference numbers or quantities from incoming documents. The tool uses the native Gemini API to interpret page layout and visible text and validates the returned types before handing them to the next node.

## Setup

1. Install the plugin in Dify 1.17.1 or later.
2. Add an [Ace Data Cloud General application key](https://platform.acedata.cloud/console/applications) that supports Gemini and the read-only model catalog. On the **General Application** card, if no key is shown, select **Create API Key**, then copy the key shown. For a separate key, use **Manage Keys → Create**. Paste the key without an authorization header or Bearer prefix.
3. Add **Extract Typed Document Fields** to a Workflow. Bind standard base64 document bytes from an upstream workflow or webhook variable. Select PDF, PNG or JPEG as the format, then supply the field type map. The source repository includes an importable [example workflow](https://github.com/AceDataCloud/GeminiDocumentDify/tree/main/examples).

Pass inline base64 bytes up to 4 MiB decoded. The usual integration is a webhook or an upstream workflow that already has the document bytes. The field type map uses 1–12 keys and the types string, integer, number and boolean. For example:

    {"order_id":"string","quantity":"integer","received":"boolean"}

The fields variable contains the JSON object. Each requested key is present, and values absent from the document are null. The tool rejects an incomplete model response or values that fail type validation. Each successful invocation makes one model request which may be billed by Ace Data Cloud. Credential validation reads the model catalog.

The tool sends bytes to the [Ace Gemini API](https://docs.acedata.cloud/openapi/gemini.json) using gemini-2.5-flash. See the [privacy notice](PRIVACY.md) for data handling and the [source repository](https://github.com/AceDataCloud/GeminiDocumentDify) for issues.
