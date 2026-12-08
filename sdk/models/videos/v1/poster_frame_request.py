from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .poster_frame_state import PosterFrameState

@dataclass
class PosterFrameRequest(Parsable):
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    created_at: Optional[datetime.datetime] = None
    # The id property
    id: Optional[str] = None
    # The state property
    state: Optional[PosterFrameState] = None
    # The timestamp_seconds property
    timestamp_seconds: Optional[float] = None
    # The video_id property
    video_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PosterFrameRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PosterFrameRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PosterFrameRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .poster_frame_state import PosterFrameState

        from .poster_frame_state import PosterFrameState

        fields: dict[str, Callable[[Any], None]] = {
            "created_at": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "state": lambda n : setattr(self, 'state', n.get_enum_value(PosterFrameState)),
            "timestamp_seconds": lambda n : setattr(self, 'timestamp_seconds', n.get_float_value()),
            "video_id": lambda n : setattr(self, 'video_id', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_datetime_value("created_at", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_enum_value("state", self.state)
        writer.write_float_value("timestamp_seconds", self.timestamp_seconds)
        writer.write_str_value("video_id", self.video_id)
    

