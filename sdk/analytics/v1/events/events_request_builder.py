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
    from ....models.analytics.v1.track_events_request import TrackEventsRequest
    from ....models.error import Error
    from ....models.google.protobuf.empty import Empty

class EventsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /analytics/v1/events
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new EventsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/analytics/v1/events", path_parameters)
    
    async def post(self,body: TrackEventsRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Empty]:
        """
        The batch is all-or-nothing from the caller's point of view:   - OK: every event in the batch is persisted.   - INVALID_ARGUMENT: the batch was rejected before anything was written.     Fix the payload; retrying it unchanged fails again.   - UNAVAILABLE (with google.rpc.RetryInfo) or DEADLINE_EXCEEDED: some or all     events may not be persisted. Retry the same batch after the advised delay. Retries are safe when every event carries a stable event_id and the retry resends the same set of events: events already persisted by an earlier attempt are deduplicated instead of counted again. Events without an event_id get a server-generated identity and are counted again on retry.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Empty]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ....models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ....models.google.protobuf.empty import Empty

        return await self.request_adapter.send_async(request_info, Empty, error_mapping)
    
    def to_post_request_information(self,body: TrackEventsRequest, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        The batch is all-or-nothing from the caller's point of view:   - OK: every event in the batch is persisted.   - INVALID_ARGUMENT: the batch was rejected before anything was written.     Fix the payload; retrying it unchanged fails again.   - UNAVAILABLE (with google.rpc.RetryInfo) or DEADLINE_EXCEEDED: some or all     events may not be persisted. Retry the same batch after the advised delay. Retries are safe when every event carries a stable event_id and the retry resends the same set of events: events already persisted by an earlier attempt are deduplicated instead of counted again. Events without an event_id get a server-generated identity and are counted again on retry.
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
    
    def with_url(self,raw_url: str) -> EventsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: EventsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return EventsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class EventsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

