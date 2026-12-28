from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .image_variant import ImageVariant

@dataclass
class ImageDelivery(Parsable):
    # Ascending by width. The last candidate is the full-size image.
    variants: Optional[list[ImageVariant]] = None
    # Changes whenever the image or poster is replaced.
    version: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ImageDelivery:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ImageDelivery
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ImageDelivery()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .image_variant import ImageVariant

        from .image_variant import ImageVariant

        fields: dict[str, Callable[[Any], None]] = {
            "variants": lambda n : setattr(self, 'variants', n.get_collection_of_object_values(ImageVariant)),
            "version": lambda n : setattr(self, 'version', n.get_str_value()),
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
        writer.write_collection_of_object_values("variants", self.variants)
        writer.write_str_value("version", self.version)
    

