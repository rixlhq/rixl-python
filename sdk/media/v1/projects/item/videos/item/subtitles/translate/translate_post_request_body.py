from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class TranslatePostRequestBody(Parsable):
    # The source_subtitle_id property
    source_subtitle_id: Optional[str] = None
    # The target_languages property
    target_languages: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> TranslatePostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: TranslatePostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return TranslatePostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "source_subtitle_id": lambda n : setattr(self, 'source_subtitle_id', n.get_str_value()),
            "target_languages": lambda n : setattr(self, 'target_languages', n.get_collection_of_primitive_values(str)),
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
        writer.write_str_value("source_subtitle_id", self.source_subtitle_id)
        writer.write_collection_of_primitive_values("target_languages", self.target_languages)
    

