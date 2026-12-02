from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.client import GeminiDocument


class GeminiDocumentProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        try:
            GeminiDocument(credentials.get("acedata_bearer_token")).validate()
        except RuntimeError as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
