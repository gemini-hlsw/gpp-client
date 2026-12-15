from typing import Any, Literal, Optional

from pydantic import Field

from .base_model import BaseModel
from .enums import (
    CalculationState,
    Existence,
    GroupConstraintViolationCode,
    GroupStatus,
    ProgramType,
    ProposalStatus,
    ScienceBand,
    Site,
    TimeAccountingCategory,
)
from .fragments import SchedulerProposal


class GetSchedulerPrograms(BaseModel):
    programs: "GetSchedulerProgramsPrograms"


class GetSchedulerProgramsPrograms(BaseModel):
    has_more: bool = Field(alias="hasMore")
    matches: list["GetSchedulerProgramsProgramsMatches"]


class GetSchedulerProgramsProgramsMatches(BaseModel):
    id: Any
    name: Optional[Any]
    description: Optional[Any]
    existence: Existence
    type_: ProgramType = Field(alias="type")
    reference: Optional["GetSchedulerProgramsProgramsMatchesReference"]
    active: "GetSchedulerProgramsProgramsMatchesActive"
    proposal_status: ProposalStatus = Field(alias="proposalStatus")
    proposal: Optional["GetSchedulerProgramsProgramsMatchesProposal"]
    allocations: list["GetSchedulerProgramsProgramsMatchesAllocations"]
    time_charge: list["GetSchedulerProgramsProgramsMatchesTimeCharge"] = Field(
        alias="timeCharge"
    )
    all_group_elements: list["GetSchedulerProgramsProgramsMatchesAllGroupElements"] = (
        Field(alias="allGroupElements")
    )


class GetSchedulerProgramsProgramsMatchesReference(BaseModel):
    typename__: Literal[
        "CalibrationProgramReference",
        "CommissioningProgramReference",
        "EngineeringProgramReference",
        "ExampleProgramReference",
        "KeckProgramReference",
        "LibraryProgramReference",
        "MonitoringProgramReference",
        "ProgramReference",
        "ScienceProgramReference",
        "SubaruProgramReference",
        "SystemProgramReference",
    ] = Field(alias="__typename")
    label: Any
    type_: ProgramType = Field(alias="type")


class GetSchedulerProgramsProgramsMatchesActive(BaseModel):
    start: Any
    end: Any


class GetSchedulerProgramsProgramsMatchesProposal(SchedulerProposal):
    pass


class GetSchedulerProgramsProgramsMatchesAllocations(BaseModel):
    category: TimeAccountingCategory
    duration: "GetSchedulerProgramsProgramsMatchesAllocationsDuration"
    science_band: ScienceBand = Field(alias="scienceBand")


class GetSchedulerProgramsProgramsMatchesAllocationsDuration(BaseModel):
    hours: Any


class GetSchedulerProgramsProgramsMatchesTimeCharge(BaseModel):
    band: Optional[ScienceBand]
    time: "GetSchedulerProgramsProgramsMatchesTimeChargeTime"


class GetSchedulerProgramsProgramsMatchesTimeChargeTime(BaseModel):
    program: "GetSchedulerProgramsProgramsMatchesTimeChargeTimeProgram"
    total: "GetSchedulerProgramsProgramsMatchesTimeChargeTimeTotal"
    non_charged: "GetSchedulerProgramsProgramsMatchesTimeChargeTimeNonCharged" = Field(
        alias="nonCharged"
    )


class GetSchedulerProgramsProgramsMatchesTimeChargeTimeProgram(BaseModel):
    hours: Any


class GetSchedulerProgramsProgramsMatchesTimeChargeTimeTotal(BaseModel):
    hours: Any


class GetSchedulerProgramsProgramsMatchesTimeChargeTimeNonCharged(BaseModel):
    hours: Any


class GetSchedulerProgramsProgramsMatchesAllGroupElements(BaseModel):
    parent_group_id: Optional[Any] = Field(alias="parentGroupId")
    group: Optional["GetSchedulerProgramsProgramsMatchesAllGroupElementsGroup"]
    observation: Optional[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsObservation"
    ]


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroup(BaseModel):
    id: Any
    name: Optional[Any]
    minimum_required: Optional[Any] = Field(alias="minimumRequired")
    ordered: bool
    parent_id: Optional[Any] = Field(alias="parentId")
    parent_index: Any = Field(alias="parentIndex")
    minimum_interval: Optional[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupMinimumInterval"
    ] = Field(alias="minimumInterval")
    maximum_interval: Optional[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupMaximumInterval"
    ] = Field(alias="maximumInterval")
    system: bool
    progress: Optional[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgress"
    ]
    same_night: bool = Field(alias="sameNight")


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupMinimumInterval(
    BaseModel
):
    seconds: Any


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupMaximumInterval(
    BaseModel
):
    seconds: Any


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgress(BaseModel):
    calculation_state: CalculationState = Field(alias="calculationState")
    value: Optional[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValue"
    ]


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValue(BaseModel):
    status: GroupStatus
    completed: Any
    required: Any
    next_window: Optional[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueNextWindow"
    ] = Field(alias="nextWindow")
    violations: list[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueViolations"
    ]
    waived: list[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueWaived"
    ]


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueNextWindow(
    BaseModel
):
    preferred: Optional[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueNextWindowPreferred"
    ]
    allowed: "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueNextWindowAllowed"


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueNextWindowPreferred(
    BaseModel
):
    start: Any
    end: Optional[Any]


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueNextWindowAllowed(
    BaseModel
):
    start: Any
    end: Optional[Any]


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueViolations(
    BaseModel
):
    code: GroupConstraintViolationCode
    element: Optional[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueViolationsElement"
    ]
    night: Optional[
        "GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueViolationsNight"
    ]
    subgroup_id: Optional[Any] = Field(alias="subgroupId")


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueViolationsElement(
    BaseModel
):
    group_id: Optional[Any] = Field(alias="groupId")
    observation_id: Optional[Any] = Field(alias="observationId")


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueViolationsNight(
    BaseModel
):
    site: Site
    date: Any


class GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueWaived(
    BaseModel
):
    id: Any
    group_id: Any = Field(alias="groupId")


class GetSchedulerProgramsProgramsMatchesAllGroupElementsObservation(BaseModel):
    id: Any
    group_id: Optional[Any] = Field(alias="groupId")


GetSchedulerPrograms.model_rebuild()
GetSchedulerProgramsPrograms.model_rebuild()
GetSchedulerProgramsProgramsMatches.model_rebuild()
GetSchedulerProgramsProgramsMatchesAllocations.model_rebuild()
GetSchedulerProgramsProgramsMatchesTimeCharge.model_rebuild()
GetSchedulerProgramsProgramsMatchesTimeChargeTime.model_rebuild()
GetSchedulerProgramsProgramsMatchesAllGroupElements.model_rebuild()
GetSchedulerProgramsProgramsMatchesAllGroupElementsGroup.model_rebuild()
GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgress.model_rebuild()
GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValue.model_rebuild()
GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueNextWindow.model_rebuild()
GetSchedulerProgramsProgramsMatchesAllGroupElementsGroupProgressValueViolations.model_rebuild()
