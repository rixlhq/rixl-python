from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .batch_upload_result import BatchUploadResult

@dataclass
class CreateUploadBatchResponse(Parsable):
    # The failed property
    failed: Optional[int] = None
    # One result per item, in request order.
    results: Optional[list[BatchUploadResult]] = None
    # The succeeded property
    succeeded: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateUploadBatchResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateUploadBatchResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateUploadBatchResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .batch_upload_result import BatchUploadResult

        from .batch_upload_result import BatchUploadResult

        fields: dict[str, Callable[[Any], None]] = {
            "failed": lambda n : setattr(self, 'failed', n.get_int_value()),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(BatchUploadResult)),
            "succeeded": lambda n : setattr(self, 'succeeded', n.get_int_value()),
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
        writer.write_int_value("failed", self.failed)
        writer.write_collection_of_object_values("results", self.results)
        writer.write_int_value("succeeded", self.succeeded)
    

