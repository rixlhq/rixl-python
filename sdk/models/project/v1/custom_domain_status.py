from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .custom_domain_state import CustomDomainState

@dataclass
class CustomDomainStatus(Parsable):
    # The error property
    error: Optional[str] = None
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    expires_at: Optional[datetime.datetime] = None
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    last_checked_at: Optional[datetime.datetime] = None
    # The state property
    state: Optional[CustomDomainState] = None
    # The txt_record_name property
    txt_record_name: Optional[str] = None
    # The txt_record_value property
    txt_record_value: Optional[str] = None
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    verified_at: Optional[datetime.datetime] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CustomDomainStatus:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CustomDomainStatus
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CustomDomainStatus()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .custom_domain_state import CustomDomainState

        from .custom_domain_state import CustomDomainState

        fields: dict[str, Callable[[Any], None]] = {
            "error": lambda n : setattr(self, 'error', n.get_str_value()),
            "expires_at": lambda n : setattr(self, 'expires_at', n.get_datetime_value()),
            "last_checked_at": lambda n : setattr(self, 'last_checked_at', n.get_datetime_value()),
            "state": lambda n : setattr(self, 'state', n.get_enum_value(CustomDomainState)),
            "txt_record_name": lambda n : setattr(self, 'txt_record_name', n.get_str_value()),
            "txt_record_value": lambda n : setattr(self, 'txt_record_value', n.get_str_value()),
            "verified_at": lambda n : setattr(self, 'verified_at', n.get_datetime_value()),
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
        writer.write_str_value("error", self.error)
        writer.write_datetime_value("expires_at", self.expires_at)
        writer.write_datetime_value("last_checked_at", self.last_checked_at)
        writer.write_enum_value("state", self.state)
        writer.write_str_value("txt_record_name", self.txt_record_name)
        writer.write_str_value("txt_record_value", self.txt_record_value)
        writer.write_datetime_value("verified_at", self.verified_at)
    

