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
    from .......models.google.protobuf.empty import Empty
    from .audio_tracks.audio_tracks_request_builder import AudioTracksRequestBuilder
    from .chapters.chapters_request_builder import ChaptersRequestBuilder
    from .poster.poster_request_builder import PosterRequestBuilder
    from .subtitles.subtitles_request_builder import SubtitlesRequestBuilder
    from .upload.upload_request_builder import UploadRequestBuilder
    from .visibility.visibility_request_builder import VisibilityRequestBuilder

class WithVideo_ItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /media/v1/projects/{project_id}/videos/{video_id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new WithVideo_ItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/media/v1/projects/{project_id}/videos/{video_id}", path_parameters)
    
    async def delete(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[Empty]:
        """
        DeleteVideo
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[Empty]
        """
        request_info = self.to_delete_request_information(
            request_configuration
        )
        from .......models.error import Error

        error_mapping: dict[str, type[ParsableFactory]] = {
            "XXX": Error,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from .......models.google.protobuf.empty import Empty

        return await self.request_adapter.send_async(request_info, Empty, error_mapping)
    
    def to_delete_request_information(self,request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        DeleteVideo
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.DELETE, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> WithVideo_ItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: WithVideo_ItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return WithVideo_ItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def audio_tracks(self) -> AudioTracksRequestBuilder:
        """
        The audioTracks property
        """
        from .audio_tracks.audio_tracks_request_builder import AudioTracksRequestBuilder

        return AudioTracksRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def chapters(self) -> ChaptersRequestBuilder:
        """
        The chapters property
        """
        from .chapters.chapters_request_builder import ChaptersRequestBuilder

        return ChaptersRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def poster(self) -> PosterRequestBuilder:
        """
        The poster property
        """
        from .poster.poster_request_builder import PosterRequestBuilder

        return PosterRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def subtitles(self) -> SubtitlesRequestBuilder:
        """
        The subtitles property
        """
        from .subtitles.subtitles_request_builder import SubtitlesRequestBuilder

        return SubtitlesRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def upload(self) -> UploadRequestBuilder:
        """
        The upload property
        """
        from .upload.upload_request_builder import UploadRequestBuilder

        return UploadRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def visibility(self) -> VisibilityRequestBuilder:
        """
        The visibility property
        """
        from .visibility.visibility_request_builder import VisibilityRequestBuilder

        return VisibilityRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class WithVideo_ItemRequestBuilderDeleteRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

