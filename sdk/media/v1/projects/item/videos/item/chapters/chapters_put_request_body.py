from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ........models.videos.v1.chapter import Chapter

@dataclass
class ChaptersPutRequestBody(Parsable):
    # The chapters property
    chapters: Optional[list[Chapter]] = None
    # Revision the edit was based on. If the chapters have changed since, the request fails with ABORTED (HTTP 409) and the current chapters in the error details. Omit to apply the edit to the latest chapters.
    expected_revision: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ChaptersPutRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ChaptersPutRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ChaptersPutRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ........models.videos.v1.chapter import Chapter

        from ........models.videos.v1.chapter import Chapter

        fields: dict[str, Callable[[Any], None]] = {
            "chapters": lambda n : setattr(self, 'chapters', n.get_collection_of_object_values(Chapter)),
            "expected_revision": lambda n : setattr(self, 'expected_revision', n.get_str_value()),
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
        writer.write_str_value("expected_revision", self.expected_revision)
    

