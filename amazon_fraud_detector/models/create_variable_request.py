from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_source_create_variable_request import DataSourceCreateVariableRequestOrStr
from .enums.data_type_create_variable_request import DataTypeCreateVariableRequestOrStr
from .tag_model import TagModel, TagModelDict


class CreateVariableRequest(SdkBaseModel):
    name: str
    """The name of the variable."""

    data_type: DataTypeCreateVariableRequestOrStr = Field(alias="dataType")
    """The data type of the variable."""

    data_source: DataSourceCreateVariableRequestOrStr = Field(alias="dataSource")
    """The source of the data."""

    default_value: str = Field(alias="defaultValue")
    """The default value for the variable when no value is received."""

    description: Optional[str] = UNSET
    """The description."""

    variable_type: Optional[str] = Field(default=UNSET, alias="variableType")
    """The variable type. For more information see Variable types. Valid Values: AUTH_CODE | AVS | BILLING_ADDRESS_L1 |
    BILLING_ADDRESS_L2 | BILLING_CITY | BILLING_COUNTRY | BILLING_NAME | BILLING_PHONE | BILLING_STATE | BILLING_ZIP |
    CARD_BIN | CATEGORICAL | CURRENCY_CODE | EMAIL_ADDRESS | FINGERPRINT | FRAUD_LABEL | FREE_FORM_TEXT | IP_ADDRESS |
    NUMERIC | ORDER_ID | PAYMENT_TYPE | PHONE_NUMBER | PRICE | PRODUCT_CATEGORY | SHIPPING_ADDRESS_L1 |
    SHIPPING_ADDRESS_L2 | SHIPPING_CITY | SHIPPING_COUNTRY | SHIPPING_NAME | SHIPPING_PHONE | SHIPPING_STATE |
    SHIPPING_ZIP | USERAGENT"""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class CreateVariableRequestDict(TypedDict):
    name: str
    data_type: DataTypeCreateVariableRequestOrStr
    data_source: DataSourceCreateVariableRequestOrStr
    default_value: str
    description: NotRequired[str]
    variable_type: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
