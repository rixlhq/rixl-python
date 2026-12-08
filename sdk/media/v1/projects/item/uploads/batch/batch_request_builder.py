from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from .......models.error import Error
    from .......models.upload.v1.create_upload_batch_response import CreateUploadBatchResponse
    from .batch_post_request_body import BatchPostRequestBody

class BatchRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /media/v1/projects/{project_id}/uploads/batch
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new BatchRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/media/v1/projects/{project_id}/uploads/batch", path_parameters)
    
    async def post(self,body: BatchPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreateUploadBatchResponse]:
        """
        Creates up to 100 video or image uploads in one call, for migrations from other platforms. Each item is created exactly as CreateVideoUpload or CreateImageUpload would create it and reports its own result, so one failed item does not fail the batch. Quota is checked once for the whole batch. Send an Idempotency-Key to make retries safe.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreateUploadBatchResponse]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from .......models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .......models.upload.v1.create_upload_batch_response import CreateUploadBatchResponse

        return await self.request_adapter.send_async(request_info, CreateUploadBatchResponse, error_mapping)
    
    def to_post_request_information(self,body: BatchPostRequestBody, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates up to 100 video or image uploads in one call, for migrations from other platforms. Each item is created exactly as CreateVideoUpload or CreateImageUpload would create it and reports its own result, so one failed item does not fail the batch. Quota is checked once for the whole batch. Send an Idempotency-Key to make retries safe.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> BatchRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: BatchRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return BatchRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class BatchRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

