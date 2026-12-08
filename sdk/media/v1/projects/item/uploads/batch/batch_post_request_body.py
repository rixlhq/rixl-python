from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .......models.upload.v1.batch_upload_item import BatchUploadItem

@dataclass
class BatchPostRequestBody(Parsable):
    # The items property
    items: Optional[list[BatchUploadItem]] = None
    # The org_id property
    org_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BatchPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BatchPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BatchPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .......models.upload.v1.batch_upload_item import BatchUploadItem

        from .......models.upload.v1.batch_upload_item import BatchUploadItem

        fields: dict[str, Callable[[Any], None]] = {
            "items": lambda n : setattr(self, 'items', n.get_collection_of_object_values(BatchUploadItem)),
            "org_id": lambda n : setattr(self, 'org_id', n.get_str_value()),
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
        writer.write_collection_of_object_values("items", self.items)
        writer.write_str_value("org_id", self.org_id)
    

