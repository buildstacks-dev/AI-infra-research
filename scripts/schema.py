"""Typed evidence and source schemas for the research pipeline."""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field, model_validator


class Company(StrEnum):
    ALPHABET = "Alphabet"
    MICROSOFT = "Microsoft"
    AMAZON = "Amazon"
    META = "Meta"
    ORACLE = "Oracle"


class Category(StrEnum):
    REPORTED_DEBT = "reported_debt"
    FINANCING_OBLIGATION = "financing_obligation"
    EXISTING_FINANCE_LEASE_LIABILITY = "existing_finance_lease_liability"
    EXISTING_OPERATING_LEASE_LIABILITY = "existing_operating_lease_liability"
    LEASE_NOT_YET_COMMENCED = "lease_not_yet_commenced"
    PURCHASE_COMMITMENT = "purchase_commitment"
    GPU_COMMITMENT = "gpu_commitment"
    SERVER_COMMITMENT = "server_commitment"
    POWER_COMMITMENT = "power_commitment"
    CLOUD_CAPACITY_COMMITMENT = "cloud_capacity_commitment"
    GUARANTEE = "guarantee"
    PROJECT_FINANCE_BACKSTOP = "project_finance_backstop"
    JOINT_VENTURE_COMMITMENT = "joint_venture_commitment"
    OTHER_CONTRACTUAL_COMMITMENT = "other_contractual_commitment"
    COMMITMENTS_TABLE_TOTAL = "commitments_table_total"
    INVESTMENT_COMMITMENT = "investment_commitment"
    REMAINING_PERFORMANCE_OBLIGATION = "remaining_performance_obligation"
    CONTRACT_LIABILITY = "contract_liability"
    CUSTOMER_PREPAYMENT = "customer_prepayment"
    CUSTOMER_SUPPLIED_HARDWARE = "customer_supplied_hardware"
    CUSTOMER_FUNDING_AGGREGATE = "customer_funding_aggregate"
    CAPITAL_EXPENDITURES = "capital_expenditures"
    OPERATING_CASH_FLOW = "operating_cash_flow"
    FREE_CASH_FLOW = "free_cash_flow"
    DEPRECIATION = "depreciation"
    IMPAIRMENT = "impairment"


class AmountBasis(StrEnum):
    CARRYING_VALUE = "carrying_value"
    NOMINAL_UNDISCOUNTED = "nominal_undiscounted"
    PRESENT_VALUE = "present_value"
    CASH_FLOW_PERIOD = "cash_flow_period"
    AUTHORIZED_OR_FORECAST = "authorized_or_forecast"
    MIXED_OR_NOT_DISCLOSED = "mixed_or_not_disclosed"
    NOT_APPLICABLE = "not_applicable"


class AmountDirection(StrEnum):
    MAGNITUDE = "magnitude"
    NEGATIVE = "negative"


class BalanceSheetStatus(StrEnum):
    RECOGNIZED_LIABILITY = "recognized_liability"
    RECOGNIZED_ASSET = "recognized_asset"
    RECOGNIZED_CONTRACT_LIABILITY = "recognized_contract_liability"
    UNRECOGNIZED_COMMITMENT = "unrecognized_commitment"
    OFF_BALANCE_SHEET_DISCLOSURE = "off_balance_sheet_disclosure"
    FUTURE_REVENUE_DISCLOSURE = "future_revenue_disclosure"
    PERIOD_FLOW = "period_flow"
    NOT_APPLICABLE = "not_applicable"
    UNKNOWN = "unknown"


class CommencementStatus(StrEnum):
    COMMENCED = "commenced"
    NOT_COMMENCED = "not_commenced"
    PHASED_OR_MIXED = "phased_or_mixed"
    NOT_APPLICABLE = "not_applicable"
    UNKNOWN = "unknown"


class AISpecificity(StrEnum):
    AI_SPECIFIC = "ai_specific"
    CLOUD_OR_DATA_CENTER_RELATED = "cloud_or_data_center_related"
    MIXED_OR_COMPANY_WIDE = "mixed_or_company_wide"
    UNKNOWN = "unknown"


class ConfirmationStatus(StrEnum):
    REGULATOR_CONFIRMED = "regulator_confirmed"
    COMPANY_CONFIRMED = "company_confirmed"
    REPORTED = "reported"
    ESTIMATED = "estimated"
    DERIVED_FROM_FILING = "derived_from_filing"
    UNKNOWN = "unknown"


