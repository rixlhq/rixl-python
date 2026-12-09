from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .usage_metric import UsageMetric
    from .usage_notice import UsageNotice

@dataclass
class UsageStatus(Parsable):
    # The metrics property
    metrics: Optional[list[UsageMetric]] = None
    # The notices property
    notices: Optional[list[UsageNotice]] = None
    # The plan_name property
    plan_name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UsageStatus:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UsageStatus
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UsageStatus()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .usage_metric import UsageMetric
        from .usage_notice import UsageNotice

        from .usage_metric import UsageMetric
        from .usage_notice import UsageNotice

        fields: dict[str, Callable[[Any], None]] = {
            "metrics": lambda n : setattr(self, 'metrics', n.get_collection_of_object_values(UsageMetric)),
            "notices": lambda n : setattr(self, 'notices', n.get_collection_of_object_values(UsageNotice)),
            "plan_name": lambda n : setattr(self, 'plan_name', n.get_str_value()),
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
        writer.write_collection_of_object_values("metrics", self.metrics)
        writer.write_collection_of_object_values("notices", self.notices)
        writer.write_str_value("plan_name", self.plan_name)
    

