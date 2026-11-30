from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .secret_state import SecretState

@dataclass
class ApiKey(Parsable):
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    created_at: Optional[datetime.datetime] = None
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    expiring_at: Optional[datetime.datetime] = None
    # The id property
    id: Optional[str] = None
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    last_used: Optional[datetime.datetime] = None
    # The name property
    name: Optional[str] = None
    # The org_id property
    org_id: Optional[str] = None
    # The permissions property
    permissions: Optional[list[str]] = None
    # The policy_ids property
    policy_ids: Optional[list[str]] = None
    # When the previous secret stops working. Unset unless a staged rotation overlap is active.
    previous_secret_expires_at: Optional[datetime.datetime] = None
    # The project_id property
    project_id: Optional[str] = None
    # The project_name property
    project_name: Optional[str] = None
    # The secret property
    secret: Optional[str] = None
    # When the current secret was issued by a rotation. Unset if the key was never rotated.
    secret_rotated_at: Optional[datetime.datetime] = None
    # Whether only the current secret is valid, or the previous secret is also valid until previous_secret_expires_at.
    secret_state: Optional[SecretState] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ApiKey:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ApiKey
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ApiKey()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .secret_state import SecretState

        from .secret_state import SecretState

        fields: dict[str, Callable[[Any], None]] = {
            "created_at": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "expiring_at": lambda n : setattr(self, 'expiring_at', n.get_datetime_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "last_used": lambda n : setattr(self, 'last_used', n.get_datetime_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "org_id": lambda n : setattr(self, 'org_id', n.get_str_value()),
            "permissions": lambda n : setattr(self, 'permissions', n.get_collection_of_primitive_values(str)),
            "policy_ids": lambda n : setattr(self, 'policy_ids', n.get_collection_of_primitive_values(str)),
            "previous_secret_expires_at": lambda n : setattr(self, 'previous_secret_expires_at', n.get_datetime_value()),
            "project_id": lambda n : setattr(self, 'project_id', n.get_str_value()),
            "project_name": lambda n : setattr(self, 'project_name', n.get_str_value()),
            "secret": lambda n : setattr(self, 'secret', n.get_str_value()),
            "secret_rotated_at": lambda n : setattr(self, 'secret_rotated_at', n.get_datetime_value()),
            "secret_state": lambda n : setattr(self, 'secret_state', n.get_enum_value(SecretState)),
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
        writer.write_datetime_value("created_at", self.created_at)
        writer.write_datetime_value("expiring_at", self.expiring_at)
        writer.write_str_value("id", self.id)
        writer.write_datetime_value("last_used", self.last_used)
        writer.write_str_value("name", self.name)
        writer.write_str_value("org_id", self.org_id)
        writer.write_collection_of_primitive_values("permissions", self.permissions)
        writer.write_collection_of_primitive_values("policy_ids", self.policy_ids)
        writer.write_datetime_value("previous_secret_expires_at", self.previous_secret_expires_at)
        writer.write_str_value("project_id", self.project_id)
        writer.write_str_value("project_name", self.project_name)
        writer.write_str_value("secret", self.secret)
        writer.write_datetime_value("secret_rotated_at", self.secret_rotated_at)
        writer.write_enum_value("secret_state", self.secret_state)
    

