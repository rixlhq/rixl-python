from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ImageVariant(Parsable):
    # False while the URL generates the variant on first request.
    generated: Optional[bool] = None
    # The height property
    height: Optional[int] = None
    # Longest-edge preset, 0 for the full-size image.
    preset: Optional[int] = None
    # Encoded bytes, set once generated.
    size: Optional[str] = None
    # The url property
    url: Optional[str] = None
    # Encoded width in pixels.
    width: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ImageVariant:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ImageVariant
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ImageVariant()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "generated": lambda n : setattr(self, 'generated', n.get_bool_value()),
            "height": lambda n : setattr(self, 'height', n.get_int_value()),
            "preset": lambda n : setattr(self, 'preset', n.get_int_value()),
            "size": lambda n : setattr(self, 'size', n.get_str_value()),
            "url": lambda n : setattr(self, 'url', n.get_str_value()),
            "width": lambda n : setattr(self, 'width', n.get_int_value()),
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
        writer.write_bool_value("generated", self.generated)
        writer.write_int_value("height", self.height)
        writer.write_int_value("preset", self.preset)
        writer.write_str_value("size", self.size)
        writer.write_str_value("url", self.url)
        writer.write_int_value("width", self.width)
    

