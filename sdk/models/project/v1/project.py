from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ...common.v1.video_quality import VideoQuality
    from .custom_domain_status import CustomDomainStatus

@dataclass
class Project(Parsable):
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    created_at: Optional[datetime.datetime] = None
    # The custom_domain property
    custom_domain: Optional[str] = None
    # Ownership and activation state of custom_domain; unset when no domain is configured.
    custom_domain_status: Optional[CustomDomainStatus] = None
    # The id property
    id: Optional[str] = None
    # The name property
    name: Optional[str] = None
    # The org_id property
    org_id: Optional[str] = None
    # The regions property
    regions: Optional[list[str]] = None
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    updated_at: Optional[datetime.datetime] = None
    # The video_quality property
    video_quality: Optional[VideoQuality] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Project:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Project
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Project()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ...common.v1.video_quality import VideoQuality
        from .custom_domain_status import CustomDomainStatus

        from ...common.v1.video_quality import VideoQuality
        from .custom_domain_status import CustomDomainStatus

        fields: dict[str, Callable[[Any], None]] = {
            "created_at": lambda n : setattr(self, 'created_at', n.get_datetime_value()),
            "custom_domain": lambda n : setattr(self, 'custom_domain', n.get_str_value()),
            "custom_domain_status": lambda n : setattr(self, 'custom_domain_status', n.get_object_value(CustomDomainStatus)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "org_id": lambda n : setattr(self, 'org_id', n.get_str_value()),
            "regions": lambda n : setattr(self, 'regions', n.get_collection_of_primitive_values(str)),
            "updated_at": lambda n : setattr(self, 'updated_at', n.get_datetime_value()),
            "video_quality": lambda n : setattr(self, 'video_quality', n.get_enum_value(VideoQuality)),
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
        writer.write_str_value("custom_domain", self.custom_domain)
        writer.write_object_value("custom_domain_status", self.custom_domain_status)
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("org_id", self.org_id)
        writer.write_collection_of_primitive_values("regions", self.regions)
        writer.write_datetime_value("updated_at", self.updated_at)
        writer.write_enum_value("video_quality", self.video_quality)
    

