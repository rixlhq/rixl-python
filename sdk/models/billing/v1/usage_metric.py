from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class UsageMetric(Parsable):
    # A point in time in RFC 3339 format, with up to nanosecond precision. Output uses UTC (`Z`); input may use an offset from UTC.
    as_of: Optional[datetime.datetime] = None
    # The limit property
    limit: Optional[str] = None
    # storage_bytes or api_requests.
    metric: Optional[str] = None
    # The percent property
    percent: Optional[float] = None
    # The source property
    source: Optional[str] = None
    # ok, warning, reached, unknown or unlimited. used is meaningless when unknown.
    state: Optional[str] = None
    # The used property
    used: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UsageMetric:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UsageMetric
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UsageMetric()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "as_of": lambda n : setattr(self, 'as_of', n.get_datetime_value()),
            "limit": lambda n : setattr(self, 'limit', n.get_str_value()),
            "metric": lambda n : setattr(self, 'metric', n.get_str_value()),
            "percent": lambda n : setattr(self, 'percent', n.get_float_value()),
            "source": lambda n : setattr(self, 'source', n.get_str_value()),
            "state": lambda n : setattr(self, 'state', n.get_str_value()),
            "used": lambda n : setattr(self, 'used', n.get_str_value()),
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
        writer.write_datetime_value("as_of", self.as_of)
        writer.write_str_value("limit", self.limit)
        writer.write_str_value("metric", self.metric)
        writer.write_float_value("percent", self.percent)
        writer.write_str_value("source", self.source)
        writer.write_str_value("state", self.state)
        writer.write_str_value("used", self.used)
    

