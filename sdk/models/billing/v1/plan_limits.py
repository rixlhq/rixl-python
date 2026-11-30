from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class PlanLimits(Parsable):
    # The api_requests_per_month property
    api_requests_per_month: Optional[int] = None
    # The bandwidth_bytes property
    bandwidth_bytes: Optional[str] = None
    # The max_images property
    max_images: Optional[int] = None
    # The max_projects property
    max_projects: Optional[int] = None
    # The max_team_members property
    max_team_members: Optional[int] = None
    # The max_videos property
    max_videos: Optional[int] = None
    # The storage_bytes property
    storage_bytes: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PlanLimits:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PlanLimits
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PlanLimits()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "api_requests_per_month": lambda n : setattr(self, 'api_requests_per_month', n.get_int_value()),
            "bandwidth_bytes": lambda n : setattr(self, 'bandwidth_bytes', n.get_str_value()),
            "max_images": lambda n : setattr(self, 'max_images', n.get_int_value()),
            "max_projects": lambda n : setattr(self, 'max_projects', n.get_int_value()),
            "max_team_members": lambda n : setattr(self, 'max_team_members', n.get_int_value()),
            "max_videos": lambda n : setattr(self, 'max_videos', n.get_int_value()),
            "storage_bytes": lambda n : setattr(self, 'storage_bytes', n.get_str_value()),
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
        writer.write_int_value("api_requests_per_month", self.api_requests_per_month)
        writer.write_str_value("bandwidth_bytes", self.bandwidth_bytes)
        writer.write_int_value("max_images", self.max_images)
        writer.write_int_value("max_projects", self.max_projects)
        writer.write_int_value("max_team_members", self.max_team_members)
        writer.write_int_value("max_videos", self.max_videos)
        writer.write_str_value("storage_bytes", self.storage_bytes)
    

