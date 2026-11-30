from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .plan_limits import PlanLimits

@dataclass
class PlanEntitlements(Parsable):
    # The custom_domain property
    custom_domain: Optional[bool] = None
    # The limits property
    limits: Optional[PlanLimits] = None
    # The support_cases property
    support_cases: Optional[bool] = None
    # The support_chat property
    support_chat: Optional[bool] = None
    # The verified_domain property
    verified_domain: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PlanEntitlements:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PlanEntitlements
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PlanEntitlements()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .plan_limits import PlanLimits

        from .plan_limits import PlanLimits

        fields: dict[str, Callable[[Any], None]] = {
            "custom_domain": lambda n : setattr(self, 'custom_domain', n.get_bool_value()),
            "limits": lambda n : setattr(self, 'limits', n.get_object_value(PlanLimits)),
            "support_cases": lambda n : setattr(self, 'support_cases', n.get_bool_value()),
            "support_chat": lambda n : setattr(self, 'support_chat', n.get_bool_value()),
            "verified_domain": lambda n : setattr(self, 'verified_domain', n.get_bool_value()),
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
        writer.write_bool_value("custom_domain", self.custom_domain)
        writer.write_object_value("limits", self.limits)
        writer.write_bool_value("support_cases", self.support_cases)
        writer.write_bool_value("support_chat", self.support_chat)
        writer.write_bool_value("verified_domain", self.verified_domain)
    

