from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .chapter import Chapter

@dataclass
class VideoChapters(Parsable):
    # The chapters property
    chapters: Optional[list[Chapter]] = None
    # Revision of the chapter list. Send it back as expected_revision on the next edit to reject the edit if someone else changed the chapters first.
    revision: Optional[str] = None
    # The video_id property
    video_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> VideoChapters:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: VideoChapters
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return VideoChapters()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .chapter import Chapter

        from .chapter import Chapter

        fields: dict[str, Callable[[Any], None]] = {
            "chapters": lambda n : setattr(self, 'chapters', n.get_collection_of_object_values(Chapter)),
            "revision": lambda n : setattr(self, 'revision', n.get_str_value()),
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
        writer.write_collection_of_object_values("chapters", self.chapters)
        writer.write_str_value("revision", self.revision)
        writer.write_str_value("video_id", self.video_id)
    

