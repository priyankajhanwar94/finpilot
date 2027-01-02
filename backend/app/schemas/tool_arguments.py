from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ToolArguments(BaseModel):
    model_config = ConfigDict(extra="forbid")


class GetTransactionsArgs(ToolArguments):
    status: str | None = None
    min_amount: Decimal | None = Field(default=None, ge=0)
    limit: int = Field(default=20, ge=1, le=100)


class GetPendingTransactionsArgs(ToolArguments):
    min_amount: Decimal | None = Field(default=None, ge=0)
    limit: int = Field(default=20, ge=1, le=100)


class GetTransactionSummaryArgs(ToolArguments):
    pass


class GetTransactionHistoryArgs(ToolArguments):
    account_id: str = Field(min_length=1)


class InvestigateDelayedPaymentsArgs(ToolArguments):
    min_amount: Decimal = Field(default=Decimal("500000"), ge=0)
    hours_pending: int = Field(default=48, ge=1)
    limit: int = Field(default=20, ge=1, le=100)


class SearchBankingPoliciesArgs(ToolArguments):
    question: str = Field(min_length=1, max_length=2000)