class Confidence(StrEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    UNKNOWN = "unknown"


class AggregateGroup(StrEnum):
    BALANCE_SHEET_FINANCING = "balance_sheet_financing"
    FUTURE_NOMINAL_COMMITMENTS = "future_nominal_commitments"
    FUTURE_REVENUE = "future_revenue"
    CUSTOMER_FUNDING = "customer_funding"
    PERIOD_CASH_FLOW = "period_cash_flow"
    NONADDITIVE_CONTEXT = "nonadditive_context"


class SourceRecord(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    source_id: str = Field(min_length=3)
    title: str = Field(min_length=3)
    publisher: str = Field(min_length=2)
    source_type: str = Field(min_length=2)
    source_tier: int = Field(ge=1, le=3)
    publication_date: date | None
    reporting_date: date | None
    url: str = Field(pattern=r"^https://")
    accession_number: str | None
    retrieved_at: date
    local_cache: str | None
    checksum_sha256: str | None = Field(default=None, pattern=r"^[a-f0-9]{64}$")
    notes: str


class SourceInventory(BaseModel):
    model_config = ConfigDict(extra="forbid")

    sources: list[SourceRecord]

    @model_validator(mode="after")
    def unique_ids(self) -> SourceInventory:
        ids = [source.source_id for source in self.sources]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate source_id in source inventory")
        return self


class EvidenceRow(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    record_id: str = Field(min_length=3)
    company: Company
    reporting_period: date
    filing_date: date
    source_id: str
    source_url: str = Field(pattern=r"^https://")
    source_type: str
    source_tier: int = Field(ge=1, le=3)
    source_locator: str = Field(min_length=3)
    category: Category
    subcategory: str
    amount_usd: Decimal | None
    amount_direction: AmountDirection = AmountDirection.MAGNITUDE
    currency: str = Field(min_length=3, max_length=3)
    amount_original: Decimal | None = None
    amount_basis: str
    nominal_or_present_value: AmountBasis
    balance_sheet_status: BalanceSheetStatus
    commencement_status: CommencementStatus
    expected_commencement: str | None
    contract_duration: str | None
    payment_schedule: str | None
    ai_specificity: AISpecificity
    confirmation_status: ConfirmationStatus
    confidence: Confidence
    aggregate_group: AggregateGroup
    parent_category: Category | None
    parent_record_id: str | None
    possible_overlap: str | None
    quoted_evidence: str | None = Field(default=None, max_length=500)
    analyst_notes: str
    period_alignment_note: str | None
    last_verified: date
    included_in_primary_comparison: bool
    included_in_obligation_total: bool
    inclusion_reason: str | None
    exclusion_reason: str | None

    @model_validator(mode="after")
    def semantic_rules(self) -> EvidenceRow:
        if self.amount_usd is not None and self.amount_usd < 0:
            raise ValueError("amount_usd must be non-negative; direction belongs in notes")
        if self.amount_original is not None and self.amount_original < 0:
            raise ValueError("amount_original must be non-negative")
        if self.included_in_primary_comparison and self.amount_usd is None:
            raise ValueError("comparison rows require amount_usd")
        if self.included_in_obligation_total and self.amount_usd is None:
            raise ValueError("additive rows require amount_usd")
        if self.confirmation_status is ConfirmationStatus.UNKNOWN and self.amount_usd is not None:
            raise ValueError("unknown values must remain null")
        if self.parent_record_id == self.record_id:
            raise ValueError("a row cannot be its own parent")
        if self.category is Category.REMAINING_PERFORMANCE_OBLIGATION:
            if self.included_in_obligation_total:
                raise ValueError("RPO cannot enter an obligation total")
            if self.aggregate_group is not AggregateGroup.FUTURE_REVENUE:
                raise ValueError("RPO must stay in the future_revenue group")
        if self.category is Category.CUSTOMER_SUPPLIED_HARDWARE:
            if self.included_in_obligation_total:
                raise ValueError("customer-supplied hardware cannot enter an obligation total")
            if self.balance_sheet_status is BalanceSheetStatus.RECOGNIZED_CONTRACT_LIABILITY:
                raise ValueError(
                    "customer-supplied hardware is not automatically a cash prepayment"
                )
        if self.included_in_obligation_total and self.exclusion_reason:
            raise ValueError("an included row cannot also have an exclusion_reason")
        if not self.included_in_obligation_total and not self.exclusion_reason:
            raise ValueError("non-additive rows require an exclusion_reason")
        return self


class EvidenceFile(BaseModel):
    model_config = ConfigDict(extra="forbid")

    evidence: list[EvidenceRow]

    @model_validator(mode="after")
    def unique_records(self) -> EvidenceFile:
        ids = [row.record_id for row in self.evidence]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate record_id in evidence")
        return self
