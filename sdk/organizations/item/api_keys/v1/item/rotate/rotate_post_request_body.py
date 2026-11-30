from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class RotatePostRequestBody(Parsable):
    """
    An empty body replaces the secret immediately and every earlier secret stops working. overlap_seconds stages the rotation instead: the current secret keeps working until the deadline, and staging again while an overlap is active fails. replace_pending reissues the new secret during an active overlap without moving or extending the previous secret's deadline.rotate_api_key.single_mode // overlap_seconds and replace_pending are mutually exclusive
    """
    # Stage the rotation: keep the current secret working for this many seconds (300 to 604800). Rejected while an overlap is already active. Omit to replace the secret immediately.
    overlap_seconds: Optional[int] = None
    # During an active overlap, replace the new secret with a fresh one. The previous secret and its deadline are unchanged.
    replace_pending: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RotatePostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RotatePostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RotatePostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "overlap_seconds": lambda n : setattr(self, 'overlap_seconds', n.get_int_value()),
            "replace_pending": lambda n : setattr(self, 'replace_pending', n.get_bool_value()),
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
        writer.write_int_value("overlap_seconds", self.overlap_seconds)
        writer.write_bool_value("replace_pending", self.replace_pending)
    

