from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VariableEntry(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the variable."""

    data_type: Optional[str] = Field(default=UNSET, alias="dataType")
    """The data type of the variable."""

    data_source: Optional[str] = Field(default=UNSET, alias="dataSource")
    """The data source of the variable."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """The default value of the variable."""

    description: Optional[str] = UNSET
    """The description of the variable."""

    variable_type: Optional[str] = Field(default=UNSET, alias="variableType")
    """The type of the variable. For more information see Variable types. Valid Values: AUTH_CODE | AVS |
    BILLING_ADDRESS_L1 | BILLING_ADDRESS_L2 | BILLING_CITY | BILLING_COUNTRY | BILLING_NAME | BILLING_PHONE |
    BILLING_STATE | BILLING_ZIP | CARD_BIN | CATEGORICAL | CURRENCY_CODE | EMAIL_ADDRESS | FINGERPRINT | FRAUD_LABEL |
    FREE_FORM_TEXT | IP_ADDRESS | NUMERIC | ORDER_ID | PAYMENT_TYPE | PHONE_NUMBER | PRICE | PRODUCT_CATEGORY |
    SHIPPING_ADDRESS_L1 | SHIPPING_ADDRESS_L2 | SHIPPING_CITY | SHIPPING_COUNTRY | SHIPPING_NAME | SHIPPING_PHONE |
    SHIPPING_STATE | SHIPPING_ZIP | USERAGENT"""


class VariableEntryDict(TypedDict):
    name: NotRequired[str]
    data_type: NotRequired[str]
    data_source: NotRequired[str]
    default_value: NotRequired[str]
    description: NotRequired[str]
    variable_type: NotRequired[str]
