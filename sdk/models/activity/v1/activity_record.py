from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ...google.protobuf.struct import Struct

@dataclass
class ActivityRecord(Parsable):
    # The action property
    action: Optional[str] = None
    # The actor_id property
    actor_id: Optional[str] = None
    # The actor_label property
    actor_label: Optional[str] = None
    # The actor_type property
    actor_type: Optional[str] = None
    # The client_ip property
    client_ip: Optional[str] = None
    # The error_code property
    error_code: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # A JSON object whose property values may be any JSON value.
    metadata: Optional[Struct] = None
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    occurred_at: Optional[datetime.datetime] = None
    # The outcome property
    outcome: Optional[str] = None
    # The project_id property
    project_id: Optional[str] = None
    # The request_id property
    request_id: Optional[str] = None
    # The resource_id property
    resource_id: Optional[str] = None
    # The resource_type property
    resource_type: Optional[str] = None
    # The user_agent property
    user_agent: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ActivityRecord:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ActivityRecord
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ActivityRecord()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ...google.protobuf.struct import Struct

        from ...google.protobuf.struct import Struct

        fields: dict[str, Callable[[Any], None]] = {
            "action": lambda n : setattr(self, 'action', n.get_str_value()),
            "actor_id": lambda n : setattr(self, 'actor_id', n.get_str_value()),
            "actor_label": lambda n : setattr(self, 'actor_label', n.get_str_value()),
            "actor_type": lambda n : setattr(self, 'actor_type', n.get_str_value()),
            "client_ip": lambda n : setattr(self, 'client_ip', n.get_str_value()),
            "error_code": lambda n : setattr(self, 'error_code', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(Struct)),
            "occurred_at": lambda n : setattr(self, 'occurred_at', n.get_datetime_value()),
            "outcome": lambda n : setattr(self, 'outcome', n.get_str_value()),
            "project_id": lambda n : setattr(self, 'project_id', n.get_str_value()),
            "request_id": lambda n : setattr(self, 'request_id', n.get_str_value()),
            "resource_id": lambda n : setattr(self, 'resource_id', n.get_str_value()),
            "resource_type": lambda n : setattr(self, 'resource_type', n.get_str_value()),
            "user_agent": lambda n : setattr(self, 'user_agent', n.get_str_value()),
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
        writer.write_str_value("action", self.action)
        writer.write_str_value("actor_id", self.actor_id)
        writer.write_str_value("actor_label", self.actor_label)
        writer.write_str_value("actor_type", self.actor_type)
        writer.write_str_value("client_ip", self.client_ip)
        writer.write_str_value("error_code", self.error_code)
        writer.write_str_value("id", self.id)
        writer.write_object_value("metadata", self.metadata)
        writer.write_datetime_value("occurred_at", self.occurred_at)
        writer.write_str_value("outcome", self.outcome)
        writer.write_str_value("project_id", self.project_id)
        writer.write_str_value("request_id", self.request_id)
        writer.write_str_value("resource_id", self.resource_id)
        writer.write_str_value("resource_type", self.resource_type)
        writer.write_str_value("user_agent", self.user_agent)
    

