from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ...common.v1.video_quality import VideoQuality
    from .upload_kind import UploadKind

@dataclass
class BatchUploadItem(Parsable):
    # Echoed back on the result so a client can match items to its own records.
    client_ref: Optional[str] = None
    # The kind property
    kind: Optional[UploadKind] = None
    # The name property
    name: Optional[str] = None
    # Only used for videos; unset falls back to the project default.
    video_quality: Optional[VideoQuality] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BatchUploadItem:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BatchUploadItem
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BatchUploadItem()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ...common.v1.video_quality import VideoQuality
        from .upload_kind import UploadKind

        from ...common.v1.video_quality import VideoQuality
        from .upload_kind import UploadKind

        fields: dict[str, Callable[[Any], None]] = {
            "client_ref": lambda n : setattr(self, 'client_ref', n.get_str_value()),
            "kind": lambda n : setattr(self, 'kind', n.get_enum_value(UploadKind)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "video_quality": lambda n : setattr(self, 'video_quality', n.get_enum_value(VideoQuality)),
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
        writer.write_str_value("client_ref", self.client_ref)
        writer.write_enum_value("kind", self.kind)
        writer.write_str_value("name", self.name)
        writer.write_enum_value("video_quality", self.video_quality)
    

