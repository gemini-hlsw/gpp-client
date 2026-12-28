from typing import Any, Optional

from pydantic import Field

from .base_model import BaseModel
from .enums import (
    AltairMode,
    AltairNdFilter,
    ArcType,
    AttachmentType,
    Band,
    BlindOffsetType,
    Breakpoint,
    BrightnessIntegratedUnits,
    BrightnessSurfaceUnits,
    CalculationState,
    CalibrationRole,
    CalibrationSetType,
    CassRotator,
    CatalogName,
    ChargeClass,
    CloneSequenceMode,
    CloudExtinctionPreset,
    ConditionsExpectationType,
    ConditionsMeasurementSource,
    ConfigurationRequestStatus,
    ConsiderForBand3,
    CoolStarTemperature,
    DatabaseOperation,
    DatasetQaState,
    DatasetStage,
    EducationalStatus,
    EphemerisKeyType,
    ExchangePartner,
    ExecutionEventType,
    Existence,
    FieldLens,
    FixedGridShape,
    Flamingos2AcquisitionType,
    Flamingos2CustomSlitWidth,
    Flamingos2Decker,
    Flamingos2Disperser,
    Flamingos2Filter,
    Flamingos2Fpu,
    Flamingos2LyotWheel,
    Flamingos2ReadMode,
    Flamingos2ReadoutMode,
    Flamingos2Reads,
    Flamingos2WindowCover,
    FluxDensityContinuumIntegratedUnits,
    FluxDensityContinuumSurfaceUnits,
    FocalPlane,
    GalaxySpectrum,
    GcalArc,
    GcalContinuum,
    GcalDiffuser,
    GcalFilter,
    GcalShutter,
    GeminiCallForProposalsType,
    Gender,
    GhostBinning,
    GhostIfu1FiberAgitator,
    GhostIfu2FiberAgitator,
    GhostReadMode,
    GhostResolutionMode,
    GmosAmpCount,
    GmosAmpGain,
    GmosAmpReadMode,
    GmosBinning,
    GmosCustomSlitWidth,
    GmosDtax,
    GmosGratingOrder,
    GmosIfuAcquisitionRoi,
    GmosLongSlitAcquisitionRoi,
    GmosMosAcquisitionType,
    GmosNorthBuiltinFpu,
    GmosNorthFilter,
    GmosNorthGrating,
    GmosNorthIfuFpu,
    GmosRoi,
    GmosSouthBuiltinFpu,
    GmosSouthFilter,
    GmosSouthGrating,
    GmosSouthIfuFpu,
    GnirsAcquisitionType,
    GnirsCamera,
    GnirsDecker,
    GnirsFilter,
    GnirsFpuIfu,
    GnirsFpuOther,
    GnirsFpuSlit,
    GnirsGrating,
    GnirsPrism,
    GnirsReadMode,
    GnirsWellDepth,
    GroupConstraintsType,
    GroupConstraintViolationCode,
    GroupStandingStatus,
    GuideProbe,
    GuideState,
    HiiRegionSpectrum,
    Ignore,
    ImageQualityPreset,
    ImagingCapability,
    Instrument,
    KeckInstrument,
    LineFluxIntegratedUnits,
    LineFluxSurfaceUnits,
    ObservationPriority,
    ObservationQaState,
    ObservationValidationCode,
    ObservationWorkflowState,
    Observatory,
    ObserveClass,
    ObservingModeType,
    OffsetPurpose,
    Partner,
    PartnerLinkType,
    PlanetaryNebulaSpectrum,
    PlanetSpectrum,
    PosAngleConstraintMode,
    ProgramStatus,
    ProgramType,
    ProgramUserRole,
    ProposalStatus,
    QuasarSpectrum,
    SchedulingMode,
    ScienceBand,
    ScienceSubtype,
    ScorpioChannelSelection,
    ScorpioFpu,
    SeeingTrend,
    SequenceCommand,
    SequenceType,
    Site,
    SkyBackground,
    SlewStage,
    SmartGcalType,
    SpectroscopyCapability,
    StellarLibrarySpectrum,
    StepStage,
    SubaruCallForProposalsType,
    SubaruInstrument,
    TacCategory,
    TacPartnerDecision,
    TargetDisposition,
    TelluricTag,
    TimeAccountingCategory,
    TimeChargeCorrectionOp,
    TimingWindowInclusion,
    TooActivation,
    TooTriggerStatus,
    UnchargedTimeCategory,
    UserType,
    VisitorObservingModeType,
    WaterVapor,
    WavelengthOrder,
)


class AddDatasetEventInput(BaseModel):
    """DatasetEvent creation parameters."""

    dataset_id: Any = Field(alias=str("datasetId"))
    "Dataset id"
    dataset_stage: DatasetStage = Field(alias=str("datasetStage"))
    "Dataset execution stage."
    client_time: Optional[Any] = Field(alias=str("clientTime"), default=None)
    "Time the event occurred, if the client wishes to supply it.  When omitted, the\ntime the event is received by the ODB is used instead.  A supplied time that\nfalls outside the visit's expected timeframe is rejected."
    idempotency_key: Optional[Any] = Field(alias=str("idempotencyKey"), default=None)
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."


class AddProgramUserInput(BaseModel):
    program_id: Any = Field(alias=str("programId"))
    role: ProgramUserRole
    set_: Optional["ProgramUserPropertiesInput"] = Field(alias=str("SET"), default=None)


class AddSequenceEventInput(BaseModel):
    """SequenceEvent creation parameters."""

    visit_id: Any = Field(alias=str("visitId"))
    command: SequenceCommand
    client_time: Optional[Any] = Field(alias=str("clientTime"), default=None)
    "Time the event occurred, if the client wishes to supply it.  When omitted, the\ntime the event is received by the ODB is used instead.  A supplied time that\nfalls outside the visit's expected timeframe is rejected."
    idempotency_key: Optional[Any] = Field(alias=str("idempotencyKey"), default=None)
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."


class AddSlewEventInput(BaseModel):
    """SlewEvent creation parameters."""

    observation_id: Any = Field(alias=str("observationId"))
    slew_stage: SlewStage = Field(alias=str("slewStage"))
    client_time: Optional[Any] = Field(alias=str("clientTime"), default=None)
    "Time the event occurred, if the client wishes to supply it.  When omitted, the\ntime the event is received by the ODB is used instead.  A supplied time that\nfalls outside the visit's expected timeframe is rejected."
    idempotency_key: Optional[Any] = Field(alias=str("idempotencyKey"), default=None)
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."


class AddStepEventInput(BaseModel):
    """StepEvent creation parameters."""

    step_id: Any = Field(alias=str("stepId"))
    visit_id: Any = Field(alias=str("visitId"))
    step_stage: StepStage = Field(alias=str("stepStage"))
    client_time: Optional[Any] = Field(alias=str("clientTime"), default=None)
    "Time the event occurred, if the client wishes to supply it.  When omitted, the\ntime the event is received by the ODB is used instead.  A supplied time that\nfalls outside the visit's expected timeframe is rejected."
    idempotency_key: Optional[Any] = Field(alias=str("idempotencyKey"), default=None)
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."


class AddEventBatchEntryInput(BaseModel):
    """A single event within an 'addEventBatch'.  Exactly one of the fields must be
    set, identifying the event type.  Unlike the singular mutations, every event in
    a batch must supply both a 'clientTime' and an 'idempotencyKey' (see
    'addEventBatch')."""

    dataset: Optional["AddDatasetEventInput"] = None
    sequence: Optional["AddSequenceEventInput"] = None
    slew: Optional["AddSlewEventInput"] = None
    step: Optional["AddStepEventInput"] = None


class AddEventBatchInput(BaseModel):
    """Input to the 'addEventBatch' mutation, recording a batch of execution events in a
    single request.

    Because a batch shares one database transaction, its events would otherwise all
    receive the same recorded time; every event must therefore supply its own
    'clientTime' (the mutation fails otherwise).  Every event must also supply a
    distinct 'idempotencyKey' so the batch can be retried safely.  All events must
    belong to the same observation."""

    events: list["AddEventBatchEntryInput"]


class AddTimeChargeCorrectionInput(BaseModel):
    """Input to the 'addTimeChargeCorrection' mutation. Identifies the visit
    that will be corrected and describes the correction itself."""

    visit_id: Any = Field(alias=str("visitId"))
    correction: "TimeChargeCorrectionInput"


class AirMassRangeInput(BaseModel):
    """Air mass range creation and edit parameters"""

    min: Optional[Any] = None
    max: Optional[Any] = None


class AllocationInput(BaseModel):
    """An individual time allocation input."""

    category: TimeAccountingCategory
    science_band: ScienceBand = Field(alias=str("scienceBand"))
    duration: "TimeSpanInput"


class AngleInput(BaseModel):
    """Create an angle from a signed value.  Choose exactly one of the available units."""

    microarcseconds: Optional[Any] = None
    microseconds: Optional[Any] = None
    milliarcseconds: Optional[Any] = None
    milliseconds: Optional[Any] = None
    arcseconds: Optional[Any] = None
    seconds: Optional[Any] = None
    arcminutes: Optional[Any] = None
    minutes: Optional[Any] = None
    degrees: Optional[Any] = None
    hours: Optional[Any] = None
    dms: Optional[str] = None
    hms: Optional[str] = None


class BandBrightnessIntegratedInput(BaseModel):
    """Create or edit a band brightness value with integrated magnitude units.  When creating a new value, all fields except "error" are required."""

    band: Band
    value: Optional[Any] = None
    "The value field is required when creating a new instance of BandBrightnessIntegrated, but optional when editing"
    units: Optional[BrightnessIntegratedUnits] = None
    "The units field is required when creating a new instance of BandBrightnessIntegrated, but optional when editing"
    error: Optional[Any] = None
    "Error values are optional"


class BandBrightnessSurfaceInput(BaseModel):
    """Create or edit a band brightness value with surface magnitude units.  When creating a new value, all fields except "error" are required."""

    band: Band
    value: Optional[Any] = None
    "The value field is required when creating a new instance of BandBrightnessSurface, but optional when editing"
    units: Optional[BrightnessSurfaceUnits] = None
    "The units field is required when creating a new instance of BandBrightnessSurface, but optional when editing"
    error: Optional[Any] = None
    "Error values are optional"


class BandNormalizedIntegratedInput(BaseModel):
    """Create or edit a band normalized value with integrated magnitude units.  Specify at least "brightnesses" when creating a new BandNormalizedIntegrated."""

    sed: Optional["UnnormalizedSedInput"] = None
    "The sed field is optional and nullable"
    brightnesses: Optional[list["BandBrightnessIntegratedInput"]] = None
    "The brightnesses field is required when creating a new instance of BandNormalizedIntegrated, but optional when editing"


class BandNormalizedSurfaceInput(BaseModel):
    """Create or edit a band normalized value with surface magnitude units.  Specify at least "brightnesses" when creating a new BandNormalizedSurface."""

    sed: Optional["UnnormalizedSedInput"] = None
    "The sed field is optional and nullable"
    brightnesses: Optional[list["BandBrightnessSurfaceInput"]] = None
    "The brightnesses field is required when creating a new instance of BandNormalizedSurface, but optional when editing"


class GeminiCallPropertiesInput(BaseModel):
    """Gemini-specific CfP properties input."""

    type_: Optional[GeminiCallForProposalsType] = Field(alias=str("type"), default=None)
    "Type of the call. Required on create."
    coordinate_limits: Optional["SiteCoordinateLimitsInput"] = Field(
        alias=str("coordinateLimits"), default=None
    )
    "Coordinate limits.  If not specified, they will default according to the\ncoordinates that are safely visible during the active period of the call."
    instruments: Optional[list[Instrument]] = None
    "When specified, the call is limited to the listed instruments.  When not\nspecified, all otherwise available instruments may be used.  When editing,\nsupply the entire list of instruments to set.  Nullable on edit."
    proprietary_months: Optional[Any] = Field(
        alias=str("proprietaryMonths"), default=None
    )
    "The default proprietary period for proposals linked to this call.  If not\nspecified, the default period for the call type will be used."
    exchange_partners: Optional[list["CallForProposalsExchangePartnerInput"]] = Field(
        alias=str("exchangePartners"), default=None
    )
    "Exchange partners that may apply for Gemini time on this call, if any, each\nwith an optional submission deadline override.  This value is optional and\ndefaults to an empty array.  It may be assigned a null value to reset it to\nthe empty array.  When editing, supply the entire list of exchange partners to\nset."


class KeckCallPropertiesInput(BaseModel):
    """Keck-specific CfP properties input."""

    instruments: Optional[list[KeckInstrument]] = None
    "When specified, the call is limited to the listed instruments.  When not\nspecified, all otherwise available instruments may be used.  When editing,\nsupply the entire list of instruments to set.  Nullable on edit."
    coordinate_limits: Optional["CoordinateLimitsInput"] = Field(
        alias=str("coordinateLimits"), default=None
    )
    "Coordinate limits, associated with Keck, for targets that may be observed in\nthis Call for Proposals.   If not specified, they will default according to\nthe coordinates that are safely visible during the active period of the call."


class SubaruCallPropertiesInput(BaseModel):
    """Subaru-specific call for proposals properties input."""

    type_: Optional[SubaruCallForProposalsType] = Field(alias=str("type"), default=None)
    "Subaru proposal type.  If not specified, defaults to NORMAL."
    instruments: Optional[list[SubaruInstrument]] = None
    "When specified, the call is limited to the listed instruments.  When not\nspecified, all otherwise available instruments may be used.  When editing,\nsupply the entire list of instruments to set.  Nullable on edit."
    coordinate_limits: Optional["CoordinateLimitsInput"] = Field(
        alias=str("coordinateLimits"), default=None
    )
    "Coordinate limits, associated with Subar, for targets that may be observed in\nthis Call for Proposals.   If not specified, they will default according to\nthe coordinates that are safely visible during the active period of the call."


class CallForProposalsPropertiesInput(BaseModel):
    """The properties of a Call for Proposal in an input for creation and editing."""

    semester: Optional[Any] = None
    "Semester associated with the call. Required on create."
    title: Optional[Any] = None
    "The CfP title.  If not set then a title will be determined from the CfP\nproperties.  This property is not required on create and may be assigned\na null value to return to the default."
    active_start: Optional[Any] = Field(alias=str("activeStart"), default=None)
    "Active period start date (inclusive) for this call.  The date is considered to\nbe the local date at each observation site.  Observations may begin the\nevening of the indicated date at the site of the observation.\n\nThe start date is required on create and must be before the `activeEnd` date.\nNot nullable.  Limited to dates between 1900 and 2100 (exclusive)."
    active_end: Optional[Any] = Field(alias=str("activeEnd"), default=None)
    "Active period end date (exclusive) for this call.  The date is considered to\nbe the local date at each observation site.  Observations may end the\nmorning of the indicated date at the site of the observation.\n\nThe end date is required on create and must be after the `activeStart` date.\nNot nullable.  Limited to dates between 1900 and 2100 (exclusive)."
    partners: Optional[list["CallForProposalsPartnerInput"]] = None
    "Partners that may participate in the call along with their respective\ndeadlines.  When editing, supply the entire list of all partners. Defaults to\nall partners."
    submission_deadline_default: Optional[Any] = Field(
        alias=str("submissionDeadlineDefault"), default=None
    )
    "Specifies a submission deadline to use for any partners without an explicit\npartner deadline."
    existence: Optional[Existence] = None
    "DELETED or PRESENT.  On create defaults to PRESENT."
    gemini: Optional["GeminiCallPropertiesInput"] = None
    "Gemini-observatory-specific properties.  Set this value for Gemini-bound\nproposals.  If set, neither `keck` nor `subaru` may be non-null.  Exactly\none of `gemini`, `keck` or `subaru` must be non-null."
    keck: Optional["KeckCallPropertiesInput"] = None
    "Keck-observatory-specific properties.  Set this value for Keck-bound\nproposals.  If set, neither `gemini` nor `subaru` may be non-null.  Exactly\none of `gemini`, `keck` or `subaru` must be non-null."
    subaru: Optional["SubaruCallPropertiesInput"] = None
    "Subaru-observatory-specific properties.  Set this value for Subaru-bound\nproposals.  If set, neither `gemini` nor `keck` may be non-null.  Exactly\none of `gemini`, `keck` or `subaru` must be non-null."


class SiteCoordinateLimitsInput(BaseModel):
    """Coordinate limits input per site."""

    north: Optional["CoordinateLimitsInput"] = None
    south: Optional["CoordinateLimitsInput"] = None


class CoordinateLimitsInput(BaseModel):
    ra_start: Optional["RightAscensionInput"] = Field(
        alias=str("raStart"), default=None
    )
    "Optional RA limit start RA."
    ra_end: Optional["RightAscensionInput"] = Field(alias=str("raEnd"), default=None)
    "Optional RA limit end RA."
    dec_start: Optional["DeclinationInput"] = Field(alias=str("decStart"), default=None)
    "Optional declination limit start declination."
    dec_end: Optional["DeclinationInput"] = Field(alias=str("decEnd"), default=None)
    "Optional declination limit end declination."


class CallForProposalsPartnerInput(BaseModel):
    gemini_partner: Partner = Field(alias=str("geminiPartner"))
    submission_deadline_override: Optional[Any] = Field(
        alias=str("submissionDeadlineOverride"), default=None
    )
    "If this partner has an explicit submission deadline that overrides the\nCall for Proposals 'defaultSubmissionDeadine' then it is specified here.\nOtherwise, the partner deadline is the default deadline for the call."


class CallForProposalsExchangePartnerInput(BaseModel):
    exchange_partner: ExchangePartner = Field(alias=str("exchangePartner"))
    submission_deadline_override: Optional[Any] = Field(
        alias=str("submissionDeadlineOverride"), default=None
    )
    "If this exchange partner has an explicit submission deadline that overrides\nthe Call for Proposals 'defaultSubmissionDeadine' then it is specified here.\nOtherwise, the partner deadline is the default deadline for the call."


class CatalogInfoInput(BaseModel):
    """Catalog id consisting of catalog name, string identifier and an optional object type"""

    name: Optional[CatalogName] = None
    "The name field must be either specified or skipped altogether.  It cannot be unset with a null value."
    id: Optional[Any] = None
    "The id field must be either specified or skipped altogether.  It cannot be unset with a null value."
    object_type: Optional[Any] = Field(alias=str("objectType"), default=None)
    "The objectType field may be unset by assigning a null value, or ignored by skipping it altogether"


class ChangeProgramUserRoleInput(BaseModel):
    """Input used to change the role of a program user."""

    program_user_id: Any = Field(alias=str("programUserId"))
    "Program user to update."
    new_role: ProgramUserRole = Field(alias=str("newRole"))
    "New role they should assume."


class ChangePrincipalInvestigatorInput(BaseModel):
    """Input to changePrincipalInvestigator: the coinvestigator to promote to PI."""

    program_user_id: Any = Field(alias=str("programUserId"))
    "Program user (currently a coinvestigator) to make the new PI."


class CloneObservationInput(BaseModel):
    """Describes an observation clone operation, making any edits in the `SET`
    parameter.  The observation status in the cloned observation defaults to NEW.
    Identify the observation to clone by specifying either its id or reference.  If
    both are specified, they must refer to the same observation.  If neither is
    specified, nothing will be cloned."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    set_: Optional["ObservationPropertiesInput"] = Field(alias=str("SET"), default=None)
    sequence: CloneSequenceMode = CloneSequenceMode.NONE
    "Which steps, if any, of the source's materialized sequences to copy into the\nclone.  Any mode other than NONE cannot be combined with an observing mode or\nscience requirements edit in SET.  When SET edits the asterism, only the\nscience sequence is copied and the acquisition is generated for the new\ntargets; copied science steps keep their exposure times regardless."


class CopyObservationsInput(BaseModel):
    """Describes a copy of observations to another program.  The copies bring their
    targets, which are shared with identical targets already in the destination
    program, and their custom SED files.  They start with no execution history."""

    observation_ids: list[Any] = Field(alias=str("observationIds"))
    "The observations to copy, at most 100.  They must all belong to one program.\nThey are copied in the order that program lists them, whatever their order here."
    destination_program_id: Any = Field(alias=str("destinationProgramId"))
    "The destination program, which must differ from the observations' program."
    group_id: Optional[Any] = Field(alias=str("groupId"), default=None)
    "The group to place the copies in.  When neither this nor `afterObservationId`\nis given the copies go to the top level of the program."
    after_observation_id: Optional[Any] = Field(
        alias=str("afterObservationId"), default=None
    )
    "An observation of the destination program to place the copies directly after.\nMay not be combined with `groupId`."
    copy_finder_charts: bool = Field(alias=str("copyFinderCharts"), default=False)
    "Whether the finder charts linked to the observations are copied."
    copy_mos_masks: bool = Field(alias=str("copyMosMasks"), default=False)
    "Whether the MOS masks the observations use are copied.  When they are not, the\ncopies have no mask selected."
    sequence: CloneSequenceMode = CloneSequenceMode.NONE
    "Which steps, if any, of each source's materialized sequences are copied.\nCopied steps that use a MOS mask need `copyMosMasks`."


class CloneTargetInput(BaseModel):
    """Describes a target clone operation, making any edits in the `SET` parameter and replacing the target in the selected `REPLACE_IN` observations"""

    target_id: Any = Field(alias=str("targetId"))
    set_: Optional["TargetPropertiesInput"] = Field(alias=str("SET"), default=None)
    replace_in: Optional[list[Any]] = Field(alias=str("REPLACE_IN"), default=None)


class ConstraintSetInput(BaseModel):
    """Constraint set creation and editing parameters"""

    image_quality: Optional[ImageQualityPreset] = Field(
        alias=str("imageQuality"), default=None
    )
    "The imageQuality field is required when creating a new instance of ConstraintSet, but optional when editing"
    cloud_extinction: Optional[CloudExtinctionPreset] = Field(
        alias=str("cloudExtinction"), default=None
    )
    "The cloudExtinction field is required when creating a new instance of ConstraintSet, but optional when editing"
    sky_background: Optional[SkyBackground] = Field(
        alias=str("skyBackground"), default=None
    )
    "The skyBackground field is required when creating a new instance of ConstraintSet, but optional when editing"
    water_vapor: Optional[WaterVapor] = Field(alias=str("waterVapor"), default=None)
    "The waterVapor field is required when creating a new instance of ConstraintSet, but optional when editing"
    elevation_range: Optional["ElevationRangeInput"] = Field(
        alias=str("elevationRange"), default=None
    )
    "The elevationRange field is required when creating a new instance of ConstraintSet, but optional when editing"


class ConditionsEntryInput(BaseModel):
    measurement: Optional["ConditionsMeasurementInput"] = None
    intuition: Optional["ConditionsIntuitionInput"] = None


class ConditionsMeasurementInput(BaseModel):
    source: ConditionsMeasurementSource
    seeing: Optional["AngleInput"] = None
    extinction: Optional[Any] = None
    wavelength: Optional["WavelengthInput"] = None
    azimuth: Optional["AngleInput"] = None
    elevation: Optional["AngleInput"] = None


class ConditionsIntuitionInput(BaseModel):
    expectation: Optional["ConditionsExpectationInput"] = None
    seeing_trend: Optional[SeeingTrend] = Field(alias=str("seeingTrend"), default=None)


class ConditionsExpectationInput(BaseModel):
    type_: ConditionsExpectationType = Field(alias=str("type"))
    timeframe: "TimeSpanInput"


class CoordinatesInput(BaseModel):
    """Absolute coordinates relative base epoch"""

    ra: Optional["RightAscensionInput"] = None
    dec: Optional["DeclinationInput"] = None


class CreateCallForProposalsInput(BaseModel):
    set_: Optional["CallForProposalsPropertiesInput"] = Field(
        alias=str("SET"), default=None
    )


class CreateObservationInput(BaseModel):
    """Observation creation parameters.  One of programId or programReference is
    required.  If both are provided, they must refer to the same program."""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    set_: Optional["ObservationPropertiesInput"] = Field(alias=str("SET"), default=None)


class CreateProgramInput(BaseModel):
    """Program creation parameters"""

    set_: Optional["ProgramPropertiesInput"] = Field(alias=str("SET"), default=None)


class CreateProgramNoteInput(BaseModel):
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    set_: "ProgramNotePropertiesInput" = Field(alias=str("SET"))


class CreateProposalInput(BaseModel):
    """Input for creating a proposal."""

    program_id: Any = Field(alias=str("programId"))
    set_: "ProposalPropertiesInput" = Field(alias=str("SET"))


class CreateTargetInput(BaseModel):
    """Target creation parameters.  One of programId or programReference is required.
    If both are provided, they must refer to the same program."""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    set_: "TargetPropertiesInput" = Field(alias=str("SET"))


class DatasetPropertiesInput(BaseModel):
    """Editable dataset properties"""

    qa_state: Optional[DatasetQaState] = Field(alias=str("qaState"), default=None)
    comment: Optional[Any] = None


class DeclinationInput(BaseModel):
    """Declination, choose one of the available units"""

    microarcseconds: Optional[Any] = None
    degrees: Optional[Any] = None
    dms: Optional[Any] = None


class DeleteProgramUserInput(BaseModel):
    """Input for deleting a program user."""

    program_user_id: Any = Field(alias=str("programUserId"))


class DeleteProposalInput(BaseModel):
    """Input for deleting a proposal."""

    program_id: Any = Field(alias=str("programId"))


class EditAsterismsPatchInput(BaseModel):
    """Add or delete targets in an asterism"""

    add: Optional[list[Any]] = Field(alias=str("ADD"), default=None)
    delete: Optional[list[Any]] = Field(alias=str("DELETE"), default=None)


class ElevationRangeInput(BaseModel):
    """Elevation range creation and edit parameters.  Choose one of airMass or hourAngle constraints."""

    air_mass: Optional["AirMassRangeInput"] = Field(alias=str("airMass"), default=None)
    hour_angle: Optional["HourAngleRangeInput"] = Field(
        alias=str("hourAngle"), default=None
    )


class EmissionLineIntegratedInput(BaseModel):
    """Create or edit an emission line with integrated line flux units.  When creating a new value, all fields are required."""

    wavelength: "WavelengthInput"
    line_width: Optional[Any] = Field(alias=str("lineWidth"), default=None)
    "The lineWidth field is required when creating a new instance of EmissionLineIntegrated, but optional when editing"
    line_flux: Optional["LineFluxIntegratedInput"] = Field(
        alias=str("lineFlux"), default=None
    )
    "The lineFlux field is required when creating a new instance of EmissionLineIntegrated, but optional when editing"


class EmissionLineSurfaceInput(BaseModel):
    """Create or edit an emission line with surface line flux units.  When creating a new value, all fields are required."""

    wavelength: "WavelengthInput"
    line_width: Optional[Any] = Field(alias=str("lineWidth"), default=None)
    "The lineWidth field is required when creating a new instance of EmissionLineSurface, but optional when editing"
    line_flux: Optional["LineFluxSurfaceInput"] = Field(
        alias=str("lineFlux"), default=None
    )
    "The lineFlux field is required when creating a new instance of EmissionLineSurface, but optional when editing"


class EmissionLinesIntegratedInput(BaseModel):
    """Create or edit emission lines with integrated line flux and flux density continuum units. Both "lines" and "fluxDensityContinuum" are required when creating a new EmissionLinesIntegrated."""

    lines: Optional[list["EmissionLineIntegratedInput"]] = None
    "The lines field is required when creating a new instance of EmissionLinesIntegrated, but optional when editing"
    flux_density_continuum: Optional["FluxDensityContinuumIntegratedInput"] = Field(
        alias=str("fluxDensityContinuum"), default=None
    )
    "The fluxDensityContinuum field is required when creating a new instance of EmissionLinesIntegrated, but optional when editing"


class EmissionLinesSurfaceInput(BaseModel):
    """Create or edit emission lines with surface line flux and flux density continuum units. Both "lines" and "fluxDensityContinuum" are required when creating a new EmissionLinesSurface."""

    lines: Optional[list["EmissionLineSurfaceInput"]] = None
    "The lines field is required when creating a new instance of EmissionLinesSurface, but optional when editing"
    flux_density_continuum: Optional["FluxDensityContinuumSurfaceInput"] = Field(
        alias=str("fluxDensityContinuum"), default=None
    )
    "The fluxDensityContinuum field is required when creating a new instance of EmissionLinesSurface, but optional when editing"


class ExposureTimeModeInput(BaseModel):
    """Exposure time mode input.  Specify fixed or signal to noise, but not both"""

    signal_to_noise: Optional["SignalToNoiseExposureTimeModeInput"] = Field(
        alias=str("signalToNoise"), default=None
    )
    "The signalToNoise field must be either specified or skipped altogether.  It cannot be unset with a null value."
    time_and_count: Optional["TimeAndCountExposureTimeModeInput"] = Field(
        alias=str("timeAndCount"), default=None
    )
    "The timeAndCount field must be either specified or skipped altogether.  It cannot be unset with a null value."


class TimeAndCountExposureTimeModeInput(BaseModel):
    """Time And Count exposure time mode parameters"""

    time: "TimeSpanInput"
    "Exposure time of a single exposure (per coadd, for instruments with coadds), which must be greater than zero."
    count: Any
    "Number of frames, which must be greater than zero.  A frame is what the detector delivers: `coadds` exposures summed on chip."
    at: "WavelengthInput"
    "S/N at wavelength."


class FluxDensity(BaseModel):
    """Flux density entry"""

    wavelength: "WavelengthInput"
    density: Any


class FluxDensityContinuumIntegratedInput(BaseModel):
    """A flux density continuum value with integrated units"""

    value: Any
    units: FluxDensityContinuumIntegratedUnits
    error: Optional[Any] = None


class FluxDensityContinuumSurfaceInput(BaseModel):
    """A flux density continuum value with surface units"""

    value: Any
    units: FluxDensityContinuumSurfaceUnits
    error: Optional[Any] = None


class GaussianInput(BaseModel):
    """Create or edit a gaussian source.  Specify both "fwhm" and "spectralDefinition" when creating a new Gaussian."""

    fwhm: Optional["AngleInput"] = None
    "The fwhm field is required when creating a new instance of Gaussian, but optional when editing"
    spectral_definition: Optional["SpectralDefinitionIntegratedInput"] = Field(
        alias=str("spectralDefinition"), default=None
    )
    "The spectralDefinition field is required when creating a new instance of Gaussian, but optional when editing"


class GmosCcdModeInput(BaseModel):
    """GMOS CCD readout input parameters"""

    x_bin: Optional[GmosBinning] = Field(alias=str("xBin"), default=None)
    "X Binning, defaults to 'ONE'."
    y_bin: Optional[GmosBinning] = Field(alias=str("yBin"), default=None)
    "Y Binning, defaults to 'ONE'."
    amp_count: Optional[GmosAmpCount] = Field(alias=str("ampCount"), default=None)
    "Amp Count, defaults to 'TWELVE'."
    amp_gain: Optional[GmosAmpGain] = Field(alias=str("ampGain"), default=None)
    "Amp Gain, defaults to 'LOW'"
    amp_read_mode: Optional[GmosAmpReadMode] = Field(
        alias=str("ampReadMode"), default=None
    )
    "Amp Read Mode, defaults to 'SLOW'"


class GmosCustomMaskInput(BaseModel):
    """GMOS custom mask input parameters.

    Skipping `customMask` leaves the existing mask untouched while supplying it
    replaces the mask outright, `slitWidth` must be resent even when only the
    attachment changes."""

    attachment_id: Optional[Any] = Field(alias=str("attachmentId"), default=None)
    "The MOS mask attachment id, or null if the mask has not yet been defined.\nNull is the normal state before the mask is attached in Phase 2."
    slit_width: Optional[GmosCustomSlitWidth] = Field(
        alias=str("slitWidth"), default=None
    )
    "Custom mask slit width.  A daytime calibration set may leave it out: it is\nthen the allowed width nearest the mean width of the mask's science slits.\nRequired everywhere else."


class GmosNodAndShuffleConfigInput(BaseModel):
    """Turns on, or edits, the nod & shuffle option of a GMOS observing mode.  Each
    field sets a value explicitly.  It may be unset by assigning a null value, so
    that it takes its default, or ignored by skipping it altogether.  An empty
    input turns the option on with every default."""

    explicit_telescope_config_a: Optional["TelescopeConfigInput"] = Field(
        alias=str("explicitTelescopeConfigA"), default=None
    )
    "Nod position A, which replaces the whole position.  Unlike the mode's\ntelescope configurations, a nod position may be on the SKY."
    explicit_telescope_config_b: Optional["TelescopeConfigInput"] = Field(
        alias=str("explicitTelescopeConfigB"), default=None
    )
    "Nod position B, as for `explicitTelescopeConfigA`."
    explicit_use_electronic_offsetting: Optional[bool] = Field(
        alias=str("explicitUseElectronicOffsetting"), default=None
    )
    "Whether to nod with electronic offsets."
    explicit_shuffle_offset: Optional[Any] = Field(
        alias=str("explicitShuffleOffset"), default=None
    )
    "Shuffle distance, in unbinned detector rows."
    explicit_time_per_position: Optional["TimeSpanInput"] = Field(
        alias=str("explicitTimePerPosition"), default=None
    )
    "Exposure at each nod position of each cycle, which must be a positive whole\nnumber of seconds."
    explicit_shuffle_cycles: Optional[Any] = Field(
        alias=str("explicitShuffleCycles"), default=None
    )
    "Number of nod cycles in a step."


class GmosNorthDynamicInput(BaseModel):
    """GMOS North instrument configuration input"""

    exposure: "TimeSpanInput"
    "Exposure time"
    readout: "GmosCcdModeInput"
    "GMOS CCD readout"
    dtax: GmosDtax
    "GMOS detector x offset"
    roi: GmosRoi
    "GMOS region of interest"
    grating_config: Optional["GmosNorthGratingConfigInput"] = Field(
        alias=str("gratingConfig"), default=None
    )
    "GMOS North grating"
    filter_: Optional[GmosNorthFilter] = Field(alias=str("filter"), default=None)
    "GMOS North filter"
    fpu: Optional["GmosNorthFpuInput"] = None
    "GMOS North FPU"


class GmosNorthFpuInput(BaseModel):
    """GMOS North FPU input parameters (choose custom or builtin)."""

    custom_mask: Optional["GmosCustomMaskInput"] = Field(
        alias=str("customMask"), default=None
    )
    "Custom mask FPU option"
    builtin: Optional[GmosNorthBuiltinFpu] = None
    "Builtin FPU option"


class GmosNorthGratingConfigInput(BaseModel):
    """GMOS North grating input parameters"""

    grating: GmosNorthGrating
    "GmosGmosNorth grating"
    order: GmosGratingOrder
    "GMOS grating order"
    wavelength: "WavelengthInput"
    "Grating wavelength"


class GmosNorthLongSlitAcquisitionInput(BaseModel):
    """Parameters that override acquisition defaults.  These are optional and may be specified to change
    the default behavior of the acquisition sequence."""

    explicit_filter: Optional[GmosNorthFilter] = Field(
        alias=str("explicitFilter"), default=None
    )
    "An explicit acquisition filter to use instead of the default.  The `explicitFilter`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe filter that will be used for the acquisition sequence is the broadband filter closest to\nthe central wavelength."
    explicit_roi: Optional[GmosLongSlitAcquisitionRoi] = Field(
        alias=str("explicitRoi"), default=None
    )
    "An explicit acquisition ROI mode to use instead of the default.  The `explicitRoi`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe ROI(s) that will be used for the acquisition sequence will depend on the science ROI."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the acquisition sequence.  If not specified, a default\nexposure time mode is used."


class GmosNorthLongSlitInput(BaseModel):
    """Edit or create GMOS North Long Slit advanced configuration"""

    grating: Optional[GmosNorthGrating] = None
    "The grating field must be either specified or skipped altogether.  It cannot be unset with a null value."
    filter_: Optional[GmosNorthFilter] = Field(alias=str("filter"), default=None)
    "The filter field may be unset by assigning a null value, or ignored by skipping it altogether"
    fpu: Optional[GmosNorthBuiltinFpu] = None
    "The fpu field must be either specified or skipped altogether.  It cannot be unset with a null value."
    central_wavelength: Optional["WavelengthInput"] = Field(
        alias=str("centralWavelength"), default=None
    )
    "The centralWavelength field must be either specified or skipped altogether.  It cannot be unset with a null value."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the science sequence.  If not specified, the exposure\ntime mode of the observation's science requirements are used."
    explicit_x_bin: Optional[GmosBinning] = Field(
        alias=str("explicitXBin"), default=None
    )
    "The explicitXBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_y_bin: Optional[GmosBinning] = Field(
        alias=str("explicitYBin"), default=None
    )
    "The explicitYBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_read_mode: Optional[GmosAmpReadMode] = Field(
        alias=str("explicitAmpReadMode"), default=None
    )
    "The explicitAmpReadMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_gain: Optional[GmosAmpGain] = Field(
        alias=str("explicitAmpGain"), default=None
    )
    "The explicitAmpGain field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_roi: Optional[GmosRoi] = Field(alias=str("explicitRoi"), default=None)
    "The explicitRoi field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_wavelength_dithers: Optional[list["WavelengthDitherInput"]] = Field(
        alias=str("explicitWavelengthDithers"), default=None
    )
    "The explicitWavelengthDithers field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_telescope_configs: Optional["SlitTelescopeConfigsInput"] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "The explicitTelescopeConfigs field may be unset by assigning a null value, or ignored by skipping it altogether"
    nod_and_shuffle: Optional["GmosNodAndShuffleConfigInput"] = Field(
        alias=str("nodAndShuffle"), default=None
    )
    "The nod & shuffle option.  It is turned off by assigning a null value, or\nignored by skipping it altogether."
    acquisition: Optional["GmosNorthLongSlitAcquisitionInput"] = None
    "Parameters that override acquisition defaults."


class GmosNorthImagingInput(BaseModel):
    """Edit or create GMOS North Imaging advanced configuration"""

    variant: Optional["ImagingVariantInput"] = None
    filters: Optional[list["GmosNorthImagingFilterInput"]] = None
    "The filters field must be specified with at least one filter. It cannot be\nunset with a null value."
    explicit_bin: Optional[GmosBinning] = Field(alias=str("explicitBin"), default=None)
    "The explicitBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_read_mode: Optional[GmosAmpReadMode] = Field(
        alias=str("explicitAmpReadMode"), default=None
    )
    "The explicitAmpReadMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_gain: Optional[GmosAmpGain] = Field(
        alias=str("explicitAmpGain"), default=None
    )
    "The explicitAmpGain field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_roi: Optional[GmosRoi] = Field(alias=str("explicitRoi"), default=None)
    "The explicitRoi field may be unset by assigning a null value, or ignored by skipping it altogether"


class GmosSouthDynamicInput(BaseModel):
    """GMOS South instrument configuration input"""

    exposure: "TimeSpanInput"
    "Exposure time"
    readout: "GmosCcdModeInput"
    "GMOS CCD readout"
    dtax: GmosDtax
    "GMOS detector x offset"
    roi: GmosRoi
    "GMOS region of interest"
    grating_config: Optional["GmosSouthGratingConfigInput"] = Field(
        alias=str("gratingConfig"), default=None
    )
    "GMOS South grating"
    filter_: Optional[GmosSouthFilter] = Field(alias=str("filter"), default=None)
    "GMOS South filter"
    fpu: Optional["GmosSouthFpuInput"] = None
    "GMOS South FPU"


class GmosSouthFpuInput(BaseModel):
    """GMOS South FPU input parameters (choose custom or builtin)."""

    custom_mask: Optional["GmosCustomMaskInput"] = Field(
        alias=str("customMask"), default=None
    )
    "Custom mask FPU option"
    builtin: Optional[GmosSouthBuiltinFpu] = None
    "Builtin FPU option"


class GmosSouthGratingConfigInput(BaseModel):
    """GMOS South grating input parameters"""

    grating: GmosSouthGrating
    "GmosGmosSouth grating"
    order: GmosGratingOrder
    "GMOS grating order"
    wavelength: "WavelengthInput"
    "Grating wavelength"


class GmosSouthLongSlitAcquisitionInput(BaseModel):
    """Parameters that override acquisition defaults.  These are optional and may be specified to change
    the default behavior of the acquisition sequence."""

    explicit_filter: Optional[GmosSouthFilter] = Field(
        alias=str("explicitFilter"), default=None
    )
    "An explicit acquisition filter to use instead of the default.  The `explicitFilter`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe filter that will be used for the acquisition sequence is the broadband filter closest to\nthe central wavelength."
    explicit_roi: Optional[GmosLongSlitAcquisitionRoi] = Field(
        alias=str("explicitRoi"), default=None
    )
    "An explicit acquisition ROI mode to use instead of the default.  The `explicitRoi`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe ROI(s) that will be used for the acquisition sequence will depend on the science ROI."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the acquisition sequence.  If not specified, a default\nexposure time mode is used."


class WarningDismissalInput(BaseModel):
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    "One of programId, proposalReference, and programReference must be supplied."
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    "One of programId, proposalReference, and programReference must be supplied."
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    "One of programId, proposalReference, and programReference must be supplied."
    justification: Any
    "Why the warnings should be dismissed.  It is included in the body of the email\nsent to the support staff."


class GmosSouthLongSlitInput(BaseModel):
    """Edit or create GMOS South Long Slit advanced configuration"""

    grating: Optional[GmosSouthGrating] = None
    "The grating field must be either specified or skipped altogether.  It cannot be unset with a null value."
    filter_: Optional[GmosSouthFilter] = Field(alias=str("filter"), default=None)
    "The filter field may be unset by assigning a null value, or ignored by skipping it altogether"
    fpu: Optional[GmosSouthBuiltinFpu] = None
    "The fpu field must be either specified or skipped altogether.  It cannot be unset with a null value."
    central_wavelength: Optional["WavelengthInput"] = Field(
        alias=str("centralWavelength"), default=None
    )
    "The centralWavelength field must be either specified or skipped altogether.  It cannot be unset with a null value."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the science sequence.  If not specified, the exposure\ntime mode of the observation's science requirements are used."
    explicit_x_bin: Optional[GmosBinning] = Field(
        alias=str("explicitXBin"), default=None
    )
    "The explicitXBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_y_bin: Optional[GmosBinning] = Field(
        alias=str("explicitYBin"), default=None
    )
    "The explicitYBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_read_mode: Optional[GmosAmpReadMode] = Field(
        alias=str("explicitAmpReadMode"), default=None
    )
    "The explicitAmpReadMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_gain: Optional[GmosAmpGain] = Field(
        alias=str("explicitAmpGain"), default=None
    )
    "The explicitAmpGain field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_roi: Optional[GmosRoi] = Field(alias=str("explicitRoi"), default=None)
    "The explicitRoi field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_wavelength_dithers: Optional[list["WavelengthDitherInput"]] = Field(
        alias=str("explicitWavelengthDithers"), default=None
    )
    "The explicitWavelengthDithers field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_telescope_configs: Optional["SlitTelescopeConfigsInput"] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "The explicitTelescopeConfigs field may be unset by assigning a null value, or ignored by skipping it altogether"
    nod_and_shuffle: Optional["GmosNodAndShuffleConfigInput"] = Field(
        alias=str("nodAndShuffle"), default=None
    )
    "The nod & shuffle option.  It is turned off by assigning a null value, or\nignored by skipping it altogether."
    acquisition: Optional["GmosSouthLongSlitAcquisitionInput"] = None
    "Parameters that override acquisition defaults."


class GmosNorthIfuInput(BaseModel):
    """Edit or create GMOS North IFU advanced configuration"""

    grating: Optional[GmosNorthGrating] = None
    "The grating field must be either specified or skipped altogether.  It cannot be unset with a null value."
    filter_: Optional[GmosNorthFilter] = Field(alias=str("filter"), default=None)
    "The filter field may be unset by assigning a null value, or ignored by skipping it altogether"
    fpu: Optional[GmosNorthIfuFpu] = None
    "The IFU aperture.  It must be either specified or skipped altogether; it cannot\nbe unset with a null value."
    central_wavelength: Optional["WavelengthInput"] = Field(
        alias=str("centralWavelength"), default=None
    )
    "The centralWavelength field must be either specified or skipped altogether.  It cannot be unset with a null value."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the science sequence.  If not specified, the exposure\ntime mode of the observation's science requirements are used."
    explicit_ifu_analysis: Optional["GmosIfuAnalysisInput"] = Field(
        alias=str("explicitIfuAnalysis"), default=None
    )
    "How the ITC samples the IFU field.  The explicitIfuAnalysis field may be unset by\nassigning a null value, or ignored by skipping it altogether.  When unset the\ndefault sampling applies."
    explicit_x_bin: Optional[GmosBinning] = Field(
        alias=str("explicitXBin"), default=None
    )
    "The explicitXBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_y_bin: Optional[GmosBinning] = Field(
        alias=str("explicitYBin"), default=None
    )
    "The explicitYBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_read_mode: Optional[GmosAmpReadMode] = Field(
        alias=str("explicitAmpReadMode"), default=None
    )
    "The explicitAmpReadMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_gain: Optional[GmosAmpGain] = Field(
        alias=str("explicitAmpGain"), default=None
    )
    "The explicitAmpGain field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_roi: Optional[GmosRoi] = Field(alias=str("explicitRoi"), default=None)
    "The explicitRoi field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_wavelength_dithers: Optional[list["WavelengthDitherInput"]] = Field(
        alias=str("explicitWavelengthDithers"), default=None
    )
    "The explicitWavelengthDithers field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_telescope_configs: Optional[list["TelescopeConfigInput"]] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "The explicitTelescopeConfigs field may be unset by assigning a null value, or ignored by skipping it altogether"
    acquisition: Optional["GmosNorthIfuAcquisitionInput"] = None
    "Parameters that override acquisition defaults."


class GmosNorthIfuAcquisitionInput(BaseModel):
    """Parameters that override IFU acquisition defaults.  IFU acquisition images the
    field full frame, so (unlike long slit) there is no ROI to configure."""

    explicit_filter: Optional[GmosNorthFilter] = Field(
        alias=str("explicitFilter"), default=None
    )
    "An explicit acquisition filter to use instead of the default.  The `explicitFilter`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe filter that will be used for the acquisition sequence is the broadband filter closest to\nthe central wavelength."
    explicit_roi: Optional[GmosIfuAcquisitionRoi] = Field(
        alias=str("explicitRoi"), default=None
    )
    "An explicit acquisition ROI to use instead of the default.  The `explicitRoi` may be unset by\nassigning a null value, or ignored by skipping it altogether.  If not provided, the ROIs used\ndepend on the observation's calibration role."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the acquisition sequence."


class GmosSouthIfuInput(BaseModel):
    """Edit or create GMOS South IFU advanced configuration"""

    grating: Optional[GmosSouthGrating] = None
    "The grating field must be either specified or skipped altogether.  It cannot be unset with a null value."
    filter_: Optional[GmosSouthFilter] = Field(alias=str("filter"), default=None)
    "The filter field may be unset by assigning a null value, or ignored by skipping it altogether"
    fpu: Optional[GmosSouthIfuFpu] = None
    "The IFU aperture.  It must be either specified or skipped altogether; it cannot\nbe unset with a null value."
    central_wavelength: Optional["WavelengthInput"] = Field(
        alias=str("centralWavelength"), default=None
    )
    "The centralWavelength field must be either specified or skipped altogether.  It cannot be unset with a null value."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the science sequence.  If not specified, the exposure\ntime mode of the observation's science requirements are used."
    explicit_ifu_analysis: Optional["GmosIfuAnalysisInput"] = Field(
        alias=str("explicitIfuAnalysis"), default=None
    )
    "How the ITC samples the IFU field.  The explicitIfuAnalysis field may be unset by\nassigning a null value, or ignored by skipping it altogether.  When unset the\ndefault sampling applies."
    explicit_x_bin: Optional[GmosBinning] = Field(
        alias=str("explicitXBin"), default=None
    )
    "The explicitXBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_y_bin: Optional[GmosBinning] = Field(
        alias=str("explicitYBin"), default=None
    )
    "The explicitYBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_read_mode: Optional[GmosAmpReadMode] = Field(
        alias=str("explicitAmpReadMode"), default=None
    )
    "The explicitAmpReadMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_gain: Optional[GmosAmpGain] = Field(
        alias=str("explicitAmpGain"), default=None
    )
    "The explicitAmpGain field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_roi: Optional[GmosRoi] = Field(alias=str("explicitRoi"), default=None)
    "The explicitRoi field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_wavelength_dithers: Optional[list["WavelengthDitherInput"]] = Field(
        alias=str("explicitWavelengthDithers"), default=None
    )
    "The explicitWavelengthDithers field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_telescope_configs: Optional[list["TelescopeConfigInput"]] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "The explicitTelescopeConfigs field may be unset by assigning a null value, or ignored by skipping it altogether"
    nod_and_shuffle: Optional["GmosNodAndShuffleConfigInput"] = Field(
        alias=str("nodAndShuffle"), default=None
    )
    "The nod & shuffle option.  It is turned off by assigning a null value, or\nignored by skipping it altogether."
    acquisition: Optional["GmosSouthIfuAcquisitionInput"] = None
    "Parameters that override acquisition defaults."


class GmosSouthIfuAcquisitionInput(BaseModel):
    """Parameters that override IFU acquisition defaults.  IFU acquisition images the
    field full frame, so (unlike long slit) there is no ROI to configure."""

    explicit_filter: Optional[GmosSouthFilter] = Field(
        alias=str("explicitFilter"), default=None
    )
    "An explicit acquisition filter to use instead of the default.  The `explicitFilter`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe filter that will be used for the acquisition sequence is the broadband filter closest to\nthe central wavelength."
    explicit_roi: Optional[GmosIfuAcquisitionRoi] = Field(
        alias=str("explicitRoi"), default=None
    )
    "An explicit acquisition ROI to use instead of the default.  The `explicitRoi` may be unset by\nassigning a null value, or ignored by skipping it altogether.  If not provided, the ROIs used\ndepend on the observation's calibration role."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the acquisition sequence."


class GmosNorthMosInput(BaseModel):
    """Edit or create GMOS North MOS advanced configuration"""

    grating: Optional[GmosNorthGrating] = None
    "The grating field must be either specified or skipped altogether.  It cannot be unset with a null value."
    filter_: Optional[GmosNorthFilter] = Field(alias=str("filter"), default=None)
    "The filter field may be unset by assigning a null value, or ignored by skipping it altogether"
    custom_mask: Optional["GmosCustomMaskInput"] = Field(
        alias=str("customMask"), default=None
    )
    "The custom mask through which the observation is taken.  Supply it complete or\nskip it altogether."
    central_wavelength: Optional["WavelengthInput"] = Field(
        alias=str("centralWavelength"), default=None
    )
    "The centralWavelength field must be either specified or skipped altogether.  It cannot be unset with a null value."
    acquisition_type: Optional[GmosMosAcquisitionType] = Field(
        alias=str("acquisitionType"), default=None
    )
    "Whether the acquisition image is taken with the mask in or out the light path.\nIf not specified on creation, defaults to MASK_IN.  It cannot be unset with a null value."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the science sequence.  If not specified, the exposure\ntime mode of the observation's science requirements are used."
    explicit_x_bin: Optional[GmosBinning] = Field(
        alias=str("explicitXBin"), default=None
    )
    "The explicitXBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_y_bin: Optional[GmosBinning] = Field(
        alias=str("explicitYBin"), default=None
    )
    "The explicitYBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_read_mode: Optional[GmosAmpReadMode] = Field(
        alias=str("explicitAmpReadMode"), default=None
    )
    "The explicitAmpReadMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_gain: Optional[GmosAmpGain] = Field(
        alias=str("explicitAmpGain"), default=None
    )
    "The explicitAmpGain field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_roi: Optional[GmosRoi] = Field(alias=str("explicitRoi"), default=None)
    "The explicitRoi field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_wavelength_dithers: Optional[list["WavelengthDitherInput"]] = Field(
        alias=str("explicitWavelengthDithers"), default=None
    )
    "The explicitWavelengthDithers field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_telescope_configs: Optional[list["TelescopeConfigInput"]] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "The explicitTelescopeConfigs field may be unset by assigning a null value, or ignored by skipping it altogether"
    nod_and_shuffle: Optional["GmosNodAndShuffleConfigInput"] = Field(
        alias=str("nodAndShuffle"), default=None
    )
    "The nod & shuffle option.  It is turned off by assigning a null value, or\nignored by skipping it altogether."
    acquisition: Optional["GmosNorthMosAcquisitionInput"] = None
    "Parameters that override acquisition defaults."


class GmosNorthMosAcquisitionInput(BaseModel):
    """Parameters that override MOS acquisition defaults.  MOS acquisition is always
    Full Frame, so (unlike long slit) there is no ROI to configure."""

    explicit_filter: Optional[GmosNorthFilter] = Field(
        alias=str("explicitFilter"), default=None
    )
    "An explicit acquisition filter to use instead of the default.  The `explicitFilter`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe filter that will be used for the acquisition sequence is the broadband filter closest to\nthe central wavelength."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the acquisition sequence.  MOS acquisition must be\nTime & Count; a signal-to-noise mode is rejected."


class GmosSouthMosInput(BaseModel):
    """Edit or create GMOS South MOS advanced configuration"""

    grating: Optional[GmosSouthGrating] = None
    "The grating field must be either specified or skipped altogether.  It cannot be unset with a null value."
    filter_: Optional[GmosSouthFilter] = Field(alias=str("filter"), default=None)
    "The filter field may be unset by assigning a null value, or ignored by skipping it altogether"
    custom_mask: Optional["GmosCustomMaskInput"] = Field(
        alias=str("customMask"), default=None
    )
    "The custom mask through which the observation is taken.  Supply it complete or\nskip it altogether."
    central_wavelength: Optional["WavelengthInput"] = Field(
        alias=str("centralWavelength"), default=None
    )
    "The centralWavelength field must be either specified or skipped altogether.  It cannot be unset with a null value."
    acquisition_type: Optional[GmosMosAcquisitionType] = Field(
        alias=str("acquisitionType"), default=None
    )
    "Whether the acquisition image is taken with the mask in or out the light path.\nIf not specified on creation, defaults to MASK_IN.  It cannot be unset with a null value."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the science sequence.  If not specified, the exposure\ntime mode of the observation's science requirements are used."
    explicit_x_bin: Optional[GmosBinning] = Field(
        alias=str("explicitXBin"), default=None
    )
    "The explicitXBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_y_bin: Optional[GmosBinning] = Field(
        alias=str("explicitYBin"), default=None
    )
    "The explicitYBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_read_mode: Optional[GmosAmpReadMode] = Field(
        alias=str("explicitAmpReadMode"), default=None
    )
    "The explicitAmpReadMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_gain: Optional[GmosAmpGain] = Field(
        alias=str("explicitAmpGain"), default=None
    )
    "The explicitAmpGain field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_roi: Optional[GmosRoi] = Field(alias=str("explicitRoi"), default=None)
    "The explicitRoi field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_wavelength_dithers: Optional[list["WavelengthDitherInput"]] = Field(
        alias=str("explicitWavelengthDithers"), default=None
    )
    "The explicitWavelengthDithers field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_telescope_configs: Optional[list["TelescopeConfigInput"]] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "The explicitTelescopeConfigs field may be unset by assigning a null value, or ignored by skipping it altogether"
    nod_and_shuffle: Optional["GmosNodAndShuffleConfigInput"] = Field(
        alias=str("nodAndShuffle"), default=None
    )
    "The nod & shuffle option.  It is turned off by assigning a null value, or\nignored by skipping it altogether."
    acquisition: Optional["GmosSouthMosAcquisitionInput"] = None
    "Parameters that override acquisition defaults."


class GmosSouthMosAcquisitionInput(BaseModel):
    """Parameters that override MOS acquisition defaults.  MOS acquisition is always
    Full Frame, so (unlike long slit) there is no ROI to configure."""

    explicit_filter: Optional[GmosSouthFilter] = Field(
        alias=str("explicitFilter"), default=None
    )
    "An explicit acquisition filter to use instead of the default.  The `explicitFilter`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe filter that will be used for the acquisition sequence is the broadband filter closest to\nthe central wavelength."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the acquisition sequence.  MOS acquisition must be\nTime & Count; a signal-to-noise mode is rejected."


class GmosSouthImagingFilterInput(BaseModel):
    """Defines the GMOS South filter to use along with its exposure time mode.  If the
    exposure time mode is not specified, it is taken from the observation's
    requirements."""

    filter_: GmosSouthFilter = Field(alias=str("filter"))
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )


class GmosSouthImagingInput(BaseModel):
    """Edit or create GMOS South Imaging advanced configuration"""

    variant: Optional["ImagingVariantInput"] = None
    filters: Optional[list["GmosSouthImagingFilterInput"]] = None
    "The filters field must be specified with at least one filter. It cannot be\nunset with a null value."
    explicit_bin: Optional[GmosBinning] = Field(alias=str("explicitBin"), default=None)
    "The explicitBin field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_read_mode: Optional[GmosAmpReadMode] = Field(
        alias=str("explicitAmpReadMode"), default=None
    )
    "The explicitAmpReadMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_amp_gain: Optional[GmosAmpGain] = Field(
        alias=str("explicitAmpGain"), default=None
    )
    "The explicitAmpGain field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_roi: Optional[GmosRoi] = Field(alias=str("explicitRoi"), default=None)
    "The explicitRoi field may be unset by assigning a null value, or ignored by skipping it altogether"


class CloneGroupInput(BaseModel):
    group_id: Any = Field(alias=str("groupId"))
    set_: Optional["GroupPropertiesInput"] = Field(alias=str("SET"), default=None)
    sequence: CloneSequenceMode = CloneSequenceMode.NONE
    "Which steps of each cloned observation's stored sequences to copy.  An\nobservation with nothing to copy generates its sequence as usual."


class HourAngleRangeInput(BaseModel):
    """Hour angle range creation parameters"""

    min_hours: Optional[Any] = Field(alias=str("minHours"), default=None)
    max_hours: Optional[Any] = Field(alias=str("maxHours"), default=None)


class LineFluxIntegratedInput(BaseModel):
    """A line flux value with integrated units"""

    value: Any
    units: LineFluxIntegratedUnits


class LineFluxSurfaceInput(BaseModel):
    """A line flux value with surface units"""

    value: Any
    units: LineFluxSurfaceUnits


class LinkUserInput(BaseModel):
    """Links a 'User' with a 'Program', filling in the 'user' field of the
    corresponding 'ProgramUser'."""

    program_user_id: Any = Field(alias=str("programUserId"))
    "The program user that will reference the user."
    user_id: Any = Field(alias=str("userId"))
    "The user to be linked."


class CreateUserInvitationInput(BaseModel):
    """Creates an invitation, if none exists for the indicated 'ProgramUser', and sets
    it to 'PENDING' status. If there is an outstanding invitation, it must be
    declined or revoked before a new one may be issued."""

    program_user_id: Any = Field(alias=str("programUserId"))
    "The associated program user."
    recipient_email: Any = Field(alias=str("recipientEmail"))
    "The recipient to whom the invitation should be sent."


class RedeemUserInvitationInput(BaseModel):
    key: Any
    accept: Optional[bool] = True
    "Pass false here to decline the invitation."


class RevokeUserInvitationInput(BaseModel):
    id: Any


class SetObservationWorkflowStateInput(BaseModel):
    observation_id: Any = Field(alias=str("observationId"))
    state: ObservationWorkflowState


class UserSuppliedEphemerisElement(BaseModel):
    """Input for an element in a user-supplied ephemeris. All values must be specified."""

    when: Optional[Any] = None
    coordinates: Optional["CoordinatesInput"] = None
    velocity: Optional["OffsetInput"] = None


class UserSuppliedEphemeris(BaseModel):
    """Input for a user-supplied ephemeris. Both sites must be specified (but may be empty)."""

    gn: list["UserSuppliedEphemerisElement"]
    gs: list["UserSuppliedEphemerisElement"]


class NonsiderealInput(BaseModel):
    """Nonsidereal target parameters.
    For the key, if specified, provide either (`keyType` and `des`) or `key`."""

    key_type: Optional[EphemerisKeyType] = Field(alias=str("keyType"), default=None)
    "The keyType field must be either specified or skipped altogether.  It cannot be unset with a null value."
    des: Optional[Any] = None
    "The des field must be either specified or skipped altogether.  It cannot be unset with a null value."
    key: Optional[Any] = None
    "The key field must be either specified or skipped altogether.  It cannot be unset with a null value."
    ephemeris: Optional["UserSuppliedEphemeris"] = None
    "Ephemeris must be specified if (and only if) the key type is USER_SUPPLIED."


class ConfigurationRequestProperties(BaseModel):
    """Configuration request properties."""

    status: Optional[ConfigurationRequestStatus] = None
    justification: Optional[Any] = None
    feedback: Optional[Any] = None
    "Staff feedback on the request.  May only be set by staff."


class SchedulingConstraintsInput(BaseModel):
    """Configuration that controls how and when the Scheduler may plan execution of an
    observation, including whether it can be split across multiple visits and any
    timing constraints."""

    too_activation: Optional[TooActivation] = Field(
        alias=str("tooActivation"), default=None
    )
    "Whether this observation is a Target of Opportunity, and how disruptive its\nexecution may be.  Declared, not derived: an observation is a Target of\nOpportunity exactly when this is above `NONE`, whatever its asterism holds.\n\nA new observation is born `NONE`.  `RAPID` and `INTERRUPTING` fix the\n`schedulingMode` at `UNINTERRUPTIBLE`: raising the activation sets it, and\nwhile the observation stays at either level a different mode is rejected.\nLowering the activation back to `NONE` leaves the mode alone.\n\nAn observation above its program's `tooActivationCeiling`, when the program\nhas one, cannot become ready, and one that is already ready may not be raised\nabove it.  In a proposal type that ordinarily has no Targets of Opportunity,\nanything above `NONE` is flagged with a warning until a ceiling is set."
    scheduling_mode: Optional[SchedulingMode] = Field(
        alias=str("schedulingMode"), default=None
    )
    "What the Scheduler may do to this observation.  Defaults to `UNCONSTRAINED`;\nskipping it altogether leaves the current value alone.  Fixed at\n`UNINTERRUPTIBLE` while `tooActivation` is `RAPID` or `INTERRUPTING`."
    timing_windows: Optional[list["TimingWindowInput"]] = Field(
        alias=str("timingWindows"), default=None
    )
    "One or more windows during which the observation is permitted to execute.\nDefaults to empty (unconstrained) if omitted. To modify existing windows,\nsupply the complete desired array — the new value replaces the previous one\nentirely. When this input is used to edit an observation, assigning a `null`\nvalue clears all existing timing windows."


class ObservationPropertiesInput(BaseModel):
    """Observation properties"""

    subtitle: Optional[Any] = None
    "Subtitle adds additional detail to the target-based observation title, and is both optional and nullable"
    science_band: Optional[ScienceBand] = Field(alias=str("scienceBand"), default=None)
    "The science band to assign to this observation.  Set to `null` to remove the\nscience band."
    pos_angle_constraint: Optional["PosAngleConstraintInput"] = Field(
        alias=str("posAngleConstraint"), default=None
    )
    "Position angle constraint, if any. Set to null to remove all position angle constraints"
    target_environment: Optional["TargetEnvironmentInput"] = Field(
        alias=str("targetEnvironment"), default=None
    )
    "The targetEnvironment defaults to empty if not specified on creation, and may be edited but not deleted"
    constraint_set: Optional["ConstraintSetInput"] = Field(
        alias=str("constraintSet"), default=None
    )
    "The constraintSet defaults to standard values if not specified on creation, and may be edited but not deleted"
    timing_windows: Optional[list["TimingWindowInput"]] = Field(
        alias=str("timingWindows"), default=None
    )
    "Deprecated in favor of the `schedulingConstraints` field — use that instead.\nIf both this field and `schedulingConstraints` are specified in the same\nmutation, the mutation will be rejected with a validation error.\n\nSpecifies one or more timing windows during which the observation may execute.\nDefaults to empty (unconstrained) if omitted. To modify, supply the complete\ndesired array — it replaces the previous value entirely."
    scheduling_constraints: Optional["SchedulingConstraintsInput"] = Field(
        alias=str("schedulingConstraints"), default=None
    )
    "Scheduling configuration for this observation, controlling visit splitting and\ntiming windows. If omitted, scheduling defaults apply (observation is\nsplittable, no timing windows). Set to `null` to reset any existing scheduling\nconfiguration to those defaults."
    attachments: Optional[list[Any]] = None
    "The attachments defaults to empty if not specified on creation, and may be edited by specifying a new whole array"
    science_requirements: Optional["ScienceRequirementsInput"] = Field(
        alias=str("scienceRequirements"), default=None
    )
    "The scienceRequirements defaults to spectroscopy if not specified on creation, and may be edited but not deleted"
    observing_mode: Optional["ObservingModeInput"] = Field(
        alias=str("observingMode"), default=None
    )
    "The observingMode describes the chosen observing mode and instrument, is optional and may be deleted"
    existence: Optional[Existence] = None
    "Whether the observation is considered deleted (defaults to PRESENT) but may be edited"
    group_id: Optional[Any] = Field(alias=str("groupId"), default=None)
    "Enclosing group, if any."
    group_index: Optional[Any] = Field(alias=str("groupIndex"), default=None)
    "Index in enclosing group or at the top level if ungrouped. If left unspecified on creation, observation will be added last in its enclosing group or at the top level. Cannot be set to null."
    observer_notes: Optional[Any] = Field(alias=str("observerNotes"), default=None)
    "Set the notes for  thhe observer"
    priority: Optional[ObservationPriority] = None
    "The PI's declared priority for this observation. Defaults to MEDIUM on\ncreation. Cannot be set to null."
    qa_state_override: Optional[ObservationQaState] = Field(
        alias=str("qaStateOverride"), default=None
    )
    "Staff only.  Overrides the observation's calculated QA state.  Set to `null`\nto remove the override and return to the calculated state."


class ObservationTimesInput(BaseModel):
    """Observation times properties"""

    observation_time: Optional[Any] = Field(alias=str("observationTime"), default=None)
    "Expected execution time used for time-dependent calculations such as average parallactic angle and guide star selection."
    observation_duration: Optional["TimeSpanInput"] = Field(
        alias=str("observationDuration"), default=None
    )
    "Expected observation duration used in conjunction with observationTime. If not set, remaining observation time is used."


class OffsetComponentInput(BaseModel):
    """Offset component (p or q) input parameters. Choose one angle units definition."""

    microarcseconds: Optional[Any] = None
    "Angle in µas"
    milliarcseconds: Optional[Any] = None
    "Angle in mas"
    arcseconds: Optional[Any] = None
    "Angle in arcsec"


class OffsetInput(BaseModel):
    """Offset input.  Define offset in p and q."""

    p: "OffsetComponentInput"
    "Offset in p"
    q: "OffsetComponentInput"
    "Offset in q"


class ImagingPatternInput(BaseModel):
    """The offset generators and segments of an imaging pattern.  A pattern needs at
    least one object segment."""

    generators: list["TelescopeConfigGeneratorInput"]
    "Offset generators, which the segments refer to by their position in this list."
    segments: list["ImagingSegmentInput"]


class ImagingSegmentInput(BaseModel):
    """A segment of an imaging pattern."""

    generator: Any
    "Position of the generator in the pattern's `generators` list, from 0."
    purpose: OffsetPurpose
    count: Optional[Any] = None
    "Number of positions taken each time the pattern repeats.  Omit it to take as\nmany positions as the object exposures need.  Only one segment may do so, it\nmust be an object segment, and every other segment must be a sky segment."
    guiding: Optional[GuideState] = None
    "Whether the positions are guided.  Defaults to guided for object and unguided\nfor sky positions.  May not be given for a generator of `ENUMERATED` type."


class TelescopeConfigGeneratorInput(BaseModel):
    """An offset generator is specified by defining one of the `enumerated`, `random`,
    `spiral`, `uniform` or `fixedGrid` options.  If none are defined, the generator
    type will be `NONE`."""

    enumerated: Optional["EnumeratedTelescopeConfigGeneratorInput"] = None
    random: Optional["RandomTelescopeConfigGeneratorInput"] = None
    spiral: Optional["SpiralTelescopeConfigGeneratorInput"] = None
    uniform: Optional["UniformTelescopeConfigGeneratorInput"] = None
    fixed_grid: Optional["FixedGridTelescopeConfigGeneratorInput"] = Field(
        alias=str("fixedGrid"), default=None
    )


class EnumeratedTelescopeConfigGeneratorInput(BaseModel):
    values: list["TelescopeConfigInput"]


class RandomTelescopeConfigGeneratorInput(BaseModel):
    size: "AngleInput"
    "Radius defining the circular area in which all offsets will be placed."
    center: Optional["OffsetInput"] = None
    "Center of the random pattern.  Defaults to (0, 0)."
    seed: Optional[Any] = None
    "Random generator seed, which will default to a random value if not specified."
    count: Optional[Any] = None
    "When set, this many positions are generated once and then repeat.  Otherwise\nevery position is new."


class SpiralTelescopeConfigGeneratorInput(BaseModel):
    size: "AngleInput"
    "Radius defining the circular area in which all offsets will be placed."
    center: Optional["OffsetInput"] = None
    "Center of the spiral pattern.  Defaults to (0, 0)."
    seed: Optional[Any] = None
    "Random generator seed, which will default to a random value if not specified."


class UnfreezeTimeAccountingInput(BaseModel):
    """Input parameters for unfreezing time accounting.  Select one of
    `observationId` or `observationReference` to unfreeze every visit of an
    observation, or `visitId` to unfreeze just that visit."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    visit_id: Optional[Any] = Field(alias=str("visitId"), default=None)


class UniformTelescopeConfigGeneratorInput(BaseModel):
    """Defines the region over which the pattern of offsets will be distributed.
    The number of points is determined by integration time calculator results."""

    corner_a: "OffsetInput" = Field(alias=str("cornerA"))
    corner_b: "OffsetInput" = Field(alias=str("cornerB"))


class FixedGridTelescopeConfigGeneratorInput(BaseModel):
    shape: FixedGridShape
    step_p: "AngleInput" = Field(alias=str("stepP"))
    "Grid spacing in p.  Must be positive."
    step_q: "AngleInput" = Field(alias=str("stepQ"))
    "Grid spacing in q.  Must be positive."
    center: Optional["OffsetInput"] = None
    "Center of the grid.  Defaults to (0, 0)."


class ParallaxInput(BaseModel):
    """Parallax, choose one of the available units"""

    microarcseconds: Optional[Any] = None
    milliarcseconds: Optional[Any] = None


class PartnerLinkInput(BaseModel):
    """Describes the user / partner association.  Only one of `linkType`,
    `geminiPartner`, or `exchangePartner` should be specified, but as long as they
    are consistent more than one may be supplied."""

    link_type: Optional[PartnerLinkType] = Field(alias=str("linkType"), default=None)
    "Describes the state of the association between a user and a partner. The\nlink type is assumed to be `HAS_GEMINI_PARTNER` if `geminiPartner` is\nspecified, or `HAS_EXCHANGE_PARTNER` if `exchangePartner` is specified.\nOtherwise, if both are `null`, the link type is required."
    gemini_partner: Optional[Partner] = Field(alias=str("geminiPartner"), default=None)
    "If the user should be associated with a particular Gemini partner, it is\nspecified here.  Set at most one of `geminiPartner` or `exchangePartner`, and\ndo not also set `linkType`."
    exchange_partner: Optional[ExchangePartner] = Field(
        alias=str("exchangePartner"), default=None
    )
    "If the user should be associated with a particular exchange partner\ncommunity, it is specified here.  Set at most one of `partner` or\n`exchangePartner`, and do not also set `linkType`."


class PartnerSplitInput(BaseModel):
    """Time request percentage that should be associated with a particular partner for
    Queue and Classical proposals."""

    partner: Partner
    percent: Any
    "Percentage of requested time that should be associated with the partner."
    lead_id: Optional[Any] = Field(alias=str("leadId"), default=None)
    "The partner lead, which must be an investigator affiliated with the partner\n(and must be the PI for the PI's own partner).  When omitted, the current\nlead is kept while still eligible.  When null, the current lead is discarded.\nEither way, a lead that needs no choice is assigned automatically: the PI for\nthe PI's own partner, and otherwise the only eligible investigator.  Ignored\nfor a partner without requested time."


class PosAngleConstraintInput(BaseModel):
    """Create or edit position angle constraint.  If not specified, then the
    position angle required to reach the best guide star option will be used."""

    mode: Optional[PosAngleConstraintMode] = None
    "The constraint mode field determines whether the angle field is respected\nor ignored."
    angle: Optional["AngleInput"] = None
    "The fixed position angle that is used when the mode is FIXED, ALLOW_FLIP or\nPARALLACTIC_OVERRIDE.  Set but ignored when UNBOUNDED or AVERAGE_PARALLACTIC."


class ProgramPropertiesInput(BaseModel):
    """Program properties"""

    name: Optional[Any] = None
    "The program name / title, which is both optional and nullable."
    description: Optional[Any] = None
    "The program description / abstract, which is both optional and nullable."
    goa: Optional["GoaPropertiesInput"] = None
    "Sets the GOA properties for this program.  If not specified on create,\ndefault values are used."
    existence: Optional[Existence] = None
    "Whether the program is considered deleted (defaults to PRESENT) but may be edited"
    explicit_status: Optional[ProgramStatus] = Field(
        alias=str("explicitStatus"), default=None
    )
    "Explicit program status, masking the status derived from the active period.\nSet to null to return to the derived status.  May be set or cleared only by\nthose with staff access or better."
    active_start: Optional[Any] = Field(alias=str("activeStart"), default=None)
    "Active period start date (inclusive) for this program.  The date is considered\nto be the local date at each observation site.  Observations may begin the\nevening of the indicated date at the site of the observation.\n\nThis property is avaliable only to those with staff access or better. Not\nnullable.  Limited to dates between 1900 and 2100 (exclusive)."
    active_end: Optional[Any] = Field(alias=str("activeEnd"), default=None)
    "Active period end date (exclusive) for this program.  The date is considered\nto be the local date at each observation site.  Observations may end the\nmorning of the indicated date at the site of the observation.\n\nThis property is avaliable only to those with staff access or better. Not\nnullable.  Limited to dates between 1900 and 2100 (exclusive)."
    dismissed_warnings: Optional[list[ObservationValidationCode]] = Field(
        alias=str("dismissedWarnings"), default=None
    )
    "List of validation codes to treat as 'dismissed' by the workflow computation. This\nfield can only be set by staff users."
    too_activation_ceiling: Optional[TooActivation] = Field(
        alias=str("tooActivationCeiling"), default=None
    )
    "The most disruptive Target of Opportunity activation the program's observations\nmay declare (see `Program.tooActivationCeiling`).  Set to null to lift the\nrestriction.  Lowering it withdraws any outstanding ToO trigger above the new\nceiling.  May be set or cleared only by those with staff access or better."


class ProgramNotePropertiesInput(BaseModel):
    """ProgramNote creation and edit properties."""

    title: Optional[Any] = None
    "The note title.  Required on creation."
    text: Optional[Any] = None
    "The note text, if any."
    is_private: Optional[bool] = Field(alias=str("isPrivate"), default=None)
    "Whether the note is only available to Gemini staff.  This property is\navailable only to Gemini staff and defaults to false."
    existence: Optional[Existence] = None
    "Whether the program is considered deleted (defaults to PRESENT)."


class ProgramUserPropertiesInput(BaseModel):
    """Editable properties that define a program / user connection."""

    partner_link: Optional["PartnerLinkInput"] = Field(
        alias=str("partnerLink"), default=None
    )
    "The user's partner."
    preferred_profile: Optional["UserProfileInput"] = Field(
        alias=str("preferredProfile"), default=None
    )
    "The preferred profile overrides any values that may be in the Orcid profile (user.profile)."
    educational_status: Optional[EducationalStatus] = Field(
        alias=str("educationalStatus"), default=None
    )
    "The user's educational status."
    thesis: Optional[bool] = None
    "Is a thesis included in the proposal."
    gender: Optional[Gender] = None
    "The user's reported gender."
    affiliation: Optional[Any] = None
    "Investigator affiliation."
    has_data_access: Optional[bool] = Field(alias=str("hasDataAccess"), default=None)
    "Whether the user has data access.  This property may be changed only by the\nPI (or staff).  If a COI attempts to change the data access flag, the entire\nupdate is ignored."
    classical_visitor: Optional[bool] = Field(
        alias=str("classicalVisitor"), default=None
    )
    "Whether this investigator will visit to carry out the observations.\nThis property is only meaningful for classical proposals."


class ProperMotionComponentInput(BaseModel):
    """Proper motion component, choose one of the available units"""

    microarcseconds_per_year: Optional[Any] = Field(
        alias=str("microarcsecondsPerYear"), default=None
    )
    milliarcseconds_per_year: Optional[Any] = Field(
        alias=str("milliarcsecondsPerYear"), default=None
    )


class ProperMotionInput(BaseModel):
    """Proper motion, choose one of the available units"""

    ra: "ProperMotionComponentInput"
    dec: "ProperMotionComponentInput"


class AeonMultiFacilityInput(BaseModel):
    """The AEON/Multi-facility aspects of a Gemini proposal."""

    required_instruments: Optional[list[Instrument]] = Field(
        alias=str("requiredInstruments"), default=None
    )
    "The instruments whose requested Gemini time is required for the\nmulti-facility project to be feasible.  Each instrument must be in use by an\nactive observation in the program.  Setting it replaces the whole list; null\n(or empty) clears it.  When editing, leave it out to keep the list as it\nstands."


class GeminiProposalTypeInput(BaseModel):
    """Properties associated with particular proposal types.  Exactly one of
    these should be set upon creation or editing."""

    classical: Optional["ClassicalInput"] = None
    demo_science: Optional["DemoScienceInput"] = Field(
        alias=str("demoScience"), default=None
    )
    directors_time: Optional["DirectorsTimeInput"] = Field(
        alias=str("directorsTime"), default=None
    )
    fast_turnaround: Optional["FastTurnaroundInput"] = Field(
        alias=str("fastTurnaround"), default=None
    )
    large_program: Optional["LargeProgramInput"] = Field(
        alias=str("largeProgram"), default=None
    )
    poor_weather: Optional["PoorWeatherInput"] = Field(
        alias=str("poorWeather"), default=None
    )
    queue: Optional["QueueInput"] = None
    system_verification: Optional["SystemVerificationInput"] = Field(
        alias=str("systemVerification"), default=None
    )


class KeckProposalTypeInput(BaseModel):
    """Properties for an exchange proposal requesting time at Keck."""

    min_percent_time: Optional[Any] = Field(alias=str("minPercentTime"), default=None)
    "The minimum percentage of time required to consider this proposal a success.\nIf not set, 100% is assumed."
    partner_splits: Optional[list["PartnerSplitInput"]] = Field(
        alias=str("partnerSplits"), default=None
    )
    "The partnerSplits field specifies how time is apportioned over partners. This\nwill default to empty but if specified, the partner percents must sum to 100.\nBy submission time, it must be specified."


class SubaruProposalTypeInput(BaseModel):
    """Properties for an exchange proposal requesting time at Subaru."""

    min_percent_time: Optional[Any] = Field(alias=str("minPercentTime"), default=None)
    "The minimum percentage of time required to consider this proposal a success.\nIf not set, 100% is assumed."
    partner_splits: Optional[list["PartnerSplitInput"]] = Field(
        alias=str("partnerSplits"), default=None
    )
    "The partnerSplits field specifies how time is apportioned over partners. This\nwill default to empty but if specified, the partner percents must sum to 100.\nBy submission time, it must be specified."


class ClassicalInput(BaseModel):
    min_percent_time: Optional[Any] = Field(alias=str("minPercentTime"), default=None)
    "The minimum percentage of time required to consider this proposal a success.\nIf not set, 100% is assumed."
    partner_splits: Optional[list["PartnerSplitInput"]] = Field(
        alias=str("partnerSplits"), default=None
    )
    "The partnerSplits field specifies how time is apportioned over partners. This\nwill default to empty but if specified, the partner percents must sum to 100.\nBy submission time, it must be specified.  Mutually exclusive with\n`exchangePartner`."
    exchange_partner: Optional[ExchangePartner] = Field(
        alias=str("exchangePartner"), default=None
    )
    "Set when the time request is on behalf of an exchange partner community (the\nPI is from Keck or Subaru); the entire request is associated with it and\n`partnerSplits` must be empty.  Mutually exclusive with `partnerSplits`."
    aeon_multi_facility: Optional["AeonMultiFacilityInput"] = Field(
        alias=str("aeonMultiFacility"), default=None
    )
    "The AEON/Multi-facility aspects of the proposal.  Supply the object to place\nthe proposal in the AEON/Multi-facility program, null to take it out (which\nalso clears the required instruments).  When editing, leave it out to keep\nthe proposal as it stands."
    jwst_synergy: Optional[bool] = Field(alias=str("jwstSynergy"), default=None)
    "Whether this proposal has JWST synergy."
    us_long_term: Optional[bool] = Field(alias=str("usLongTerm"), default=None)
    "Whether this is a US Long Term proposal."


class DemoScienceInput(BaseModel):
    min_percent_time: Optional[Any] = Field(alias=str("minPercentTime"), default=None)
    "The minimum percentage of time required to consider this proposal a success.\nIf not set, 100% is assumed."


class DirectorsTimeInput(BaseModel):
    min_percent_time: Optional[Any] = Field(alias=str("minPercentTime"), default=None)
    "The minimum percentage of time required to consider this proposal a success.\nIf not set, 100% is assumed."


class FastTurnaroundInput(BaseModel):
    min_percent_time: Optional[Any] = Field(alias=str("minPercentTime"), default=None)
    "The minimum percentage of time required to consider this proposal a success.\nIf not set, 100% is assumed."
    reviewer_id: Optional[Any] = Field(alias=str("reviewerId"), default=None)
    "The program user ID to be designated as the reviewer for this FT proposal.\nIf not specified, the PI will be the default reviewer."
    mentor_id: Optional[Any] = Field(alias=str("mentorId"), default=None)
    "The program user ID to be designated as the mentor for this FT proposal.\nIf not specified, no mentor will be assigned."


class LargeProgramInput(BaseModel):
    min_percent_time: Optional[Any] = Field(alias=str("minPercentTime"), default=None)
    "The minimum percentage of time required (first semester) to consider this\nproposal a success. If not set, 100% is assumed."
    min_percent_total_time: Optional[Any] = Field(
        alias=str("minPercentTotalTime"), default=None
    )
    "The minimum percentage of time required over the lifetime of the program to\nconsider this proposal a success.  If not set, 100% is assumed."
    total_time: Optional["TimeSpanInput"] = Field(alias=str("totalTime"), default=None)
    "The total time requested over the lifetime of the program.  If not set, zero\nhours are assumed."
    aeon_multi_facility: Optional["AeonMultiFacilityInput"] = Field(
        alias=str("aeonMultiFacility"), default=None
    )
    "The AEON/Multi-facility aspects of the proposal.  Supply the object to place\nthe proposal in the AEON/Multi-facility program, null to take it out (which\nalso clears the required instruments).  When editing, leave it out to keep\nthe proposal as it stands."
    jwst_synergy: Optional[bool] = Field(alias=str("jwstSynergy"), default=None)
    "Whether this proposal has JWST synergy."


class DeleteSequenceInput(BaseModel):
    """Input parameters for deleting a materialized sequence.
    Select one of `observationId` or `observationReference`."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )


class InsertSmartGcalInput(BaseModel):
    """Input parameters for inserting smart GCAL steps into a sequence.  Select one of
    `observationId` or `observationReference`."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    sequence_type: SequenceType = Field(
        alias=str("sequenceType"), default=SequenceType.SCIENCE
    )
    "The sequence into which the steps are inserted.  Defaults to SCIENCE."
    smart_gcal_types: list[SmartGcalType] = Field(alias=str("smartGcalTypes"))
    "The smart GCAL steps to insert, in order.  Each is replaced by the GCAL\nstep(s) that the smart GCAL lookup produces for the instrument configuration\nof the reference step (see `referenceStepId`).  A type may be repeated, in\nwhich case its GCAL step(s) are inserted once per occurrence (e.g.,\n`[ARC, ARC]` inserts the arc(s) twice).  From 1 to 10 types may be given,\nand it is an error if there is no smart GCAL mapping for any of them."
    reference_step_id: Optional[Any] = Field(alias=str("referenceStepId"), default=None)
    "The step whose instrument configuration the new steps are based upon, and\nwhose telescope offset they keep.  It may be any step of the sequence,\nexecuted or not.  When not specified, the most recently executed (or\nexecuting) step is used or, if nothing has been executed, the first step."
    after_step_id: Optional[Any] = Field(alias=str("afterStepId"), default=None)
    "The new steps are inserted immediately after this step.  If it has not\nstarted executing, they join its atom.  Otherwise it must be the most\nrecently executed (or executing) step, which is the same as not specifying\nit.\n\nWhen not specified, the new steps become the next steps to execute, placed\nafter the most recently executed (or executing) step."


class PoorWeatherInput(BaseModel):
    """Input for a poor weather proposal.  There are no fields to further specify a
    poor weather proposal but GraphQL requires at least one field.  Therefore this
    input includes a single optional 'ignore' field which need not be set."""

    ignore: Optional[Ignore] = None
    "This field is not intended to be used (and may be left unset), but is required\nby the GraphQL specification."


class QueueInput(BaseModel):
    min_percent_time: Optional[Any] = Field(alias=str("minPercentTime"), default=None)
    "The minimum percentage of time required to consider this proposal a success.\nIf not set, 100% is assumed."
    partner_splits: Optional[list["PartnerSplitInput"]] = Field(
        alias=str("partnerSplits"), default=None
    )
    "The partnerSplits field specifies how time is apportioned over partners. This\nwill default to empty but if specified, the partner percents must sum to 100.\nBy submission time, it must be specified.  Mutually exclusive with\n`exchangePartner`."
    exchange_partner: Optional[ExchangePartner] = Field(
        alias=str("exchangePartner"), default=None
    )
    "Set when the time request is on behalf of an exchange partner community (the\nPI is from Keck or Subaru); the entire request is associated with it and\n`partnerSplits` must be empty.  Mutually exclusive with `partnerSplits`."
    consider_for_band_3: Optional[ConsiderForBand3] = Field(
        alias=str("considerForBand3"), default=None
    )
    "Whether this proposal should be considered for Band 3. Defaults to CONSIDER\non creation; must be CONSIDER or DO_NOT_CONSIDER before the proposal can\nbe submitted."
    aeon_multi_facility: Optional["AeonMultiFacilityInput"] = Field(
        alias=str("aeonMultiFacility"), default=None
    )
    "The AEON/Multi-facility aspects of the proposal.  Supply the object to place\nthe proposal in the AEON/Multi-facility program, null to take it out (which\nalso clears the required instruments).  When editing, leave it out to keep\nthe proposal as it stands."
    jwst_synergy: Optional[bool] = Field(alias=str("jwstSynergy"), default=None)
    "Whether this proposal has JWST synergy."
    us_long_term: Optional[bool] = Field(alias=str("usLongTerm"), default=None)
    "Whether this is a US Long Term proposal."


class SystemVerificationInput(BaseModel):
    min_percent_time: Optional[Any] = Field(alias=str("minPercentTime"), default=None)
    "The minimum percentage of time required to consider this proposal a success.\nIf not set, 100% is assumed."


class ProposalPropertiesInput(BaseModel):
    """Program proposal"""

    category: Optional[TacCategory] = None
    "The category field may be unset by assigning a null value, or ignored by skipping it altogether"
    call_id: Optional[Any] = Field(alias=str("callId"), default=None)
    "Sets the associated Call for Proposals. This is optional upon creation, but\nmust be set for a successful submission.  Also, the Call for Proposals type\nmust agree with the proposal type (see 'type' below).  For example a Queue\nproposal must be submitted to a Regular Semester Call and a Demo Science\nproposal must be submitted to a Demo Science Call, etc."
    explicit_time_request: Optional["TimeSpanInput"] = Field(
        alias=str("explicitTimeRequest"), default=None
    )
    "The observing time this proposal requests.  Optional: when unspecified the\nrequest is the sum of the time estimates of the program's observations (see\n'timeRequest' on the proposal itself).  Set it when that sum does not describe\nthe real ask -- most obviously for a Target of Opportunity proposal, whose\nobservations cannot all be written down before the targets are known.  May be\nunset by assigning a null value, which returns it to the derived sum."
    gemini: Optional["GeminiProposalTypeInput"] = None
    "Specifies the properties that depend on the Gemini call type. If none of\n'gemini', 'keck' or 'subaru' is set on creation, a regular semester queue\nproposal is assumed.  The selected call properties must match the call (see\n'callId' above) or a submission attempt will fail with an error. Call\nproperties can be edited, but when switching the call type itself, all\nproperties required for that type must be included.  Mutually exclusive with\n'keck' and 'subaru'."
    keck: Optional["KeckProposalTypeInput"] = None
    "Specifies the properties of an exchange proposal requesting time at Keck.\nMutually exclusive with 'gemini' and 'subaru'."
    subaru: Optional["SubaruProposalTypeInput"] = None
    "Specifies the properties of an exchange proposal requesting time at Subaru.\nMutually exclusive with 'gemini' and 'keck'."


class RadialVelocityInput(BaseModel):
    """Radial velocity, choose one of the available units"""

    centimeters_per_second: Optional[Any] = Field(
        alias=str("centimetersPerSecond"), default=None
    )
    meters_per_second: Optional[Any] = Field(alias=str("metersPerSecond"), default=None)
    kilometers_per_second: Optional[Any] = Field(
        alias=str("kilometersPerSecond"), default=None
    )


class RecordDatasetInput(BaseModel):
    """Dataset creation parameters."""

    step_id: Any = Field(alias=str("stepId"))
    "Corresponding Step id."
    visit_id: Any = Field(alias=str("visitId"))
    "Visit associated with the dataset."
    filename: Any
    "Dataset filename."
    qa_state: Optional[DatasetQaState] = Field(alias=str("qaState"), default=None)
    "Dataset QA State."
    comment: Optional[Any] = None
    "Dataset comment."
    idempotency_key: Optional[Any] = Field(alias=str("idempotencyKey"), default=None)
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe dataset is created and is used to enable problem-free retry in the case of\nfailure."


class RecordVisitInput(BaseModel):
    """Input parameters for creating a new visit."""

    observation_id: Any = Field(alias=str("observationId"))
    client_time: Optional[Any] = Field(alias=str("clientTime"), default=None)
    "Time the visit was created, if the client wishes to supply it.  When omitted,\nthe time the visit is recorded by the ODB is used instead.  A supplied time\noutside the acceptable range is rejected."
    idempotency_key: Optional[Any] = Field(alias=str("idempotencyKey"), default=None)
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe visit is created and is used to enable problem-free retry in the case of\nfailure."


class RefreshArchiveDuplicationInput(BaseModel):
    """Input parameters for re-running the Archive Duplication Search.  Select one of
    `observationId` or `observationReference`."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )


class ResetAcquisitionInput(BaseModel):
    """Input parameters for resetting the acquisition sequence so that it executes
    from the initial step, regardless of which steps may have previously been
    executed.  Select one of `observationId` or `observationReference`."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    regenerate: Optional[bool] = False
    "Regenerate the acquisition from the observing mode even if it was customized\nvia `replace*Sequence`, clearing the customization."
    abandon_ongoing_step: Optional[bool] = Field(
        alias=str("abandonOngoingStep"), default=False
    )
    "Reset even while an acquisition step is executing.  The executing step is\nthen marked abandoned, although Observe keeps running it.  Defaults to false,\nin which case the mutation fails while an acquisition step is executing."


class RightAscensionInput(BaseModel):
    """Right Ascension, choose one of the available units"""

    microseconds: Optional[Any] = None
    degrees: Optional[Any] = None
    hours: Optional[Any] = None
    hms: Optional[Any] = None


class ObservingModeInput(BaseModel):
    """Edit or create an observation's observing mode"""

    daytime_calibration: Optional["DaytimeCalibrationInput"] = Field(
        alias=str("daytimeCalibration"), default=None
    )
    "Daytime calibration mode (staff only). It cannot be unset with a null value."
    exchange: Optional["ExchangeInput"] = None
    "An exchange instrument mode (Keck/Subaru). It cannot be unset with a null value."
    flamingos_2_imaging: Optional["Flamingos2ImagingInput"] = Field(
        alias=str("flamingos2Imaging"), default=None
    )
    "The flamingos2Imaging field must be either specified or skipped altogether.  It cannot be unset with a null value."
    flamingos_2_long_slit: Optional["Flamingos2LongSlitInput"] = Field(
        alias=str("flamingos2LongSlit"), default=None
    )
    "The flamingos2LongSlit field must be either specified or skipped altogether.  It cannot be unset with a null value."
    flamingos_2_mos: Optional["Flamingos2MosInput"] = Field(
        alias=str("flamingos2Mos"), default=None
    )
    "The flamingos2Mos field must be either specified or skipped altogether.  It cannot be unset with a null value."
    ghost_ifu: Optional["GhostIfuInput"] = Field(alias=str("ghostIfu"), default=None)
    "The ghostIfu field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gmos_north_ifu: Optional["GmosNorthIfuInput"] = Field(
        alias=str("gmosNorthIfu"), default=None
    )
    "GMOS North IFU"
    gmos_north_imaging: Optional["GmosNorthImagingInput"] = Field(
        alias=str("gmosNorthImaging"), default=None
    )
    "The gmosNorthImaging field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gmos_north_long_slit: Optional["GmosNorthLongSlitInput"] = Field(
        alias=str("gmosNorthLongSlit"), default=None
    )
    "The gmosNorthLongSlit field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gmos_north_mos: Optional["GmosNorthMosInput"] = Field(
        alias=str("gmosNorthMos"), default=None
    )
    "The gmosNorthMos field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gmos_south_ifu: Optional["GmosSouthIfuInput"] = Field(
        alias=str("gmosSouthIfu"), default=None
    )
    "GMOS South IFU"
    gmos_south_imaging: Optional["GmosSouthImagingInput"] = Field(
        alias=str("gmosSouthImaging"), default=None
    )
    "The gmosSouthImaging field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gmos_south_long_slit: Optional["GmosSouthLongSlitInput"] = Field(
        alias=str("gmosSouthLongSlit"), default=None
    )
    "The gmosSouthLongSlit field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gmos_south_mos: Optional["GmosSouthMosInput"] = Field(
        alias=str("gmosSouthMos"), default=None
    )
    "The gmosSouthMos field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gnirs_ifu: Optional["GnirsIfuInput"] = Field(alias=str("gnirsIfu"), default=None)
    "The gnirsIfu field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gnirs_imaging: Optional["GnirsImagingInput"] = Field(
        alias=str("gnirsImaging"), default=None
    )
    "The gnirsImaging field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gnirs_long_slit: Optional["GnirsLongSlitInput"] = Field(
        alias=str("gnirsLongSlit"), default=None
    )
    "The gnirsLongSlit field must be either specified or skipped altogether.  It cannot be unset with a null value."
    gnirs_spectroscopy: Optional["GnirsSpectroscopyInput"] = Field(
        alias=str("gnirsSpectroscopy"), default=None
    )
    "The gnirsSpectroscopy field must be either specified or skipped altogether.  It cannot be unset with a null value."
    igrins_2_long_slit: Optional["Igrins2LongSlitInput"] = Field(
        alias=str("igrins2LongSlit"), default=None
    )
    "The igrins2LongSlit field must be either specified or skipped altogether.  It cannot be unset with a null value."
    scorpio_imaging: Optional["ScorpioImagingInput"] = Field(
        alias=str("scorpioImaging"), default=None
    )
    "The scorpioImaging field must be either specified or skipped altogether.  It cannot be unset with a null value."
    scorpio_long_slit: Optional["ScorpioLongSlitInput"] = Field(
        alias=str("scorpioLongSlit"), default=None
    )
    "The scorpioLongSlit field must be either specified or skipped altogether.  It cannot be unset with a null value."
    visitor: Optional["VisitorInput"] = None
    "A visiting instrument mode. It cannot be unset with a null value."


class VisitorInput(BaseModel):
    mode: Optional[VisitorObservingModeType] = None
    central_wavelength: Optional["WavelengthInput"] = Field(
        alias=str("centralWavelength"), default=None
    )
    ags_diameter: Optional["AngleInput"] = Field(alias=str("agsDiameter"), default=None)
    "AGS field of view, understood as the diameter of a circular area."
    science_fov_diameter: Optional["AngleInput"] = Field(
        alias=str("scienceFovDiameter"), default=None
    )
    "Science field of view, understood as the diameter of a circular area."
    name: Optional[Any] = None
    "Optional descriptive name for this visitor mode selection."
    total_request_time: Optional["TimeSpanInput"] = Field(
        alias=str("totalRequestTime"), default=None
    )
    "Optional total requested observing time."


class DaytimeCalibrationInput(BaseModel):
    """Daytime calibration mode input.  Staff only."""

    instrument: Optional[Instrument] = None
    "Instrument of the calibration: FLAMINGOS2, GHOST, GMOS_NORTH, GMOS_SOUTH,\nGNIRS or IGRINS2.  Required on creation; on an edit it may be omitted to\nkeep the current instrument, but never set to null."
    calibration_sets: Optional[list["CalibrationSetInput"]] = Field(
        alias=str("calibrationSets"), default=None
    )
    "Calibration sets, in order.  On an edit the whole list is replaced; omit it\nto keep the existing rows.  Rows are rejected once the sequence has been\nmaterialized (first visit or a hand edit)."
    ghost: Optional["DaytimeCalibrationGhostInput"] = None
    "GHOST settings.  Only allowed when the instrument is GHOST."
    gnirs: Optional["DaytimeCalibrationGnirsInput"] = None
    "GNIRS settings.  Only allowed when the instrument is GNIRS."


class DaytimeCalibrationGnirsInput(BaseModel):
    """GNIRS settings of a daytime calibration."""

    well_depth: Optional[GnirsWellDepth] = Field(alias=str("wellDepth"), default=None)
    "Well depth, SHALLOW when never set.  Omit it to keep the current value; it\nmay not be null.  It is frozen once the sequence has been materialized\n(first visit or a hand edit), and once the sequence has atoms every edit of\nthe mode is rejected, even one that changes nothing."


class DaytimeCalibrationGhostInput(BaseModel):
    """GHOST settings of a daytime calibration."""

    resolution_mode: Optional[GhostResolutionMode] = Field(
        alias=str("resolutionMode"), default=None
    )
    "Resolution mode, STANDARD when never set.  Omit it to keep the current\nvalue; it may not be null.  It is frozen once the sequence has been\nmaterialized (first visit or a hand edit), and once the sequence has atoms\nevery edit of the mode is rejected, even one that changes nothing."


class CalibrationSetInput(BaseModel):
    """Calibration set input.  Exactly one instrument setup must be given and it must
    match the mode's instrument."""

    kind: CalibrationSetType
    explicit_count: Optional[Any] = Field(alias=str("explicitCount"), default=None)
    "Exposures taken with this setup, at most 1000.  Required for a manual kind,\nrejected for a smart kind, whose count comes from the Smart GCAL lookup."
    gcal: Optional["CalibrationSetGcalInput"] = None
    "GCAL lamp configuration, required for FLAT and ARC, rejected otherwise."
    gmos_north: Optional["GmosNorthDynamicInput"] = Field(
        alias=str("gmosNorth"), default=None
    )
    gmos_south: Optional["GmosSouthDynamicInput"] = Field(
        alias=str("gmosSouth"), default=None
    )
    flamingos_2: Optional["Flamingos2DynamicInput"] = Field(
        alias=str("flamingos2"), default=None
    )
    igrins_2: Optional["Igrins2DynamicInput"] = Field(
        alias=str("igrins2"), default=None
    )
    gnirs: Optional["GnirsDynamicInput"] = None
    ghost: Optional["GhostDynamicInput"] = None


class CalibrationSetGcalInput(BaseModel):
    """GCAL configuration input for a flat or arc calibration set.  Give either a
    continuum lamp or one or more arc lamps.  The diffuser defaults per instrument
    (VISIBLE for GMOS, IR for the infrared instruments) when omitted."""

    continuum: Optional[GcalContinuum] = None
    arcs: Optional[list[GcalArc]] = None
    filter_: GcalFilter = Field(alias=str("filter"))
    diffuser: Optional[GcalDiffuser] = None
    shutter: GcalShutter


class ExchangeInput(BaseModel):
    keck_instrument: Optional[KeckInstrument] = Field(
        alias=str("keckInstrument"), default=None
    )
    "Keck instrument. Required (and only allowed) when mode is EXCHANGE_KECK."
    subaru_instrument: Optional[SubaruInstrument] = Field(
        alias=str("subaruInstrument"), default=None
    )
    "Subaru instrument. Required (and only allowed) when mode is EXCHANGE_SUBARU."
    total_request_time: Optional["TimeSpanInput"] = Field(
        alias=str("totalRequestTime"), default=None
    )
    "Total requested observing time."


class ScienceRequirementsInput(BaseModel):
    """Edit science requirements"""

    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "ExposureTimeMode, which may be unset by assigning a null value, or ignored by\nskipping it altogether."
    spectroscopy: Optional["SpectroscopyScienceRequirementsInput"] = None
    "The spectroscopy field must be either specified or skipped altogether.  It cannot be unset with a null value."
    imaging: Optional["ImagingScienceRequirementsInput"] = None
    "The imaging field must be either specified or skipped altogether.  It cannot be unset with a null value."


class SetAllocationsInput(BaseModel):
    """Describes the program allocations.  Each partner and band combination should
    appear at most once in the 'allocations' array. One of programId,
    programReference or proposalReference is required. (If two or more are provided,
    they must refer to the same program.)"""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    allocations: list["AllocationInput"]


class SetTacFeedbackInput(BaseModel):
    """Sets or updates the TAC feedback of a single time accounting category for a
    program, subject to the rules described on the `setTacFeedback` mutation. One of
    programId, programReference or proposalReference is required. (If two or more are provided, they must refer to the same program.)"""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    tac_feedback: "TacFeedbackInput" = Field(alias=str("tacFeedback"))


class GuideTargetSelectionInput(BaseModel):
    """The guide target to select for an observation. Exactly one of the fields must
    be set."""

    catalog_name: Optional[Any] = Field(alias=str("catalogName"), default=None)
    'The catalog name of the guide star, for example "Gaia DR3 123". The name\ncarries the catalog and its release. Gaia DR3 is the only catalog accepted for\nnow: the name must satisfy the regular expression "^Gaia DR3 (-?\\d+)$".'
    observation_target: Optional["ObservationGuideTargetSelectionInput"] = Field(
        alias=str("observationTarget"), default=None
    )
    "Guide on one of the observation's own targets. Today these are its science\ntargets, sidereal or non-sidereal, usable behind Altair, where the AOWFS\nguides on axis."


class ObservationGuideTargetSelectionInput(BaseModel):
    """The observation target an observation should guide on."""

    target_id: Optional[Any] = Field(alias=str("targetId"), default=None)
    "The id of the target. Omit it when the observation has a single science\ntarget: without an id the selection is an error when the guide star is\nresolved if the observation has more than one science target. An id that is\nnot one of the observation's science targets makes the selection unusable."


class SetGuideTargetInput(BaseModel):
    """Input parameters for selecting the guide target of an observation.
    Identify the observation by specifying either its id or reference.  If both are
    specified, they must refer to the same observation.  If neither is specified,
    an error will be returned."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    guide_target: Optional["GuideTargetSelectionInput"] = Field(
        alias=str("guideTarget"), default=None
    )
    "The guide target to select. Omit or set to null to delete the selection and\nreturn to automatic guide target selection."


class SetProgramReferenceInput(BaseModel):
    """Input for setting the program reference.  Identify the program to update with one
    of `programId`, `proposalReference` or `programReference`.  If more than one of
    these is specified, all must match.  Use `SET` to specify the new program
    reference properties."""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    set_: "ProgramReferencePropertiesInput" = Field(alias=str("SET"))


class ProgramReferencePropertiesInput(BaseModel):
    """Properties for the chosen program reference type.  Supply the value for exactly
    one of the inputs."""

    calibration: Optional["ProgramReferencePropertiesCalibrationInput"] = None
    commissioning: Optional["ProgramReferencePropertiesCommissioningInput"] = None
    engineering: Optional["ProgramReferencePropertiesEngineeringInput"] = None
    example: Optional["ProgramReferencePropertiesExampleInput"] = None
    keck: Optional["ProgramReferencePropertiesKeckInput"] = None
    library: Optional["ProgramReferencePropertiesLibraryInput"] = None
    monitoring: Optional["ProgramReferencePropertiesMonitoringInput"] = None
    science: Optional["ProgramReferencePropertiesScienceInput"] = None
    subaru: Optional["ProgramReferencePropertiesSubaruInput"] = None
    system: Optional["ProgramReferencePropertiesSystemInput"] = None


class SetProgramResourceLimitInput(BaseModel):
    """Input to `setProgramResourceLimit`."""

    program_id: Any = Field(alias=str("programId"))
    "The program whose resource limit should be set."
    limit: Any
    "The new maximum combined number of associated resources."


class ProgramReferencePropertiesCalibrationInput(BaseModel):
    """Inputs required when updating or switching to a calibration program."""

    semester: Any
    instrument: Instrument


class ProgramReferencePropertiesCommissioningInput(BaseModel):
    """Inputs required when updating or switching to a commissioning program."""

    semester: Any
    instrument: Instrument


class ProgramReferencePropertiesEngineeringInput(BaseModel):
    """Inputs required when updating or switching to an engineering program."""

    semester: Any
    instrument: Instrument


class ProgramReferencePropertiesExampleInput(BaseModel):
    """Inputs required when updating or switching to an example program."""

    instrument: Instrument


class ProgramReferencePropertiesLibraryInput(BaseModel):
    """Inputs required when updating or switching to a library program."""

    instrument: Instrument
    description: Any


class ProgramReferencePropertiesMonitoringInput(BaseModel):
    """Inputs required when updating or switching to a monitoring program."""

    semester: Any
    instrument: Instrument


class ProgramReferencePropertiesKeckInput(BaseModel):
    """Inputs required when updating or switching to a Keck time-exchange program."""

    semester: Any


class ProgramReferencePropertiesScienceInput(BaseModel):
    """Inputs required when updating or switching to a science program."""

    semester: Any
    science_subtype: ScienceSubtype = Field(alias=str("scienceSubtype"))


class ProgramReferencePropertiesSubaruInput(BaseModel):
    """Inputs required when updating or switching to a Subaru time-exchange program."""

    semester: Any
    subaru_type: SubaruCallForProposalsType = Field(alias=str("subaruType"))


class ProgramReferencePropertiesSystemInput(BaseModel):
    """Inputs required when updating or switching to a system program."""

    description: Any


class SetProposalStatusInput(BaseModel):
    """Input for setting the proposal status.  Identify the program to update with one
    of `programId`, `proposalReference` or `programReference`.  If more than one of
    these is specified, all must match."""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    status: ProposalStatus


class RegenerateProposalSummariesInput(BaseModel):
    """Input for the `regenerateProposalSummaries` mutation."""

    program_id: Any = Field(alias=str("programId"))


class SiderealInput(BaseModel):
    """Sidereal target edit parameters"""

    ra: Optional["RightAscensionInput"] = None
    "The ra field must be either specified or skipped altogether.  It cannot be unset with a null value."
    dec: Optional["DeclinationInput"] = None
    "The dec field must be either specified or skipped altogether.  It cannot be unset with a null value."
    epoch: Optional[Any] = None
    "The epoch field must be either specified or skipped altogether.  It cannot be unset with a null value."
    proper_motion: Optional["ProperMotionInput"] = Field(
        alias=str("properMotion"), default=None
    )
    "The properMotion field may be unset by assigning a null value, or ignored by skipping it altogether"
    radial_velocity: Optional["RadialVelocityInput"] = Field(
        alias=str("radialVelocity"), default=None
    )
    "The radialVelocity field may be unset by assigning a null value, or ignored by skipping it altogether"
    parallax: Optional["ParallaxInput"] = None
    "The parallax field may be unset by assigning a null value, or ignored by skipping it altogether"
    catalog_info: Optional["CatalogInfoInput"] = Field(
        alias=str("catalogInfo"), default=None
    )
    "The catalogInfo field may be unset by assigning a null value, or ignored by skipping it altogether"


class OpportunityInput(BaseModel):
    region: Optional["RegionInput"] = None
    "The patch of sky this Target of Opportunity is approved for.  Optional in both\ncreation and editing, but meaning different things: omitting it when creating\napproves the whole sky, while omitting it when editing leaves the existing\nregion alone.\n\nIt may not be set to null.  Every opportunity target has a region, so there is\nnothing for null to mean."


class RegionInput(BaseModel):
    """A quasirectangular patch of sky, given as an arc in right ascension and an arc in
    declination.  Neither arc may be set to null.  On creation an omitted arc is the
    full circle, so a region that names neither is the whole sky; when editing, an
    omitted arc is left as it is."""

    right_ascension_arc: Optional["RightAscensionArcInput"] = Field(
        alias=str("rightAscensionArc"), default=None
    )
    declination_arc: Optional["DeclinationArcInput"] = Field(
        alias=str("declinationArc"), default=None
    )


class RightAscensionArcInput(BaseModel):
    type_: ArcType = Field(alias=str("type"))
    start: Optional["RightAscensionInput"] = None
    end: Optional["RightAscensionInput"] = None


class DeclinationArcInput(BaseModel):
    type_: ArcType = Field(alias=str("type"))
    start: Optional["DeclinationInput"] = None
    end: Optional["DeclinationInput"] = None


class SignalToNoiseExposureTimeModeInput(BaseModel):
    """Signal-to-noise mode parameters"""

    value: Any
    "s/n value"
    at: "WavelengthInput"
    "Corresponding wavelength."


class SourceProfileInput(BaseModel):
    """Create or edit a source profile.  Exactly one of "point", "uniform" or "gaussian" is required."""

    point: Optional["SpectralDefinitionIntegratedInput"] = None
    uniform: Optional["SpectralDefinitionSurfaceInput"] = None
    gaussian: Optional["GaussianInput"] = None


class SpectralDefinitionIntegratedInput(BaseModel):
    '''Spectral definition input with integrated units.  Specify exactly one of "bandNormalized" or "emissionLines"'''

    band_normalized: Optional["BandNormalizedIntegratedInput"] = Field(
        alias=str("bandNormalized"), default=None
    )
    emission_lines: Optional["EmissionLinesIntegratedInput"] = Field(
        alias=str("emissionLines"), default=None
    )


class SpectralDefinitionSurfaceInput(BaseModel):
    '''Spectral definition input with surface units.  Specify exactly one of "bandNormalized" or "emissionLines"'''

    band_normalized: Optional["BandNormalizedSurfaceInput"] = Field(
        alias=str("bandNormalized"), default=None
    )
    emission_lines: Optional["EmissionLinesSurfaceInput"] = Field(
        alias=str("emissionLines"), default=None
    )


class SpectroscopyScienceRequirementsInput(BaseModel):
    """Edit or create spectroscopy science requirements"""

    wavelength: Optional["WavelengthInput"] = None
    "The wavelength field may be unset by assigning a null value, or ignored by skipping it altogether"
    resolution: Optional[Any] = None
    "The resolution field may be unset by assigning a null value, or ignored by skipping it altogether"
    wavelength_coverage: Optional["WavelengthInput"] = Field(
        alias=str("wavelengthCoverage"), default=None
    )
    "The wavelengthCoverage field may be unset by assigning a null value, or ignored by skipping it altogether"
    focal_plane: Optional[FocalPlane] = Field(alias=str("focalPlane"), default=None)
    "The focalPlane field may be unset by assigning a null value, or ignored by skipping it altogether"
    focal_plane_angle: Optional["AngleInput"] = Field(
        alias=str("focalPlaneAngle"), default=None
    )
    "The focalPlaneAngle field may be unset by assigning a null value, or ignored by skipping it altogether"
    capability: Optional[SpectroscopyCapability] = None
    "The capabilities field may be unset by assigning a null value, or ignored by skipping it altogether"


class StepConfigInput(BaseModel):
    """Step configuration.  Choose exactly one step type."""

    bias: Optional[bool] = None
    "Bias step creation option"
    dark: Optional[bool] = None
    "Dark step creation option"
    gcal: Optional["StepConfigGcalInput"] = None
    "GCAL step creation option"
    science: Optional[bool] = None
    "Science step creation option"
    smart_gcal: Optional["StepConfigSmartGcalInput"] = Field(
        alias=str("smartGcal"), default=None
    )
    "Smart gcal creation option"


class StepConfigGcalInput(BaseModel):
    """GCAL configuration creation input.  Specify either one or more arcs or else
    one continuum."""

    arcs: Optional[list[GcalArc]] = None
    continuum: Optional[GcalContinuum] = None
    diffuser: GcalDiffuser
    filter_: GcalFilter = Field(alias=str("filter"))
    shutter: GcalShutter


class StepConfigSmartGcalInput(BaseModel):
    """SmartGcal step creation input"""

    smart_gcal_type: SmartGcalType = Field(alias=str("smartGcalType"))
    "Smart Gcal type"


class ObscalcUpdateInput(BaseModel):
    """Input to the obscalcUpdate subscription.  Specify programId and/or observation
    id to filter events to that program and/or observation.  Specify the old and
    new states to limit events to only those transitions."""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    old_calculation_state: Optional["WhereOptionEqCalculationState"] = Field(
        alias=str("oldCalculationState"), default=None
    )
    old_state: Optional["WhereOptionEqCalculationState"] = Field(
        alias=str("oldState"), default=None
    )
    new_calculation_state: Optional["WhereOptionEqCalculationState"] = Field(
        alias=str("newCalculationState"), default=None
    )
    new_state: Optional["WhereOptionEqCalculationState"] = Field(
        alias=str("newState"), default=None
    )
    executable_only: Optional[bool] = Field(alias=str("executableOnly"), default=False)
    "When set to `true`, events will be limited to those that impact executable\nobservations only.  Changes to observations that are not yet `READY` or\n`ONGOING`, or which have already completed, will not trigger events."


class WhereOrderCalculationState(BaseModel):
    eq: Optional[CalculationState] = Field(alias=str("EQ"), default=None)
    "Matches if the calculation state is exactly the supplied value."
    neq: Optional[CalculationState] = Field(alias=str("NEQ"), default=None)
    "Matches if the calculation state is not the supplied value."
    in_: Optional[list[CalculationState]] = Field(alias=str("IN"), default=None)
    "Matches if the calculation state is any of the supplied options."
    nin: Optional[list[CalculationState]] = Field(alias=str("NIN"), default=None)
    "Matches if the calculation state is none of the supplied values."
    gt: Optional[CalculationState] = Field(alias=str("GT"), default=None)
    "Matches if the calculation state is ordered after (>) the supplied value."
    lt: Optional[CalculationState] = Field(alias=str("LT"), default=None)
    "Matches if the calculation state is ordered before (<) the supplied value."
    gte: Optional[CalculationState] = Field(alias=str("GTE"), default=None)
    "Matches if the calculation state is ordered after or equal (>=) the supplied value."
    lte: Optional[CalculationState] = Field(alias=str("LTE"), default=None)
    "Matches if the calculation state is ordered before or equal (<=) the supplied value."


class WhereOptionEqCalculationState(BaseModel):
    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the CalculationState is not defined. When `false` matches\nif the CalculationState is defined."
    eq: Optional[CalculationState] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[CalculationState] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[CalculationState]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[CalculationState]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class ExecutionEventAddedInput(BaseModel):
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    visit_id: Optional[Any] = Field(alias=str("visitId"), default=None)
    event_type: Optional["WhereEqExecutionEventType"] = Field(
        alias=str("eventType"), default=None
    )


class TargetEditInput(BaseModel):
    target_id: Optional[Any] = Field(alias=str("targetId"), default=None)
    "Target ID"
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    "Program ID"


class GroupEditInput(BaseModel):
    group_id: Optional[Any] = Field(alias=str("groupId"), default=None)
    "Group ID, or Null to watch top-level group(s), or omit to watch all groups."
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    "Program ID"


class GroupCalculationUpdateInput(BaseModel):
    """Input to the `groupCalculationUpdate` subscription.  Specify a program id
    and/or a group id to limit events to that program and/or group."""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    "If set, only events for groups in this program are sent."
    group_id: Optional[Any] = Field(alias=str("groupId"), default=None)
    "If set, only events for this group are sent."


class ConfigurationRequestEditInput(BaseModel):
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    "Program ID"


class DatasetEditInput(BaseModel):
    """Specifies filtering options for dataset edit events from the `datasetEdit`
    subscription."""

    dataset_id: Optional[Any] = Field(alias=str("datasetId"), default=None)
    "If set, only events for the associated dataset are sent."
    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    "If set, only events for datasets produced by the associated observation are sent."
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    "If set, only events for datasets produced by the associated program are sent."
    is_written: Optional[bool] = Field(alias=str("isWritten"), default=None)
    "If set, only events for datasets that are written to disk are sent.  (Note,\ndatasets are considered to be written when an `END_WRITE` event is received by\nthe database.)"


class ObservationEditInput(BaseModel):
    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)


class ProgramEditInput(BaseModel):
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)


class TargetEnvironmentInput(BaseModel):
    """Target environment editing and creation parameters"""

    explicit_base: Optional["CoordinatesInput"] = Field(
        alias=str("explicitBase"), default=None
    )
    "The explicitBase field may be unset by assigning a null value, or ignored by skipping it altogether"
    asterism: Optional[list[Any]] = None
    explicit_signal_to_noise_target_id: Optional[Any] = Field(
        alias=str("explicitSignalToNoiseTargetId"), default=None
    )
    "Explicitly selects which asterism target drives the signal-to-noise (ITC)\ncalculation, overriding the automatic choice. The target must be a member of\nthe observation's asterism (after applying any `asterism` edit in the same\ninput). Assign null to clear the selection and let a representative target be\nchosen automatically."
    use_blind_offset: Optional[bool] = Field(alias=str("useBlindOffset"), default=None)
    "Whether blind offset is enabled for this observation"
    blind_offset_target: Optional["TargetPropertiesInput"] = Field(
        alias=str("blindOffsetTarget"), default=None
    )
    "The target used for acquisition if a blind offset is needed."
    blind_offset_type: Optional[BlindOffsetType] = Field(
        alias=str("blindOffsetType"), default=None
    )
    "The type of blind offset (automatic or manual) if a blind offset exists.\nDefault = Manual"
    explicit_guide_probe: Optional[GuideProbe] = Field(
        alias=str("explicitGuideProbe"), default=None
    )
    "Overrides the guide probe that the automatic guide star search uses. The\nprobe must be usable by the observing mode. Assign null to clear the\noverride and fall back to the default probe for the mode and target type.\nAssign UNGUIDED to take the observation without a guide star; guiding set on\noffsets and steps is kept and applies again once a probe is chosen.  There\nare two exceptions.  A sequence is read with guiding disabled, so a sequence\nthat is read and written back while the observation is unguided is stored\nwith guiding disabled, and stays so when a probe is chosen.  A step executed\nwhile the observation is unguided is recorded with guiding disabled."
    altair: Optional["AltairInput"] = None
    "Altair adaptive optics configuration, only for GNIRS observations. On create,\nabsence means no Altair. On edit, absence leaves the configuration alone,\nnull clears it, and a value replaces it entirely."


class TargetPropertiesInput(BaseModel):
    """Target properties"""

    name: Optional[Any] = None
    sidereal: Optional["SiderealInput"] = None
    nonsidereal: Optional["NonsiderealInput"] = None
    opportunity: Optional["OpportunityInput"] = None
    source_profile: Optional["SourceProfileInput"] = Field(
        alias=str("sourceProfile"), default=None
    )
    existence: Optional[Existence] = None


class TelescopeConfigInput(BaseModel):
    """Science step creation input"""

    offset: Optional["OffsetInput"] = None
    "Offset position, which defaults to (0, 0) arcsec."
    guiding: Optional[GuideState] = None
    "Whether guiding is enabled for this step.  Defaults to 'DISABLED' when\n`explicitPurpose` is SKY and to 'ENABLED' otherwise."
    explicit_purpose: Optional[OffsetPurpose] = Field(
        alias=str("explicitPurpose"), default=None
    )
    "What the position is for.  When omitted it is derived from the instrument\ngeometry: on the object when the target falls inside (or on the edge of) the\nslit or IFU field, otherwise on the sky.  Modes without a modeled science\naperture (e.g., GMOS, GHOST) treat an omitted purpose as OBJECT.  GMOS\nspectroscopy (long slit, MOS and IFU) does not support SKY positions yet and\nrejects them."


class TimingWindowRepeatInput(BaseModel):
    """Timing window repetition parameters."""

    period: "TimeSpanInput"
    "Repeat period, counting from the start of the window."
    times: Optional[Any] = None
    "Repetition times. If omitted, will repeat forever."


class TimingWindowEndInput(BaseModel):
    """Timing window end parameters."""

    at_utc: Optional[Any] = Field(alias=str("atUtc"), default=None)
    "Window end date and time, in UTC. If specified, after and repeat must be omitted."
    after: Optional["TimeSpanInput"] = None
    "Window end after a period of time. If specified, atUtc must be omitted."
    repeat: Optional["TimingWindowRepeatInput"] = None
    "Repetition parameters. Only allowed if after is specified. If ommitted, window will not repeat."


class TimingWindowInput(BaseModel):
    """Timing window creation parameters."""

    inclusion: TimingWindowInclusion
    "Whether this is an INCLUDE or EXCLUDE window."
    start_utc: Any = Field(alias=str("startUtc"))
    "Window start time, in UTC."
    end: Optional["TimingWindowEndInput"] = None
    "Window end parameters. If omitted, the window will never end."


class UnnormalizedSedInput(BaseModel):
    """Un-normalized SED input parameters.  Define one value only."""

    stellar_library: Optional[StellarLibrarySpectrum] = Field(
        alias=str("stellarLibrary"), default=None
    )
    cool_star: Optional[CoolStarTemperature] = Field(
        alias=str("coolStar"), default=None
    )
    galaxy: Optional[GalaxySpectrum] = None
    planet: Optional[PlanetSpectrum] = None
    quasar: Optional[QuasarSpectrum] = None
    hii_region: Optional[HiiRegionSpectrum] = Field(
        alias=str("hiiRegion"), default=None
    )
    planetary_nebula: Optional[PlanetaryNebulaSpectrum] = Field(
        alias=str("planetaryNebula"), default=None
    )
    power_law: Optional[Any] = Field(alias=str("powerLaw"), default=None)
    black_body_temp_k: Optional[Any] = Field(alias=str("blackBodyTempK"), default=None)
    flux_densities: Optional[list["FluxDensity"]] = Field(
        alias=str("fluxDensities"), default=None
    )
    flux_densities_attachment: Optional[Any] = Field(
        alias=str("fluxDensitiesAttachment"), default=None
    )


class UpdateAsterismsInput(BaseModel):
    """Input for bulk updating multiple observations.  Select observations
    with the 'WHERE' input and specify the changes in 'SET'.  All the selected
    observations must be in the same program."""

    set_: "EditAsterismsPatchInput" = Field(alias=str("SET"))
    "Describes the values to modify."
    where: Optional["WhereObservation"] = Field(alias=str("WHERE"), default=None)
    "Filters the observations to be updated according to those that match the\ngiven constraints.  All must correspond to the same program."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional\nobservations match the WHERE clause they will be updated but not returned)."
    include_deleted: Optional[bool] = Field(alias=str("includeDeleted"), default=False)


class UpdateAttachmentsInput(BaseModel):
    """Attachment selection and update description.  Use `SET` to specify the changes, `WHERE` to select the attachments to update, and `LIMIT` to control the size of the return value."""

    set_: "AttachmentPropertiesInput" = Field(alias=str("SET"))
    "Describes the attachment values to modify."
    where: Optional["WhereAttachment"] = Field(alias=str("WHERE"), default=None)
    "Filters the attachments to be updated according to those that match the given constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional attachments match the WHERE clause they will be updated but not returned)."


class UpdateCallsForProposalsInput(BaseModel):
    """Call for proposals selection and update description.  Use `SET` to specify the
    changes, `WHERE` to select the calls to update, and `LIMIT` to control the
    size of the return value."""

    set_: "CallForProposalsPropertiesInput" = Field(alias=str("SET"))
    "Describes the call for proposals properties to modify."
    where: Optional["WhereCallForProposals"] = Field(alias=str("WHERE"), default=None)
    "Filters the calls to be updated according to those that match the given\nconstraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional calls\nmatch the WHERE clause they will be updated but not returned)."
    include_deleted: Optional[bool] = Field(alias=str("includeDeleted"), default=False)
    "Set to `true` to include deleted calls."


class UpdateDatasetsInput(BaseModel):
    """Dataset selection and update description. Use `SET` to specify the changes, `WHERE` to select the datasets to update, and `LIMIT` to control the size of the return value."""

    set_: "DatasetPropertiesInput" = Field(alias=str("SET"))
    "Describes the dataset values to modify."
    where: Optional["WhereDataset"] = Field(alias=str("WHERE"), default=None)
    "Filters the datasets to be updated according to those that match the given constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional datasets match the WHERE clause they will be updated but not returned)."


class UpdateGroupsInput(BaseModel):
    """Dataset selection and update description. Use `SET` to specify the changes, `WHERE` to select the groups to update, and `LIMIT` to control the size of the return value."""

    set_: "GroupPropertiesInput" = Field(alias=str("SET"))
    "Describes the dataset values to modify."
    where: Optional["WhereGroup"] = Field(alias=str("WHERE"), default=None)
    "Filters the datasets to be updated according to those that match the given constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional datasets match the WHERE clause they will be updated but not returned)."
    cascade: bool = False
    "When SET changes existence, also apply it to everything under each matched\ngroup, at any depth: sub-groups and observations.  Deleting fails, changing\nnothing, if an observation under a matched group can no longer be deleted\n(for example it has started executing), or if one of their calibrations is\nprotected from deletion.  Restoring restores every deleted element under the\ngroup, including ones deleted before the group was.  Calibration groups and\ncalibrations are not changed: they are removed afterwards, as when their\nscience observation is deleted.  Ignored when SET does not change existence."


class UpdateObservationsInput(BaseModel):
    """Observation selection and update description.  Use `SET` to specify the changes, `WHERE` to select the observations to update, and `LIMIT` to control the size of the return value."""

    set_: "ObservationPropertiesInput" = Field(alias=str("SET"))
    "Describes the observation values to modify."
    where: Optional["WhereObservation"] = Field(alias=str("WHERE"), default=None)
    "Filters the observations to be updated according to those that match the given constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional observations match the WHERE clause they will be updated but not returned)."
    include_deleted: Optional[bool] = Field(alias=str("includeDeleted"), default=False)
    "Set to `true` to include deleted observations."


class UpdateConfigurationRequestsInput(BaseModel):
    """ConfigurationRequest selection and update description.  Use `SET` to specify the changes, `WHERE` to select the requests to update, and `LIMIT` to control the size of the return value."""

    set_: "ConfigurationRequestProperties" = Field(alias=str("SET"))
    "Describes the observation values to modify."
    where: Optional["WhereConfigurationRequest"] = Field(
        alias=str("WHERE"), default=None
    )
    "Filters the observations to be updated according to those that match the given constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional observations match the WHERE clause they will be updated but not returned)."


class UpdateObservationsTimesInput(BaseModel):
    """Observation selection and times update description.  Use `SET` to specify the changes, `WHERE` to select the observations to update, and `LIMIT` to control the size of the return value."""

    set_: "ObservationTimesInput" = Field(alias=str("SET"))
    "Describes the observation time values to modify."
    where: Optional["WhereObservation"] = Field(alias=str("WHERE"), default=None)
    "Filters the observations to be updated according to those that match the given constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional observations match the WHERE clause they will be updated but not returned)."
    include_deleted: Optional[bool] = Field(alias=str("includeDeleted"), default=False)
    "Set to `true` to include deleted observations."


class UpdateProgramUsersInput(BaseModel):
    """Parameters for the 'updateProgramUsers' mutation.  Use 'SET' to specify the
    changes, 'WHERE' to select the program users to update, and 'LIMIT' to control
    the size of the return value."""

    set_: "ProgramUserPropertiesInput" = Field(alias=str("SET"))
    "Defines the program user properties to modify."
    where: Optional["WhereProgramUser"] = Field(alias=str("WHERE"), default=None)
    "Filters the program users according to those that match the given constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional program\nusers match the 'WHERE' clause they will be updated not returned)."


class UpdateProgramNotesInput(BaseModel):
    """Program note selection and update description.  Use `SET" to specify the changes,
    `WHERE` to select the programs to update, and `LIMIT` to control the size of the
    return value."""

    set_: "ProgramNotePropertiesInput" = Field(alias=str("SET"))
    "Describes the program note values to modify."
    where: Optional["WhereProgramNote"] = Field(alias=str("WHERE"), default=None)
    "Filters the program notes to be updated according to those that match the\ngiven constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional notes\nmatch the WHERE clause they will be updated but not returned)."
    include_deleted: Optional[bool] = Field(alias=str("includeDeleted"), default=False)
    "Set to `true` to include deleted notes."


class UpdateProgramsInput(BaseModel):
    """Program selection and update description.  Use `SET` to specify the changes, `WHERE` to select the programs to update, and `LIMIT` to control the size of the return value."""

    set_: "ProgramPropertiesInput" = Field(alias=str("SET"))
    "Describes the program values to modify."
    where: Optional["WhereProgram"] = Field(alias=str("WHERE"), default=None)
    "Filters the programs to be updated according to those that match the given constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional programs match the WHERE clause they will be updated but not returned)."
    include_deleted: Optional[bool] = Field(alias=str("includeDeleted"), default=False)
    "Set to `true` to include deleted programs."


class UpdateProposalInput(BaseModel):
    """Input for updating a proposal.  Identify the program to update with one
    of `programId`, `proposalReference` or `programReference`.  If more than one of
    these is specified, all must match.  Use `SET` to specify the new program
    reference properties."""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    set_: "ProposalPropertiesInput" = Field(alias=str("SET"))


class UpdateTargetsInput(BaseModel):
    """Target selection and update description. Use `SET` to specify the changes, `WHERE` to select the targets to update, and `LIMIT` to control the size of the return value."""

    set_: "TargetPropertiesInput" = Field(alias=str("SET"))
    "Describes the target values to modify."
    where: Optional["WhereTarget"] = Field(alias=str("WHERE"), default=None)
    "Filters the targets to be updated according to those that match the given constraints."
    limit: Optional[Any] = Field(alias=str("LIMIT"), default=None)
    "Caps the number of results returned to the given value (if additional targets match the WHERE clause they will be updated but not returned)."
    include_deleted: Optional[bool] = Field(alias=str("includeDeleted"), default=False)
    "Set to `true` to include deleted targets"


class WavelengthInput(BaseModel):
    """Wavelength, choose one of the available units"""

    picometers: Optional[Any] = None
    angstroms: Optional[Any] = None
    nanometers: Optional[Any] = None
    micrometers: Optional[Any] = None


class WavelengthDitherInput(BaseModel):
    """WavelengthDither, choose one of the available units"""

    picometers: Optional[int] = None
    angstroms: Optional[Any] = None
    nanometers: Optional[Any] = None
    micrometers: Optional[Any] = None


class AttachmentPropertiesInput(BaseModel):
    description: Optional[Any] = None
    "The description field may be unset by assigning a null value, or ignored by skipping it altogether"
    checked: Optional[bool] = None
    "The checked status can be set, or ignored by skipping it altogether"


class WhereDatasetChronicleEntry(BaseModel):
    """Allows filtering of DatasetChronicleEntry (see Query -> datasetChronicleEntries)
    based on a number of criteria."""

    and_: Optional[list["WhereDatasetChronicleEntry"]] = Field(
        alias=str("AND"), default=None
    )
    or_: Optional[list["WhereDatasetChronicleEntry"]] = Field(
        alias=str("OR"), default=None
    )
    not_: Optional["WhereDatasetChronicleEntry"] = Field(alias=str("NOT"), default=None)
    id: Optional["WhereOrderChronicleId"] = None
    "Limits the results to those matching a chronicle id."
    user: Optional["WhereUser"] = None
    "Limits the results to a particular user or users."
    operation: Optional["WhereEqDatabaseOperation"] = None
    "Limits the results to particular database operations."
    timestamp: Optional["WhereOrderTimestamp"] = None
    "Limits the results based on timestamp of the change."
    dataset: Optional["WhereOrderDatasetId"] = None
    "Limits the results to specified datasets."
    program: Optional["WhereProgram"] = None
    "Limits the results to the program associated with the dataset."
    mod_dataset_id: Optional["WhereBoolean"] = Field(
        alias=str("modDatasetId"), default=None
    )
    "Add this item to match only when a dataset id is or isn't updated."
    mod_step_id: Optional["WhereBoolean"] = Field(alias=str("modStepId"), default=None)
    "Add this item to match only when a step id is or isn't updated."
    mod_observation_id: Optional["WhereBoolean"] = Field(
        alias=str("modObservationId"), default=None
    )
    "Add this item to match only when an observation id is or isn't updated."
    mod_visit_id: Optional["WhereBoolean"] = Field(
        alias=str("modVisitId"), default=None
    )
    "Add this item to match only when a visit id is or isn't updated."
    mod_reference: Optional["WhereBoolean"] = Field(
        alias=str("modReference"), default=None
    )
    "Add this item to match only when a dataset reference is or isn't updated."
    mod_filename: Optional["WhereBoolean"] = Field(
        alias=str("modFilename"), default=None
    )
    "Add this item to match only when a dataset filename is or isn't updated."
    mod_qa_state: Optional["WhereBoolean"] = Field(
        alias=str("modQaState"), default=None
    )
    "Add this item to match only when a dataset QA state is or isn't updated."
    mod_interval: Optional["WhereBoolean"] = Field(
        alias=str("modInterval"), default=None
    )
    "Add this item to match only when a dataset time interval (the range of time\nduring which it was collected) is or isn't updated."
    mod_comment: Optional["WhereBoolean"] = Field(alias=str("modComment"), default=None)
    "Add this item to match only when a dataset comment is or isn't updated."


class Flamingos2DynamicInput(BaseModel):
    """Flamingos 2 instrument configuration input."""

    exposure: "TimeSpanInput"
    disperser: Optional[Flamingos2Disperser] = None
    filter_: Flamingos2Filter = Field(alias=str("filter"))
    read_mode: Flamingos2ReadMode = Field(alias=str("readMode"))
    lyot_wheel: Flamingos2LyotWheel = Field(alias=str("lyotWheel"))
    fpu: Optional["Flamingos2FpuMaskInput"] = None
    decker: Flamingos2Decker
    readout_mode: Flamingos2ReadoutMode = Field(alias=str("readoutMode"))
    reads: Flamingos2Reads
    window_cover: Optional[Flamingos2WindowCover] = Field(
        alias=str("windowCover"), default=None
    )


class Flamingos2FpuMaskInput(BaseModel):
    """Flamingos 2 mask input parameters (choose custom or builtin)."""

    custom_mask: Optional["Flamingos2CustomMaskInput"] = Field(
        alias=str("customMask"), default=None
    )
    "Custom mask FPU option"
    builtin: Optional[Flamingos2Fpu] = None
    "Builtin FPU option"


class Flamingos2CustomMaskInput(BaseModel):
    """Flamingos 2 custom mask input parameters"""

    attachment_id: Optional[Any] = Field(alias=str("attachmentId"), default=None)
    "The MOS mask attachment id, or null if the mask has not yet been defined."
    slit_width: Optional[Flamingos2CustomSlitWidth] = Field(
        alias=str("slitWidth"), default=None
    )
    "Custom mask slit width.  A daytime calibration set may leave it out: it is\nthen the allowed width nearest the mean width of the mask's science slits.\nRequired everywhere else."


class TelluricTypeInput(BaseModel):
    tag: TelluricTag
    star_types: Optional[list[str]] = Field(alias=str("starTypes"), default=None)
    count: Optional[int] = None


class Flamingos2LongSlitAcquisitionInput(BaseModel):
    """Flamingos2 Long Slit acquisition input parameters.  When specified, these override
    default values."""

    explicit_filter: Optional[Flamingos2Filter] = Field(
        alias=str("explicitFilter"), default=None
    )
    "An explicit acquisition filter to use instead of the default.  The `explicitFilter`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe filter that will be used for the acquisition sequence is the acquisition filter closest to\nthe science filter wavelength.\nAllowed filters are J, H and K_SHORT."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the acquisition sequence.  If not specified, a default\nexposure time mode is used."
    explicit_acquisition_type: Optional[Flamingos2AcquisitionType] = Field(
        alias=str("explicitAcquisitionType"), default=None
    )
    "An explicit acquisition type to use instead of the automatic one. It may be\nunset by assigning a null value, or ignored by skipping it altogether."
    sky_offset: Optional["OffsetInput"] = Field(alias=str("skyOffset"), default=None)
    "Where the sky frames of a FAINT acquisition are taken. Required when\n`explicitAcquisitionType` is FAINT and not allowed otherwise."


class Flamingos2LongSlitInput(BaseModel):
    """Edit or create Flamingos2 Long Slit advanced configuration"""

    disperser: Optional[Flamingos2Disperser] = None
    "The disperser field must be specified.  It cannot be unset with a null value."
    filter_: Optional[Flamingos2Filter] = Field(alias=str("filter"), default=None)
    "The filter field may be unset by assigning a null value, or ignored by skipping it altogether"
    fpu: Optional[Flamingos2Fpu] = None
    "The fpu field must be specified.  It cannot be unset with a null value."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the science sequence.  If not specified, the exposure\ntime mode of the observation's science requirements are used.  On a telluric\ncalibration a value overrides the mode derived from the science observation\nand survives recalculation; null clears the override.  Null is only valid on\na telluric."
    explicit_read_mode: Optional[Flamingos2ReadMode] = Field(
        alias=str("explicitReadMode"), default=None
    )
    "The read mode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_reads: Optional[Flamingos2Reads] = Field(
        alias=str("explicitReads"), default=None
    )
    "The reads field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_decker: Optional[Flamingos2Decker] = Field(
        alias=str("explicitDecker"), default=None
    )
    "The decker field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_readout_mode: Optional[Flamingos2ReadoutMode] = Field(
        alias=str("explicitReadoutMode"), default=None
    )
    "The readoutMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_telescope_configs: Optional["SlitTelescopeConfigsInput"] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "Explicit telescope configs. May be unset by assigning null (clears the\noverride back to the default), or ignored by skipping."
    telluric_type: Optional["TelluricTypeInput"] = Field(
        alias=str("telluricType"), default=None
    )
    "The telluricType field must be either specified or skipped altogether. It cannot be unset with a null value.\nOn create the default is HOT."
    acquisition: Optional["Flamingos2LongSlitAcquisitionInput"] = None
    "Acquisition properties that, when set, override default values."


class Flamingos2MosAcquisitionInput(BaseModel):
    """Flamingos2 MOS acquisition input parameters.  When specified, these override
    default values."""

    explicit_filter: Optional[Flamingos2Filter] = Field(
        alias=str("explicitFilter"), default=None
    )
    "An explicit acquisition filter to use instead of the default.  The `explicitFilter`\nmay be unset by assigning a null value, or ignored by skipping it altogether.  If not provided,\nthe filter that will be used for the acquisition sequence is the acquisition filter closest to\nthe science filter wavelength.\nAllowed filters are J, H and K_SHORT."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the acquisition sequence.  MOS acquisition must be\nTime & Count; a signal-to-noise mode is rejected.  If not specified, the\ndefault is 5 seconds with a count of 1."
    explicit_acquisition_type: Optional[Flamingos2AcquisitionType] = Field(
        alias=str("explicitAcquisitionType"), default=None
    )
    "An explicit acquisition type to use instead of the automatic one. It may be\nunset by assigning a null value, or ignored by skipping it altogether."
    sky_offset: Optional["OffsetInput"] = Field(alias=str("skyOffset"), default=None)
    "Where the sky frames of a FAINT acquisition are taken. Required when\n`explicitAcquisitionType` is FAINT and not allowed otherwise."


class Flamingos2MosInput(BaseModel):
    """Edit or create Flamingos 2 MOS advanced configuration"""

    disperser: Optional[Flamingos2Disperser] = None
    "The disperser field must be specified.  It cannot be unset with a null value."
    filter_: Optional[Flamingos2Filter] = Field(alias=str("filter"), default=None)
    "The filter field must be specified.  It cannot be unset with a null value."
    custom_mask: Optional["Flamingos2CustomMaskInput"] = Field(
        alias=str("customMask"), default=None
    )
    "The custom mask through which the observation is taken.  Supply it complete or\nskip it altogether; `slitWidth` must be resent even when only the attachment\nchanges.  `OTHER` is not an accepted slit width for this mode."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the science sequence.  If not specified, the exposure\ntime mode of the observation's science requirements are used."
    explicit_read_mode: Optional[Flamingos2ReadMode] = Field(
        alias=str("explicitReadMode"), default=None
    )
    "The read mode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_reads: Optional[Flamingos2Reads] = Field(
        alias=str("explicitReads"), default=None
    )
    "The reads field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_decker: Optional[Flamingos2Decker] = Field(
        alias=str("explicitDecker"), default=None
    )
    "The decker field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_readout_mode: Optional[Flamingos2ReadoutMode] = Field(
        alias=str("explicitReadoutMode"), default=None
    )
    "The readoutMode field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_telescope_configs: Optional["SlitTelescopeConfigsInput"] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "Explicit telescope configs. May be unset by assigning null, or ignored by skipping."
    telluric_type: Optional["TelluricTypeInput"] = Field(
        alias=str("telluricType"), default=None
    )
    "The telluricType field must be either specified or skipped altogether. It cannot be unset with\na null value. On create the default is HOT."
    acquisition: Optional["Flamingos2MosAcquisitionInput"] = None
    "Acquisition input parameters, which override the acquisition defaults."


class Flamingos2ImagingFilterInput(BaseModel):
    """Defines a Flamingos2 imaging filter to use along with its exposure time mode."""

    filter_: Flamingos2Filter = Field(alias=str("filter"))
    "The filter to use for this imaging configuration."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for this filter.\nIf not specified, it is taken from the observation's requirements."
    explicit_read_mode: Optional[Flamingos2ReadMode] = Field(
        alias=str("explicitReadMode"), default=None
    )
    "Explicit read mode for this filter in time-and-count mode.  If not specified,\nthe read mode is Auto.  Ignored, and stored as Auto, in signal-to-noise mode,\nwhere the ITC selects the read mode instead."
    explicit_reads: Optional[Flamingos2Reads] = Field(
        alias=str("explicitReads"), default=None
    )
    "Explicit reads for this filter in time-and-count mode.  If not specified, the\nreads follow the read mode.  Ignored in signal-to-noise mode."


class Flamingos2ImagingInput(BaseModel):
    """Flamingos2 Imaging creation and edit input parameters."""

    variant: Optional["ImagingVariantInput"] = None
    "Details specific to the type of imaging being performed.  On creation, if not\nspecified, defaults to a grouped variant with an increasing-wavelength,\n30 arcsec spiral offset generator."
    filters: Optional[list["Flamingos2ImagingFilterInput"]] = None
    "The filters field must be specified with at least one filter. It cannot be\nunset with a null value."
    explicit_decker: Optional[Flamingos2Decker] = Field(
        alias=str("explicitDecker"), default=None
    )
    "The explicitDecker field may be unset by assigning a null value, or ignored by skipping it altogether"
    explicit_readout_mode: Optional[Flamingos2ReadoutMode] = Field(
        alias=str("explicitReadoutMode"), default=None
    )
    "The explicitReadoutMode field may be unset by assigning a null value, or ignored by skipping it altogether"


class GhostDetectorConfigInput(BaseModel):
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the detector.  If not specified, the exposure time mode\nof the observation's science requirements are used.  Note, only TimeAndCount\nexposure time modes are accepted at this time."
    explicit_binning: Optional[GhostBinning] = Field(
        alias=str("explicitBinning"), default=None
    )
    "Explicit binning to use for the detector.  If not specified upon creation, a\n1x1 default will be used."
    explicit_read_mode: Optional[GhostReadMode] = Field(
        alias=str("explicitReadMode"), default=None
    )
    "Explicit read mode for the detector.  If not specified upon creation, a\ndefault of MEDIUM (red camera) or SLOW (blue camera) will be used."


class GhostIfuInput(BaseModel):
    """Edit or create GHOST IFU Mode"""

    step_count: Optional[Any] = Field(alias=str("stepCount"), default=None)
    "Requested step count. If not specified, a default of 1 will applied.  Cannot\nbe unset with a null value."
    resolution_mode: Optional[GhostResolutionMode] = Field(
        alias=str("resolutionMode"), default=None
    )
    "The disperser field must be specified.  It cannot be unset with a null value."
    red: Optional["GhostDetectorConfigInput"] = None
    "Red config.  If not specified, defaults will be applied. Cannot be unset with\na null value."
    blue: Optional["GhostDetectorConfigInput"] = None
    "Blue config.  If not specified, defaults will be applied. Cannot be unset with\na null value."
    sky_position: Optional["CoordinatesInput"] = Field(
        alias=str("skyPosition"), default=None
    )
    "Coordinates for taking sky images.  When specified, the observation is\nconsidered to be a Target + Sky and is validated to ensure that only a single\ntarget exists in its asterism.  If not specified, this will remain null.  May\nbe unset with a null value."
    slit_viewing_camera_exposure_time: Optional["TimeSpanInput"] = Field(
        alias=str("slitViewingCameraExposureTime"), default=None
    )
    "Slit viewing camera exposure time.  If not specified, this will remain null.\nMay be unset with a null value."
    explicit_ifu_1_agitator: Optional[GhostIfu1FiberAgitator] = Field(
        alias=str("explicitIfu1Agitator"), default=None
    )
    "IFU1 fiber agitator setting.  If not specified, a default (DISABLED) will be\napplied.  Cannot be unset with a null value."
    explicit_ifu_2_agitator: Optional[GhostIfu2FiberAgitator] = Field(
        alias=str("explicitIfu2Agitator"), default=None
    )
    "IFU2 fiber agitator setting.  If not specified, a default (DISABLED) will be\napplied.  Cannot be unset with a null value."


class Igrins2LongSlitInput(BaseModel):
    """Edit or create IGRINS-2 Long Slit configuration"""

    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for the science sequence.  If not specified, the exposure\ntime mode of the observation's science requirements are used.  On a telluric\ncalibration a value overrides the mode derived from the science observation\nand survives recalculation; null clears the override.  Null is only valid on\na telluric."
    svc: Optional["Igrins2SvcInput"] = None
    "Slit-Viewing Camera (SVC) configuration."
    explicit_telescope_configs: Optional["SlitTelescopeConfigsInput"] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "Explicit telescope configs. May be unset by assigning a null value, or ignored by skipping."
    telluric_type: Optional["TelluricTypeInput"] = Field(
        alias=str("telluricType"), default=None
    )
    "The telluricType field must be either specified or skipped altogether. It cannot be unset with a null value.\nOn create the default is A0V."


class Igrins2SvcInput(BaseModel):
    """Edit or create IGRINS-2 Slit-Viewing Camera (SVC) configuration. A non-null
    object enables SVC image saving (turning it on if necessary) and applies the
    given sub-field overrides; a null value disables SVC image saving. Omitting the
    field leaves SVC state unchanged."""

    explicit_exposure: Optional["TimeSpanInput"] = Field(
        alias=str("explicitExposure"), default=None
    )
    "The SVC exposure time may be unset by assigning a null value, or ignored by\nskipping it altogether."
    explicit_telescope_configs: Optional[list["TelescopeConfigInput"]] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "Explicit SVC telescope configs. May be unset by assigning a null value, or\nignored by skipping."


class GnirsImagingFilterInput(BaseModel):
    """Defines a GNIRS imaging filter to use along with its exposure time mode."""

    filter_: GnirsFilter = Field(alias=str("filter"))
    "The filter to use for this imaging configuration."
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for this filter.\nIf not specified, it is taken from the observation's requirements."
    coadds: Optional[Any] = None
    "Coadds per frame for this filter in time-and-count mode.  If not specified,\ndefaults to 1.  Forced to 1 in signal-to-noise mode, where the ITC chooses the\ncoadds instead."
    explicit_read_mode: Optional[GnirsReadMode] = Field(
        alias=str("explicitReadMode"), default=None
    )
    "Explicit read mode for this filter in time-and-count mode.  If not specified,\nthe read mode is Auto: derived from the filter's exposure time.  Ignored, and\nstored as Auto, in signal-to-noise mode, where the ITC selects the read mode\ninstead."


class GnirsImagingAcquisitionInput(BaseModel):
    """GNIRS Imaging acquisition customization input."""

    explicit_filter: Optional[GnirsFilter] = Field(
        alias=str("explicitFilter"), default=None
    )
    explicit_acquisition_type: Optional[GnirsAcquisitionType] = Field(
        alias=str("explicitAcquisitionType"), default=None
    )
    coadds: Optional[Any] = None
    sky_offset: Optional["OffsetInput"] = Field(alias=str("skyOffset"), default=None)
    explicit_exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("explicitExposureTimeMode"), default=None
    )
    "An explicitly specified acquisition exposure time mode.  Assign null to revert to\nthe mode derived from the acquisition brightness classification, or skip it\naltogether to leave it alone."


class GnirsImagingInput(BaseModel):
    """GNIRS Imaging creation and edit input parameters."""

    variant: Optional["ImagingVariantInput"] = None
    "Details specific to the type of imaging being performed.  On creation, if not\nspecified, defaults to a grouped variant with an increasing-wavelength,\n10 arcsec spiral offset generator."
    filters: Optional[list["GnirsImagingFilterInput"]] = None
    "The filters field must be specified with at least one filter. It cannot be\nunset with a null value."
    camera: Optional[GnirsCamera] = None
    "The camera (determines the pixel scale).  Required on creation."
    explicit_well_depth: Optional[GnirsWellDepth] = Field(
        alias=str("explicitWellDepth"), default=None
    )
    "The explicitWellDepth field may be unset by assigning a null value, or ignored by skipping it altogether"
    acquisition: Optional["GnirsImagingAcquisitionInput"] = None
    "Acquisition customization."


class GnirsCentralWavelengthConfigInput(BaseModel):
    """Defines a GNIRS spectroscopy central wavelength to use along with its exposure
    time mode and coadds."""

    central_wavelength: "WavelengthInput" = Field(alias=str("centralWavelength"))
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )
    "Exposure time mode for this central wavelength.  If not specified, it is\ntaken from the observation's requirements.  On a telluric calibration a value\noverrides the mode derived from the science observation and survives\nrecalculation; null clears the override.  Null is only valid on a telluric,\nwhose wavelength list must then match its current configuration in order."
    coadds: Optional[Any] = None
    "Coadds per frame for this central wavelength in time-and-count mode.  Defaults\nto 1 when not specified.  Forced to 1 in signal-to-noise mode, where the ITC\nchooses the coadds instead."
    explicit_read_mode: Optional[GnirsReadMode] = Field(
        alias=str("explicitReadMode"), default=None
    )
    "Explicit read mode for this central wavelength in time-and-count mode.  If not\nspecified, the read mode is Auto: derived from the exposure time.  Ignored, and\nstored as Auto, in signal-to-noise mode, where the ITC selects the read mode\ninstead.  A telluric calibration's read mode cannot be set."


class GnirsSpectroscopyAcquisitionInput(BaseModel):
    explicit_filter: Optional[GnirsFilter] = Field(
        alias=str("explicitFilter"), default=None
    )
    explicit_acquisition_type: Optional[GnirsAcquisitionType] = Field(
        alias=str("explicitAcquisitionType"), default=None
    )
    coadds: Optional[Any] = None
    sky_offset: Optional["OffsetInput"] = Field(alias=str("skyOffset"), default=None)
    explicit_exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("explicitExposureTimeMode"), default=None
    )
    "An explicitly specified acquisition exposure time mode.  Assign null to revert to\nthe mode derived from the acquisition brightness classification, or skip it\naltogether to leave it alone."


class TelescopeConfigAlongSlitInput(BaseModel):
    q: "OffsetComponentInput"
    guiding: GuideState
    explicit_purpose: Optional[OffsetPurpose] = Field(
        alias=str("explicitPurpose"), default=None
    )
    "What the position is for.  When omitted it is derived from the slit\ngeometry: on the object when the target stays within (or on the edge of) the\nslit.  Modes without a modeled slit (e.g., GMOS) treat an omitted purpose as\nOBJECT.  GMOS long slit does not support SKY positions yet and rejects them."


class SlitTelescopeConfigsInput(BaseModel):
    along_slit: Optional[list["TelescopeConfigAlongSlitInput"]] = Field(
        alias=str("alongSlit"), default=None
    )
    to_sky: Optional[list["TelescopeConfigInput"]] = Field(
        alias=str("toSky"), default=None
    )


class GnirsSpectroscopyLongSlitInput(BaseModel):
    """GNIRS long-slit-specific configuration input. `fpu` is required on create."""

    fpu: Optional[GnirsFpuSlit] = None
    explicit_telescope_configs: Optional["SlitTelescopeConfigsInput"] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "Long-slit telescope configs. Null clears an explicit override back to the default."


class GnirsSpectroscopyIfuInput(BaseModel):
    """GNIRS IFU-specific configuration input. `fpu` is required on create. A missing
    `telescopeConfigs` is left unedited (and on create is seeded from the FPU)."""

    fpu: Optional[GnirsFpuIfu] = None
    telescope_configs: Optional[list["TelescopeConfigInput"]] = Field(
        alias=str("telescopeConfigs"), default=None
    )


class GnirsSpectroscopyInput(BaseModel):
    """Edit or create GNIRS Spectroscopy configuration (long slit or IFU)."""

    central_wavelengths: Optional[list["GnirsCentralWavelengthConfigInput"]] = Field(
        alias=str("centralWavelengths"), default=None
    )
    "The central wavelengths at which spectra are taken, in the order the sequence\nshould execute them.  Required on create, and must contain between 1 and 100\nentries; a wavelength may be repeated, each occurrence being an independent\nconfiguration.  When given on edit, it replaces the existing list wholesale."
    filter_: Optional[GnirsFilter] = Field(alias=str("filter"), default=None)
    slit: Optional["GnirsSpectroscopyLongSlitInput"] = None
    "Long-slit configuration. On create, exactly one of `slit` / `ifu` is required."
    ifu: Optional["GnirsSpectroscopyIfuInput"] = None
    "IFU configuration. On create, exactly one of `slit` / `ifu` is required."
    camera: Optional[GnirsCamera] = None
    grating: Optional[GnirsGrating] = None
    prism: Optional[GnirsPrism] = None
    explicit_decker: Optional[GnirsDecker] = Field(
        alias=str("explicitDecker"), default=None
    )
    explicit_grating: Optional[GnirsGrating] = Field(
        alias=str("explicitGrating"), default=None
    )
    explicit_prism: Optional[GnirsPrism] = Field(
        alias=str("explicitPrism"), default=None
    )
    explicit_focus_motor_steps: Optional[int] = Field(
        alias=str("explicitFocusMotorSteps"), default=None
    )
    explicit_well_depth: Optional[GnirsWellDepth] = Field(
        alias=str("explicitWellDepth"), default=None
    )
    acquisition: Optional["GnirsSpectroscopyAcquisitionInput"] = None
    telluric_type: Optional["TelluricTypeInput"] = Field(
        alias=str("telluricType"), default=None
    )
    "The telluricType field must be either specified or skipped altogether. It cannot be unset with a null value.\nOn create the default is HOT."


class GnirsLongSlitInput(BaseModel):
    """Edit or create GNIRS Long Slit configuration."""

    central_wavelengths: Optional[list["GnirsCentralWavelengthConfigInput"]] = Field(
        alias=str("centralWavelengths"), default=None
    )
    "The central wavelengths at which spectra are taken, in the order the sequence\nshould execute them.  Required on create, and must contain between 1 and 100\nentries; a wavelength may be repeated, each occurrence being an independent\nconfiguration.  When given on edit, it replaces the existing list wholesale."
    filter_: Optional[GnirsFilter] = Field(alias=str("filter"), default=None)
    fpu: Optional[GnirsFpuSlit] = None
    "The FPU. Required on create."
    explicit_telescope_configs: Optional["SlitTelescopeConfigsInput"] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "Long-slit telescope configs. Null clears an explicit override back to the default."
    camera: Optional[GnirsCamera] = None
    grating: Optional[GnirsGrating] = None
    prism: Optional[GnirsPrism] = None
    explicit_decker: Optional[GnirsDecker] = Field(
        alias=str("explicitDecker"), default=None
    )
    explicit_grating: Optional[GnirsGrating] = Field(
        alias=str("explicitGrating"), default=None
    )
    explicit_prism: Optional[GnirsPrism] = Field(
        alias=str("explicitPrism"), default=None
    )
    explicit_focus_motor_steps: Optional[int] = Field(
        alias=str("explicitFocusMotorSteps"), default=None
    )
    explicit_well_depth: Optional[GnirsWellDepth] = Field(
        alias=str("explicitWellDepth"), default=None
    )
    acquisition: Optional["GnirsSpectroscopyAcquisitionInput"] = None
    telluric_type: Optional["TelluricTypeInput"] = Field(
        alias=str("telluricType"), default=None
    )
    "The telluricType field must be either specified or skipped altogether. It cannot be unset with a null value.\nOn create the default is HOT."


class GnirsIfuInput(BaseModel):
    """Edit or create GNIRS IFU configuration."""

    central_wavelengths: Optional[list["GnirsCentralWavelengthConfigInput"]] = Field(
        alias=str("centralWavelengths"), default=None
    )
    "The central wavelengths at which spectra are taken, in the order the sequence\nshould execute them.  Required on create, and must contain between 1 and 100\nentries; a wavelength may be repeated, each occurrence being an independent\nconfiguration.  When given on edit, it replaces the existing list wholesale."
    filter_: Optional[GnirsFilter] = Field(alias=str("filter"), default=None)
    fpu: Optional[GnirsFpuIfu] = None
    "The FPU. Required on create."
    telescope_configs: Optional[list["TelescopeConfigInput"]] = Field(
        alias=str("telescopeConfigs"), default=None
    )
    "Telescope configs. A missing value is left unedited; on create it is seeded\nfrom the FPU."
    camera: Optional[GnirsCamera] = None
    grating: Optional[GnirsGrating] = None
    prism: Optional[GnirsPrism] = None
    explicit_decker: Optional[GnirsDecker] = Field(
        alias=str("explicitDecker"), default=None
    )
    explicit_grating: Optional[GnirsGrating] = Field(
        alias=str("explicitGrating"), default=None
    )
    explicit_prism: Optional[GnirsPrism] = Field(
        alias=str("explicitPrism"), default=None
    )
    explicit_focus_motor_steps: Optional[int] = Field(
        alias=str("explicitFocusMotorSteps"), default=None
    )
    explicit_well_depth: Optional[GnirsWellDepth] = Field(
        alias=str("explicitWellDepth"), default=None
    )
    acquisition: Optional["GnirsSpectroscopyAcquisitionInput"] = None
    telluric_type: Optional["TelluricTypeInput"] = Field(
        alias=str("telluricType"), default=None
    )
    "The telluricType field must be either specified or skipped altogether. It cannot be unset with a null value.\nOn create the default is HOT."


class GmosIfuAnalysisInput(BaseModel):
    """How the ITC samples the IFU field: exactly one of a summation radius or a
    single element offset.  The number of fibres on sky is not settable; it follows
    from the focal plane unit."""

    sum_radius: Optional["AngleInput"] = Field(alias=str("sumRadius"), default=None)
    "Sum every IFU element whose centre falls within this radius of the field\ncentre.  Must be greater than zero."
    single_offset: Optional["AngleInput"] = Field(
        alias=str("singleOffset"), default=None
    )
    "Measure the single IFU element sitting this far from the field centre.  A distance:\nthe ITC places the element on one axis and integrates a centred source, so the two\ndirections along it give the same answer."


class ImagingVariantInput(BaseModel):
    """Input that specifies which imaging sub-type is desired along with its configuration
    details.  Exactly one of the options should be defined and the other two left
    unspecified."""

    grouped: Optional["GroupedImagingVariantInput"] = None
    "Grouped mode collects all datasets for each filter before changing filters."
    interleaved: Optional["InterleavedImagingVariantInput"] = None
    "Interleaved mode cycles through all filters repeatedly."
    pre_imaging: Optional["PreImagingVariantInput"] = Field(
        alias=str("preImaging"), default=None
    )
    "PreImaging mode is used for MOS mask creation."


class GroupedImagingVariantInput(BaseModel):
    """Input used for specifying GMOS grouped filter imaging."""

    order: Optional[WavelengthOrder] = None
    "Whether the filters should appear in the sequence in increasing or decreasing\norder by their wavelength.  Defaults to `INCREASING` on create.  If absent on\nupdate, the current value is kept, unless switching from another variant, in\nwhich case it is reset to `INCREASING`."
    pattern: Optional["ImagingPatternInput"] = None
    "Where the telescope is positioned for each exposure, and in which order\nobject and sky positions are taken.  The pattern is replaced as a whole.\nDefaults to object exposures with no offsets on creation.  If absent on\nupdate, the current pattern is kept."
    round_up: Optional[bool] = Field(alias=str("roundUp"), default=None)
    "Whether every repetition of the pattern is completed.  Defaults to false on\ncreation.  If absent on update, the current value is kept."
    exposures_per_offset: Optional[Any] = Field(
        alias=str("exposuresPerOffset"), default=None
    )
    "Number of consecutive science exposures to collect at each object offset\nposition before moving to the next position.  Defaults to 1 on creation.  If\nabsent on update, the current value is kept, unless switching from another\nvariant, in which case it is reset to 1."


class InterleavedImagingVariantInput(BaseModel):
    """Input used for specifying GMOS interleaved filter imaging."""

    pattern: Optional["ImagingPatternInput"] = None
    "Where the telescope is positioned for each exposure, and in which order\nobject and sky positions are taken.  The pattern is replaced as a whole.\nDefaults to object exposures with no offsets on creation.  If absent on\nupdate, the current pattern is kept."
    round_up: Optional[bool] = Field(alias=str("roundUp"), default=None)
    "Whether every repetition of the pattern is completed.  Defaults to false on\ncreation.  If absent on update, the current value is kept."
    exposures_per_offset: Optional[Any] = Field(
        alias=str("exposuresPerOffset"), default=None
    )
    "Number of consecutive science exposures to collect in one filter at each\nobject offset position before moving on to the next filter and position.\nDefaults to 1 on creation.  If absent on update, the current value is kept,\nunless switching from another variant, in which case it is reset to 1."


class PreImagingVariantInput(BaseModel):
    """MOS pre-imaging offsets, each of which default to (0, 0)."""

    offset_1: Optional["OffsetInput"] = Field(alias=str("offset1"), default=None)
    offset_2: Optional["OffsetInput"] = Field(alias=str("offset2"), default=None)
    offset_3: Optional["OffsetInput"] = Field(alias=str("offset3"), default=None)
    offset_4: Optional["OffsetInput"] = Field(alias=str("offset4"), default=None)
    exposures_per_offset: Optional[Any] = Field(
        alias=str("exposuresPerOffset"), default=None
    )
    "Number of consecutive science exposures to collect in one filter at each\noffset position before moving on to the next position.  Defaults to 1 on\ncreation.  If absent on update, the current value is kept, unless switching\nfrom another variant, in which case it is reset to 1."


class GmosNorthImagingFilterInput(BaseModel):
    """Defines the GMOS North filter to use along with its exposure time mode.  If the
    exposure time mode is not specified, it is taken from the observation's
    requirements."""

    filter_: GmosNorthFilter = Field(alias=str("filter"))
    exposure_time_mode: Optional["ExposureTimeModeInput"] = Field(
        alias=str("exposureTimeMode"), default=None
    )


class GoaPropertiesInput(BaseModel):
    """Gemini Observatory Archive properties creation and editing input for a
    particular program."""

    proprietary_months: Optional[Any] = Field(
        alias=str("proprietaryMonths"), default=None
    )
    "How many months to withhold public access to the data.  This property is\napplicable to science programs, defaults to the proprietary period associated\nwith the Call for Proposals if any; 0 months otherwise."
    should_notify: Optional[bool] = Field(alias=str("shouldNotify"), default=None)
    "Whether the PI wishes to be notified when new data are received. This property\nis applicable to science programs and defaults to true."
    private_header: Optional[bool] = Field(alias=str("privateHeader"), default=None)
    "Whether the header (as well as the data itself) should remain private.  This\nproperty is applicable to science programs and defaults to false."


class GroupConstraintViolationInput(BaseModel):
    """A violation of a group's constraints to waive, identified as
    `GroupConstraintViolation` identifies it: its kind and where in the group it
    happened.  `element` is required for `ORDER`, `MINIMUM_INTERVAL`,
    `MAXIMUM_INTERVAL` and `REJECTED_ELEMENT`, and `night` for `SAME_NIGHT`,
    `OBSERVATIONS_PER_NIGHT_MINIMUM` and `OBSERVATIONS_PER_NIGHT_MAXIMUM`.  Other
    kinds can't be waived."""

    code: GroupConstraintViolationCode
    element: Optional["GroupElementInput"] = None
    night: Optional["ObservingNightInput"] = None


class ObservingNightInput(BaseModel):
    """An observing night at a site, as `ObservingNight` describes it."""

    site: Site
    date: Any


class WaiveGroupConstraintInput(BaseModel):
    group_id: Any = Field(alias=str("groupId"))
    "The group whose violation is accepted."
    violation: "GroupConstraintViolationInput"
    "The violation accepted."
    reason: Optional[Any] = None
    "Why the violation is accepted, recorded with the waiver."


class RevokeGroupConstraintWaiverInput(BaseModel):
    waiver_id: Any = Field(alias=str("waiverId"))
    "The waiver to revoke.  It must not have been revoked already."
    reason: Optional[Any] = None
    "Why the waiver is revoked, recorded with it."


class WhereEqGroupStandingStatus(BaseModel):
    """Filters on equality (or not) of a group standing status and the supplied
    criteria.  All supplied criteria must match, but usually only one is selected."""

    eq: Optional[GroupStandingStatus] = Field(alias=str("EQ"), default=None)
    "Matches if the status is exactly the supplied value."
    neq: Optional[GroupStandingStatus] = Field(alias=str("NEQ"), default=None)
    "Matches if the status is not the supplied value."
    in_: Optional[list[GroupStandingStatus]] = Field(alias=str("IN"), default=None)
    "Matches if the status is any of the supplied options."
    nin: Optional[list[GroupStandingStatus]] = Field(alias=str("NIN"), default=None)
    "Matches if the status is none of the supplied values."


class WhereCalculatedGroupStanding(BaseModel):
    """Matches a group standing.  The status alone matches the value last
    calculated, which may be out of date while a recalculation is pending.  To
    match only up-to-date standings, also match `calculationState` `READY`."""

    calculation_state: Optional["WhereOrderCalculationState"] = Field(
        alias=str("calculationState"), default=None
    )
    "Matches the current state of the background calculation."
    status: Optional["WhereEqGroupStandingStatus"] = None
    "Matches the standing status."


class GroupElementInput(BaseModel):
    """A group element identifier. Exactly one of groupId and observationId must be provided."""

    group_id: Optional[Any] = Field(alias=str("groupId"), default=None)
    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)


class GroupConstraintsInput(BaseModel):
    """What a group requires of its elements, as `GroupConstraints` describes.
    Exactly one of the fields must be given."""

    and_: Optional["AndGroupConstraintsInput"] = Field(alias=str("and"), default=None)
    "An AND group, which requires all of its elements."
    or_: Optional["OrGroupConstraintsInput"] = Field(alias=str("or"), default=None)
    "An OR group, which requires some number of its elements."


class AndGroupConstraintsInput(BaseModel):
    """An AND group's constraints, as in `AndGroupConstraints`.  A field left out is
    unchanged when editing an AND group, and otherwise takes its default: false,
    or null (no constraint)."""

    ordered: Optional[bool] = None
    "If true, elements will be observed in order."
    minimum_interval: Optional["TimeSpanInput"] = Field(
        alias=str("minimumInterval"), default=None
    )
    "If specified, elements will be separated by at least `minimumInterval`.  It\nmay not exceed `maximumInterval`."
    maximum_interval: Optional["TimeSpanInput"] = Field(
        alias=str("maximumInterval"), default=None
    )
    "If specified, elements will be separated by at most `maximumInterval`.\nMutually exclusive with `sameNight`."
    strict_intervals: Optional[bool] = Field(alias=str("strictIntervals"), default=None)
    "If true, a violation of the minimum or maximum interval makes the group\nunschedulable until it is waived.  If false, the violation is permitted and\nthe group carries on.  A change applies to the violations that have already\nhappened: turning it on makes every permitted interval violation that isn't\nwaived count against the group, and turning it off permits them."
    same_night: Optional[bool] = Field(alias=str("sameNight"), default=None)
    "If true, all observations in this group must be scheduled on the same night.\nMutually exclusive with `maximumInterval` and the per-night limits."
    minimum_observations_per_night: Optional[Any] = Field(
        alias=str("minimumObservationsPerNight"), default=None
    )
    "On any night when at least one of the group's observations completes, at\nleast this many must complete that night.  Null means no minimum.  A group\nwith either per-night limit may contain only observations (and the\nper-observation calibration groups the ODB creates).  Mutually exclusive with\n`sameNight`."
    maximum_observations_per_night: Optional[Any] = Field(
        alias=str("maximumObservationsPerNight"), default=None
    )
    "No more than this many of the group's observations may complete on any one\nnight.  Null means no maximum.  May not be less than\n`minimumObservationsPerNight`.  Mutually exclusive with `sameNight`."


class OrGroupConstraintsInput(BaseModel):
    """An OR group's constraints, as in `OrGroupConstraints`."""

    minimum_required: Any = Field(alias=str("minimumRequired"))
    "How many of the group's elements must be observed.  For a non-empty group it\nmay not exceed the number of elements the group already has; an empty group\naccepts any value, which is lowered to the number of its first elements when\nthey are added.  It is lowered automatically if elements are later removed,\nbut is left alone once the group is empty."


class GroupPropertiesInput(BaseModel):
    name: Optional[Any] = None
    "Group name (optional)."
    description: Optional[Any] = None
    "Group description (optional)."
    constraints: Optional["GroupConstraintsInput"] = None
    "What the group requires of its elements: `and` for an AND group, `or` for\nan OR group.  When creating a group, it is an AND group with the default\nsettings unless this says otherwise.  When editing, the fields given change\nas usual if the group is already of that type; otherwise the group becomes\nthat type, dropping its old type's settings and starting from the new\ntype's defaults plus the fields given.  It cannot be set to null."
    parent_group: Optional[Any] = Field(alias=str("parentGroup"), default=None)
    "Parent group (optional). If specified then parent index must also be specified."
    parent_group_index: Optional[Any] = Field(
        alias=str("parentGroupIndex"), default=None
    )
    "Parent index. If unspecified then the element will appear first in the program or parent group (if specified). Cannot be set to null."
    existence: Optional[Existence] = None
    "Existence. Defaults to 'present' on creation. Change this value to delete a group (must be empty)."


class CreateGroupInput(BaseModel):
    """Group creation parameters.  One of programId, programReference or
    proposalReference is required. (If two or more are provided, they must refer to
    the same program.)"""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    set_: Optional["GroupPropertiesInput"] = Field(alias=str("SET"), default=None)
    initial_contents: Optional[list[Optional["GroupElementInput"]]] = Field(
        alias=str("initialContents"), default=None
    )
    "Group elements specified here, if any, will be moved into the created group in the specified order."


class AltairInput(BaseModel):
    """Altair configuration creation and editing parameters. The value replaces the
    observation's entire Altair configuration."""

    mode: AltairMode
    "The Altair guiding mode."
    field_lens: Optional[FieldLens] = Field(alias=str("fieldLens"), default=None)
    "Overrides the automatic field lens choice. Omit (or assign null) for AUTO, in\nwhich case the field lens follows the guide star separation. The LGS modes\nalways use the field lens, so OUT is rejected for them."
    cass_rotator: Optional[CassRotator] = Field(
        alias=str("cassRotator"), default=CassRotator.FOLLOWING
    )
    "The cassegrain rotator tracking mode used while observing behind Altair."
    nd_filter: Optional[AltairNdFilter] = Field(
        alias=str("ndFilter"), default=AltairNdFilter.OUT
    )
    "The Altair neutral density filter position."


class ScorpioLongSlitInput(BaseModel):
    """Edit or create SCORPIO Long Slit configuration.  Each channel exposure time mode
    must be time and count.  The g and r channels share a detector controller and
    must have the same exposure time and count, and so must i and z.  A channel
    that is not specified on create takes the exposure time mode of the channel it
    shares a controller with, or of the observation's science requirements when
    neither is specified."""

    fpu: Optional[ScorpioFpu] = None
    "The long slit.  Required on create.  It cannot be unset with a null value."
    channel_selection: Optional[ScorpioChannelSelection] = Field(
        alias=str("channelSelection"), default=None
    )
    "The arms used for science.  Only VIS_ONLY is currently supported, and it is\nthe value used when skipped.  It cannot be unset with a null value."
    g: Optional["ExposureTimeModeInput"] = None
    "Exposure time mode of the g channel.  It cannot be unset with a null value."
    r: Optional["ExposureTimeModeInput"] = None
    "Exposure time mode of the r channel.  It cannot be unset with a null value."
    i: Optional["ExposureTimeModeInput"] = None
    "Exposure time mode of the i channel.  It cannot be unset with a null value."
    z: Optional["ExposureTimeModeInput"] = None
    "Exposure time mode of the z channel.  It cannot be unset with a null value."
    explicit_telescope_configs: Optional["SlitTelescopeConfigsInput"] = Field(
        alias=str("explicitTelescopeConfigs"), default=None
    )
    "Explicit telescope configs. May be unset by assigning a null value, or ignored by skipping."
    repeats: Optional[Any] = None
    "Number of passes over the telescope configs (nod-and-read).  Defaults to 1\nwhen skipped on create.  It cannot be unset with a null value."


class ScorpioImagingInput(BaseModel):
    """Edit or create SCORPIO Imaging configuration.  Each channel exposure time mode
    must be time and count.  The g and r channels share a detector controller and
    must have the same exposure time and count, and so must i and z.  A channel
    that is not specified on create takes the exposure time mode of the channel it
    shares a controller with, or of the observation's science requirements when
    neither is specified."""

    channel_selection: Optional[ScorpioChannelSelection] = Field(
        alias=str("channelSelection"), default=None
    )
    "The arms used for science.  Only VIS_ONLY is currently supported, and it is\nthe value used when skipped.  It cannot be unset with a null value."
    step_count: Optional[Any] = Field(alias=str("stepCount"), default=None)
    "Number of science object steps, one at each offset.  Defaults to 1 on create.\nIt cannot be unset with a null value."
    g: Optional["ExposureTimeModeInput"] = None
    "Exposure time mode of the g channel.  It cannot be unset with a null value."
    r: Optional["ExposureTimeModeInput"] = None
    "Exposure time mode of the r channel.  It cannot be unset with a null value."
    i: Optional["ExposureTimeModeInput"] = None
    "Exposure time mode of the i channel.  It cannot be unset with a null value."
    z: Optional["ExposureTimeModeInput"] = None
    "Exposure time mode of the z channel.  It cannot be unset with a null value."
    pattern: Optional["ImagingPatternInput"] = None
    "Where the telescope is positioned for each step, and in which order object\nand sky positions are taken.  The pattern is replaced as a whole.  Defaults\nto object steps with no offsets on creation.  If absent on update, the\ncurrent pattern is kept.  It cannot be unset with a null value."
    round_up: Optional[bool] = Field(alias=str("roundUp"), default=None)
    "Whether every repetition of the pattern is completed.  Defaults to false on\ncreation.  If absent on update, the current value is kept.  It cannot be\nunset with a null value."


class ImagingScienceRequirementsInput(BaseModel):
    """Edit or create imaging science requirements"""

    minimum_fov: Optional["AngleInput"] = Field(alias=str("minimumFov"), default=None)
    "minimumFov, which may be unset by assigning a null value, or ignored by\nskipping it altogether."
    narrow_filters: Optional[bool] = Field(alias=str("narrowFilters"), default=None)
    "narrowFilters, which may be unset by assigning a null value, or ignored by\nskipping it altogether."
    broad_filters: Optional[bool] = Field(alias=str("broadFilters"), default=None)
    "broadFilters, which may be unset by assigning a null value, or ignored by\nskipping it altogether."
    combined_filters: Optional[bool] = Field(alias=str("combinedFilters"), default=None)
    "combinedFilters, which may be unset by assigning a null value, or ignored by\nskipping it altogether."


class TooTriggerEditInput(BaseModel):
    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    "If provided, only edits for triggers in this program are delivered."
    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    "If provided, only edits for triggers on this observation are delivered."
    too_trigger_id: Optional[Any] = Field(alias=str("tooTriggerId"), default=None)
    "If provided, only edits for this specific trigger are delivered."
    too_activation: Optional["WhereOrderTooActivation"] = Field(
        alias=str("tooActivation"), default=None
    )
    "If provided, only edits for triggers requested at a matching activation are\ndelivered.  Ordered, so `EQ: INTERRRUPTING` follows just the requests that\ncannot wait for the ordinary queue.  Matched against the activation the\ntrigger carries, which is fixed when it is created -- so a supersession\nreports the predecessor's own activation on its closing event, not the\nsuccessor's."


class DeclineTooTriggerInput(BaseModel):
    too_trigger_id: Any = Field(alias=str("tooTriggerId"))
    "The trigger to decline."
    reason: Optional[Any] = None
    "Optional reason recorded with the decision."


class WhereOrderTooTriggerId(BaseModel):
    """Filters on equality or order comparisons of the TooTriggerId property.  All
    supplied criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderTooTriggerStatus(BaseModel):
    """Filters on equality or order comparisons of the TooTriggerStatus property.  Order
    follows the lifecycle declaration: REQUESTED < ACCEPTED < DECLINED < WITHDRAWN <
    SUPERSEDED,
    so `GTE: REQUESTED` matches every status."""

    eq: Optional[TooTriggerStatus] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[TooTriggerStatus] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[TooTriggerStatus]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[TooTriggerStatus]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[TooTriggerStatus] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[TooTriggerStatus] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[TooTriggerStatus] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[TooTriggerStatus] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderTooActivation(BaseModel):
    """Filters on equality or order comparisons of the TooActivation property.  Order
    follows the declaration NONE < RAPID < INTERRUPTING, so `GTE: RAPID` matches the
    activations that cannot wait for the ordinary queue.  Note that only
    INTERRUPTING may displace work already under way; RAPID is observed as soon as
    possible but takes its turn."""

    eq: Optional[TooActivation] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[TooActivation] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[TooActivation]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[TooActivation]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[TooActivation] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[TooActivation] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[TooActivation] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[TooActivation] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereTooTrigger(BaseModel):
    and_: Optional[list["WhereTooTrigger"]] = Field(alias=str("AND"), default=None)
    "A list of nested trigger filters that all must match."
    or_: Optional[list["WhereTooTrigger"]] = Field(alias=str("OR"), default=None)
    "A list of nested trigger filters where any one match causes the group to match."
    not_: Optional["WhereTooTrigger"] = Field(alias=str("NOT"), default=None)
    "A nested trigger filter that must not match."
    id: Optional["WhereOrderTooTriggerId"] = None
    "Matches the trigger id."
    observation_id: Optional["WhereOrderObservationId"] = Field(
        alias=str("observationId"), default=None
    )
    "Matches the observation id."
    program_id: Optional["WhereOrderProgramId"] = Field(
        alias=str("programId"), default=None
    )
    "Matches the program id (e.g. all triggers for one or more programs)."
    status: Optional["WhereOrderTooTriggerStatus"] = None
    "Matches the trigger status."
    too_activation: Optional["WhereOrderTooActivation"] = Field(
        alias=str("tooActivation"), default=None
    )
    "Matches the activation the trigger was requested at.  Ordered, so\n`EQ: INTERRUPTING` selects the requests that cannot wait for the ordinary queue."
    requested_at: Optional["WhereOrderTimestamp"] = Field(
        alias=str("requestedAt"), default=None
    )
    "Matches the request (creation) time."
    requested_by: Optional["WhereUser"] = Field(alias=str("requestedBy"), default=None)
    "Matches the requesting user."
    updated_at: Optional["WhereOrderTimestamp"] = Field(
        alias=str("updatedAt"), default=None
    )
    "Matches the last-modification time."


class WhereTooTriggerChronicleEntry(BaseModel):
    """Allows filtering of TooTriggerChronicleEntry (see Query -> tooTriggerChronicleEntries)
    based on a number of criteria."""

    and_: Optional[list["WhereTooTriggerChronicleEntry"]] = Field(
        alias=str("AND"), default=None
    )
    "A list of nested filters that all must match."
    or_: Optional[list["WhereTooTriggerChronicleEntry"]] = Field(
        alias=str("OR"), default=None
    )
    "A list of nested filters where any one match causes the group to match."
    not_: Optional["WhereTooTriggerChronicleEntry"] = Field(
        alias=str("NOT"), default=None
    )
    "A nested filter that must not match."
    id: Optional["WhereOrderChronicleId"] = None
    "Matches the chronicle entry id."
    user: Optional["WhereUser"] = None
    "Matches the acting user."
    operation: Optional["WhereEqDatabaseOperation"] = None
    "Matches the database operation."
    timestamp: Optional["WhereOrderTimestamp"] = None
    "Matches the transaction timestamp."
    too_trigger: Optional["WhereOrderTooTriggerId"] = Field(
        alias=str("tooTrigger"), default=None
    )
    "Matches the trigger id."
    mod_observation_id: Optional["WhereBoolean"] = Field(
        alias=str("modObservationId"), default=None
    )
    mod_program_id: Optional["WhereBoolean"] = Field(
        alias=str("modProgramId"), default=None
    )
    mod_status: Optional["WhereBoolean"] = Field(alias=str("modStatus"), default=None)
    mod_resolution_reason: Optional["WhereBoolean"] = Field(
        alias=str("modResolutionReason"), default=None
    )
    mod_too_activation: Optional["WhereBoolean"] = Field(
        alias=str("modTooActivation"), default=None
    )
    mod_supersedes: Optional["WhereBoolean"] = Field(
        alias=str("modSupersedes"), default=None
    )


class CreateConfigurationRequestInput(BaseModel):
    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    set_: Optional["ConfigurationRequestProperties"] = Field(
        alias=str("SET"), default=None
    )


class TacFeedbackInput(BaseModel):
    """The TAC feedback input of a time accounting category.  When the category has no
    feedback yet for the program, the decision and ranking are required.
    Otherwise, omitted fields keep their existing values.  The decision, ranking
    and recommended times may not be set to null.  Comments are optional, and
    setting them to null removes any existing comments."""

    time_accounting_category: TimeAccountingCategory = Field(
        alias=str("timeAccountingCategory")
    )
    decision: Optional[TacPartnerDecision] = None
    ranking: Optional[Any] = None
    recommended_times: Optional[list["TacRecommendedTimeInput"]] = Field(
        alias=str("recommendedTimes"), default=None
    )
    "The time recommended for each science band.  Each band may appear at most\nonce.  When supplied, the list (even an empty one) replaces all existing\nrecommended times.  When omitted, existing recommended times are kept, or\nnone are recorded for new feedback.\n\nEach recommended time is stored with the program's allocation for the\ncategory and band.  Setting a recommended time also sets the allocated\nduration to the same time, and removing a recommended time removes the\nallocation."
    comments: Optional[Any] = None


class DeleteTacFeedbackInput(BaseModel):
    """Deletes the TAC feedback of a single time accounting category for a program.
    One of programId, programReference or proposalReference is required. (If two
    or more are provided, they must refer to the same program.)"""

    program_id: Optional[Any] = Field(alias=str("programId"), default=None)
    proposal_reference: Optional[Any] = Field(
        alias=str("proposalReference"), default=None
    )
    program_reference: Optional[Any] = Field(
        alias=str("programReference"), default=None
    )
    time_accounting_category: TimeAccountingCategory = Field(
        alias=str("timeAccountingCategory")
    )
    "The time accounting category whose TAC feedback should be deleted."


class TacRecommendedTimeInput(BaseModel):
    """The time recommended by a TAC for a science band."""

    band: ScienceBand
    "The science band for which the time is recommended."
    time: "TimeSpanInput"
    "The time recommended for this band, which must be positive."


class TimeChargeCorrectionInput(BaseModel):
    """Describes a manual correction to time accounting calculations."""

    charge_class: ChargeClass = Field(alias=str("chargeClass"))
    "The charge class to be corrected."
    op: TimeChargeCorrectionOp
    "The operation (add or subtract) to perform."
    amount: "TimeSpanInput"
    "The amount of time to add or subtract (respecting the min and max time span)."
    comment: Optional[str] = None
    "Optional justification for the correction."


class TimeSpanInput(BaseModel):
    """Equivalent time amount in several unit options (exactly one must be specified)"""

    microseconds: Optional[Any] = None
    "TimeSpan in µs"
    milliseconds: Optional[Any] = None
    "TimeSpan in ms"
    seconds: Optional[Any] = None
    "TimeSpan in seconds"
    minutes: Optional[Any] = None
    "TimeSpan in minutes"
    hours: Optional[Any] = None
    "TimeSpan in hours"
    iso: Optional[str] = None
    "TimeSpan as an ISO-8601 string"


class UnlinkUserInput(BaseModel):
    program_user_id: Any = Field(alias=str("programUserId"))
    "The program user to unlink the user from."


class UserProfileInput(BaseModel):
    given_name: Optional[str] = Field(alias=str("givenName"), default=None)
    family_name: Optional[str] = Field(alias=str("familyName"), default=None)
    credit_name: Optional[str] = Field(alias=str("creditName"), default=None)
    email: Optional[str] = None


class WhereAngle(BaseModel):
    and_: Optional[list["WhereAngle"]] = Field(alias=str("AND"), default=None)
    or_: Optional[list["WhereAngle"]] = Field(alias=str("OR"), default=None)
    not_: Optional["WhereAngle"] = Field(alias=str("NOT"), default=None)
    microarcseconds: Optional["WhereOrderLong"] = None
    microseconds: Optional["WhereOrderBigDecimal"] = None
    milliarcseconds: Optional["WhereOrderBigDecimal"] = None
    milliseconds: Optional["WhereOrderBigDecimal"] = None
    arcseconds: Optional["WhereOrderBigDecimal"] = None
    seconds: Optional["WhereOrderBigDecimal"] = None
    arcminutes: Optional["WhereOrderBigDecimal"] = None
    minutes: Optional["WhereOrderBigDecimal"] = None
    degrees: Optional["WhereOrderBigDecimal"] = None
    hours: Optional["WhereOrderBigDecimal"] = None


class WhereBoolean(BaseModel):
    eq: Optional[bool] = Field(alias=str("EQ"), default=None)
    "Matches if the boolean is the provided value."


class WhereOptionBoolean(BaseModel):
    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "Matches if the value is not defined."
    eq: Optional[bool] = Field(alias=str("EQ"), default=None)
    "Matches if the boolean is the provided value."


class WhereCallForProposals(BaseModel):
    and_: Optional[list["WhereCallForProposals"]] = Field(
        alias=str("AND"), default=None
    )
    "A list of nested call for proposals filters that all must match in order for\nthe AND group as a whole to match."
    or_: Optional[list["WhereCallForProposals"]] = Field(alias=str("OR"), default=None)
    "A list of nested call for proposals filters where any one match causes the\nentire OR group as a whole to match."
    not_: Optional["WhereCallForProposals"] = Field(alias=str("NOT"), default=None)
    "A nested call for proposals filter that must not match in order for the NOT\nitself to match."
    id: Optional["WhereOrderCallForProposalsId"] = None
    "Matches the call for propsals id."
    semester: Optional["WhereOrderSemester"] = None
    "Matches the call for proposals semester."
    active_start: Optional["WhereOrderDate"] = Field(
        alias=str("activeStart"), default=None
    )
    "Matches the active period start."
    active_end: Optional["WhereOrderDate"] = Field(alias=str("activeEnd"), default=None)
    "Matches the active period end."
    is_open: Optional["WhereBoolean"] = Field(alias=str("isOpen"), default=None)
    "Matches whether the call is still open for some partner."
    observatory: Optional["WhereObservatoryEq"] = None
    "Matches the observatory for which proposals are solicited."
    gemini: Optional["WhereGeminiCallProperties"] = None
    "Matches Gemini-specific call properties."


class WhereObservatoryEq(BaseModel):
    """Filters on equality of the observatory.  All supplied criteria must match, but
    usually only one is selected.  E.g., 'EQ: GEMINI'"""

    eq: Optional[Observatory] = Field(alias=str("EQ"), default=None)
    "Matches if the observatory is exactly the supplied value."
    neq: Optional[Observatory] = Field(alias=str("NEQ"), default=None)
    "Matches if the observatory is not the supplied value."
    in_: Optional[list[Observatory]] = Field(alias=str("IN"), default=None)
    "Matches if the observatory is any of the supplied options."
    nin: Optional[list[Observatory]] = Field(alias=str("NIN"), default=None)
    "Matches if the observatory is none of the supplied values."


class WhereGeminiCallProperties(BaseModel):
    """Gemini-specific call for proposals filter options. All specified items must
    match.  Only Gemini calls can match a `WhereGeminiCallProperties` filter."""

    type_: Optional["WhereEqGeminiCallForProposalsType"] = Field(
        alias=str("type"), default=None
    )
    "Matches the call for proposals type."
    allows_non_partner_pi: Optional["WhereBoolean"] = Field(
        alias=str("allowsNonPartnerPi"), default=None
    )
    "Matches whether non-partner PIs may participate."


class WhereAttachment(BaseModel):
    """Attachment filter options. All specified items must match."""

    and_: Optional[list["WhereAttachment"]] = Field(alias=str("AND"), default=None)
    "A list of nested attachment filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereAttachment"]] = Field(alias=str("OR"), default=None)
    "A list of nested attachment filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereAttachment"] = Field(alias=str("NOT"), default=None)
    "A nested attachment filter that must not match in order for the NOT itself to match."
    id: Optional["WhereOrderAttachmentId"] = None
    "Matches the attachment ID."
    file_name: Optional["WhereString"] = Field(alias=str("fileName"), default=None)
    "Matches the attachment file name."
    mask_name: Optional["WhereOptionString"] = Field(
        alias=str("maskName"), default=None
    )
    "Matches the mask name, which is null for attachments that are not MOS masks."
    description: Optional["WhereOptionString"] = None
    "Matches the description."
    attachment_type: Optional["WhereAttachmentType"] = Field(
        alias=str("attachmentType"), default=None
    )
    "Matches the attachment type"
    checked: Optional[bool] = None
    "Matches whether the attachment has been checked or not"
    program: Optional["WhereProgram"] = None
    "Matches the program containing the attachment."


class WhereAttachmentType(BaseModel):
    """Filters on equality of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'EQ: FINDER'"""

    eq: Optional[AttachmentType] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[AttachmentType] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[AttachmentType]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[AttachmentType]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereOrderAttachmentId(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereDataset(BaseModel):
    """Dataset filter options.  All specified items must match."""

    and_: Optional[list["WhereDataset"]] = Field(alias=str("AND"), default=None)
    "A list of nested dataset filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereDataset"]] = Field(alias=str("OR"), default=None)
    "A list of nested dataset filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereDataset"] = Field(alias=str("NOT"), default=None)
    "A nested dataset filter that must not match in order for the NOT itself to match."
    id: Optional["WhereOrderDatasetId"] = None
    "Matches indicated dataset(s)."
    reference: Optional["WhereDatasetReference"] = None
    "Matches the dataset reference, if any."
    observation: Optional["WhereObservation"] = None
    "Matches all datasets associated with the observation."
    program: Optional["WhereProgram"] = None
    "Matches all datasets associated with the program."
    step_id: Optional["WhereEqStepId"] = Field(alias=str("stepId"), default=None)
    "Matches all datasets associated with the step."
    index: Optional["WhereOrderPosInt"] = None
    "Matches the particular dataset index within the step."
    filename: Optional["WhereString"] = None
    "Matches the dataset file name."
    qa_state: Optional["WhereOptionEqQaState"] = Field(
        alias=str("qaState"), default=None
    )
    "Matches the dataset QA state."
    comment: Optional["WhereOptionString"] = None
    "Matches the dataset comment."
    is_written: Optional["WhereBoolean"] = Field(alias=str("isWritten"), default=None)
    "If `true`, matches when the dataset has been written (or not). In particular, a dataset\nis considered written when a corresponding `END_WRITE` dataset event has been\nrecieved."
    start: Optional["WhereOptionOrderTimestamp"] = None
    "Matches the start of the dataset time interval, which is not defined until the\ndataset collection has started."
    end: Optional["WhereOptionOrderTimestamp"] = None
    "Matches the end of the dataset time interval, which is not defined until the\ndataset collection has finished."


class WhereDatasetReference(BaseModel):
    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "Matches if the dataset reference is not defined."
    label: Optional["WhereString"] = None
    "Matches the dataset reference label."
    observation: Optional["WhereObservationReference"] = None
    "Matches the observation reference."
    step_index: Optional["WhereOrderPosInt"] = Field(
        alias=str("stepIndex"), default=None
    )
    "Matches the step index."
    exposure_index: Optional["WhereOrderPosInt"] = Field(
        alias=str("exposureIndex"), default=None
    )
    "Matches the exposure index."


class WhereEqGeminiCallForProposalsType(BaseModel):
    """Filters on equality (or not) of the call for proposals type.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[GeminiCallForProposalsType] = Field(alias=str("EQ"), default=None)
    "Matches if the call for proposals type is exactly the supplied value."
    neq: Optional[GeminiCallForProposalsType] = Field(alias=str("NEQ"), default=None)
    "Matches if the call for proposals type is not the supplied value."
    in_: Optional[list[GeminiCallForProposalsType]] = Field(
        alias=str("IN"), default=None
    )
    "Matches if the call for proposals type is any of the supplied options."
    nin: Optional[list[GeminiCallForProposalsType]] = Field(
        alias=str("NIN"), default=None
    )
    "Matches if the call for proposals type is none of the supplied values."


class WhereEqDatabaseOperation(BaseModel):
    """Filters on equality (or not) of the database operation.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[DatabaseOperation] = Field(alias=str("EQ"), default=None)
    "Matches if the database operation is exactly the supplied value."
    neq: Optional[DatabaseOperation] = Field(alias=str("NEQ"), default=None)
    "Matches if the database operation is not the supplied value."
    in_: Optional[list[DatabaseOperation]] = Field(alias=str("IN"), default=None)
    "Matches if the database operation is any of the supplied options."
    nin: Optional[list[DatabaseOperation]] = Field(alias=str("NIN"), default=None)
    "Matches if the database operation is none of the supplied values."


class WhereOptionEqEducationalStatus(BaseModel):
    """Filters on equality (or not) of the user educational status and the supplied
    criteria. All supplied criteria must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the QaState is not defined. When `false` matches if the QaState is defined."
    eq: Optional[EducationalStatus] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[EducationalStatus] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[EducationalStatus]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[EducationalStatus]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereEqExecutionEventType(BaseModel):
    eq: Optional[ExecutionEventType] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[ExecutionEventType] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[ExecutionEventType]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[ExecutionEventType]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereOptionEqGender(BaseModel):
    """Filters on equality (or not) of the user reported geender and the supplied
    criteria. All supplied criteria must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the QaState is not defined. When `false` matches if the QaState is defined."
    eq: Optional[Gender] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Gender] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Gender]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Gender]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereOptionEqInstrument(BaseModel):
    """Filters on equality (or not) of the instrument. All supplied criteria must
    match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the instrument is not defined. When `false` matches if\nthe instrument is defined."
    eq: Optional[Instrument] = Field(alias=str("EQ"), default=None)
    "Matches if the instrument is exactly the supplied value."
    neq: Optional[Instrument] = Field(alias=str("NEQ"), default=None)
    "Matches if the instrument is not the supplied value."
    in_: Optional[list[Instrument]] = Field(alias=str("IN"), default=None)
    "Matches if the instrument is any of the supplied options."
    nin: Optional[list[Instrument]] = Field(alias=str("NIN"), default=None)
    "Matches if the instrument is none of the supplied values."


class WhereOptionEqObservingModeType(BaseModel):
    """Filters on equality (or not) of the observing mode type. All supplied criteria
    must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the observing mode type is not defined. When `false`\nmatches if the observing mode type is defined."
    eq: Optional[ObservingModeType] = Field(alias=str("EQ"), default=None)
    "Matches if the observing mode type is exactly the supplied value."
    neq: Optional[ObservingModeType] = Field(alias=str("NEQ"), default=None)
    "Matches if the observing mode type is not the supplied value."
    in_: Optional[list[ObservingModeType]] = Field(alias=str("IN"), default=None)
    "Matches if the observing mode type is any of the supplied options."
    nin: Optional[list[ObservingModeType]] = Field(alias=str("NIN"), default=None)
    "Matches if the observing mode type is none of the supplied values."


class WhereEqPartner(BaseModel):
    """Filters on equality (or not) of the property value and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "Foo"' will match when the property value is "FOO"."""

    eq: Optional[Partner] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Partner] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Partner]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Partner]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereEqPartnerLinkType(BaseModel):
    """Filters on equality (or not) of the partner link type. All supplied criteria
    must match, but usually only one is selected."""

    eq: Optional[PartnerLinkType] = Field(alias=str("EQ"), default=None)
    "Matches if the partner link type is exactly the supplied value."
    neq: Optional[PartnerLinkType] = Field(alias=str("NEQ"), default=None)
    "Matches if the partner link type is not the supplied value."
    in_: Optional[list[PartnerLinkType]] = Field(alias=str("IN"), default=None)
    "Matches if the partner link type is any of the supplied options."
    nin: Optional[list[PartnerLinkType]] = Field(alias=str("NIN"), default=None)
    "Matches if the partner link type is none of the supplied values."


class WhereEqProgramUserRole(BaseModel):
    """Filters on equality (or not) of the program user role type and the supplied
    criteria. All supplied criteria must match, but usually only one is selected."""

    eq: Optional[ProgramUserRole] = Field(alias=str("EQ"), default=None)
    "Matches if the role is exactly the supplied value."
    neq: Optional[ProgramUserRole] = Field(alias=str("NEQ"), default=None)
    "Matches if the role is not the supplied value."
    in_: Optional[list[ProgramUserRole]] = Field(alias=str("IN"), default=None)
    "Matches if the role is any of the supplied options."
    nin: Optional[list[ProgramUserRole]] = Field(alias=str("NIN"), default=None)
    "Matches if the role is none of the supplied values."


class WhereEqProgramType(BaseModel):
    """Filters on equality (or not) of the program type and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "CALIBRATION"' will match when the type is "CALIBRATION"."""

    eq: Optional[ProgramType] = Field(alias=str("EQ"), default=None)
    "Matches if the program type is exactly the supplied value."
    neq: Optional[ProgramType] = Field(alias=str("NEQ"), default=None)
    "Matches if the program type is not the supplied value."
    in_: Optional[list[ProgramType]] = Field(alias=str("IN"), default=None)
    "Matches if the program type is any of the supplied options."
    nin: Optional[list[ProgramType]] = Field(alias=str("NIN"), default=None)
    "Matches if the program type is none of the supplied values."


class WhereEqProgramStatus(BaseModel):
    """Filters on equality of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'EQ: "SUBMITTED'"""

    eq: Optional[ProgramStatus] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[ProgramStatus] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[ProgramStatus]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[ProgramStatus]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereEqProposalStatus(BaseModel):
    eq: Optional[ProposalStatus] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[ProposalStatus] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[ProposalStatus]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[ProposalStatus]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereEqSite(BaseModel):
    """Filters on equality (or not) of the site property. All supplied criteria must
    match, but usually only one is selected."""

    eq: Optional[Site] = Field(alias=str("EQ"), default=None)
    "Matches if the site is exactly the supplied value."
    neq: Optional[Site] = Field(alias=str("NEQ"), default=None)
    "Matches if the site is not the supplied value."
    in_: Optional[list[Site]] = Field(alias=str("IN"), default=None)
    "Matches if the site is any of the supplied options."
    nin: Optional[list[Site]] = Field(alias=str("NIN"), default=None)
    "Matches if the site is none of the supplied values."


class WhereOptionEqSite(BaseModel):
    """Filters on equality of an optional site property.  All supplied criteria must
    match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the site is not defined. When `false` matches if the\nsite role is defined."
    eq: Optional[Site] = Field(alias=str("EQ"), default=None)
    "Matches if the site is exactly the supplied value."
    neq: Optional[Site] = Field(alias=str("NEQ"), default=None)
    "Matches if the site is not the supplied value."
    in_: Optional[list[Site]] = Field(alias=str("IN"), default=None)
    "Matches if the site is any of the supplied options."
    nin: Optional[list[Site]] = Field(alias=str("NIN"), default=None)
    "Matches if the site is none of the supplied values."


class WhereEqStepId(BaseModel):
    """Filters on equality (or not) of the property value and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "Foo"' will match when the property value is "FOO"."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereEqTooActivation(BaseModel):
    """Filters on equality (or not) of the property value and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "Foo"' will match when the property value is "FOO"."""

    eq: Optional[TooActivation] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[TooActivation] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[TooActivation]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[TooActivation]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereEqUnchargedTimeCategory(BaseModel):
    """Filters on equality (or not) of the category and the supplied criteria.  All
    supplied criteria must match, but usually only one is selected."""

    eq: Optional[UnchargedTimeCategory] = Field(alias=str("EQ"), default=None)
    "Matches if the category is exactly the supplied value."
    neq: Optional[UnchargedTimeCategory] = Field(alias=str("NEQ"), default=None)
    "Matches if the category is not the supplied value."
    in_: Optional[list[UnchargedTimeCategory]] = Field(alias=str("IN"), default=None)
    "Matches if the category is any of the supplied options."
    nin: Optional[list[UnchargedTimeCategory]] = Field(alias=str("NIN"), default=None)
    "Matches if the category is none of the supplied values."


class WhereEqUserType(BaseModel):
    """Filters on equality (or not) of the user type value and the supplied criteria.
    All supplied criteria must match, but usually only one is selected."""

    eq: Optional[UserType] = Field(alias=str("EQ"), default=None)
    "Matches if the user type is exactly the supplied value."
    neq: Optional[UserType] = Field(alias=str("NEQ"), default=None)
    "Matches if the user type is not the supplied value."
    in_: Optional[list[UserType]] = Field(alias=str("IN"), default=None)
    "Matches if the user type is any of the supplied options."
    nin: Optional[list[UserType]] = Field(alias=str("NIN"), default=None)
    "Matches if the user type is none of the supplied values."


class WhereEqVisitId(BaseModel):
    """Filters on equality (or not) of the property value and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "Foo"' will match when the property value is "FOO"."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereExecutionEvent(BaseModel):
    """ExecutionEvent filter options."""

    and_: Optional[list["WhereExecutionEvent"]] = Field(alias=str("AND"), default=None)
    "A list of nested execution event filters that all must match in order for the\nAND group as a whole to match."
    or_: Optional[list["WhereExecutionEvent"]] = Field(alias=str("OR"), default=None)
    "A list of nested execution event filters where any one match causes the\nentire OR group as a whole to match."
    not_: Optional["WhereExecutionEvent"] = Field(alias=str("NOT"), default=None)
    "A nested execution event filter that must not match in order for the NOT\nitself to match."
    id: Optional["WhereOrderExecutionEventId"] = None
    "Matches on the execution event id"
    visit_id: Optional["WhereEqVisitId"] = Field(alias=str("visitId"), default=None)
    "Matches on the visit id"
    observation: Optional["WhereObservation"] = None
    "Matches on observation"
    received: Optional["WhereOrderTimestamp"] = None
    "Matches on event reception time"
    event_type: Optional["WhereEqExecutionEventType"] = Field(
        alias=str("eventType"), default=None
    )
    "Matches on execution event type"
    slew_stage: Optional["WhereOrderSlewStage"] = Field(
        alias=str("slewStage"), default=None
    )
    "Matches the slew stage, for slew events."
    sequence_command: Optional["WhereOrderSequenceCommand"] = Field(
        alias=str("sequenceCommand"), default=None
    )
    "Matches the sequence command type, for sequence events."
    step_id: Optional["WhereEqStepId"] = Field(alias=str("stepId"), default=None)
    "Matches on the step id, for step and dataset events."
    step_stage: Optional["WhereOrderStepStage"] = Field(
        alias=str("stepStage"), default=None
    )
    "Matches on the step stage, for step events."
    dataset_id: Optional["WhereOrderDatasetId"] = Field(
        alias=str("datasetId"), default=None
    )
    "Matches on the dataset id, for dataset events."
    dataset_stage: Optional["WhereOrderDatasetStage"] = Field(
        alias=str("datasetStage"), default=None
    )
    "Matches on the dataset stage, for dataset events."


class WhereObservation(BaseModel):
    """Observation filter options.  All specified items must match."""

    and_: Optional[list["WhereObservation"]] = Field(alias=str("AND"), default=None)
    "A list of nested observation filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereObservation"]] = Field(alias=str("OR"), default=None)
    "A list of nested observation filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereObservation"] = Field(alias=str("NOT"), default=None)
    "A nested observation filter that must not match in order for the NOT itself to match."
    id: Optional["WhereOrderObservationId"] = None
    "Matches the observation id."
    reference: Optional["WhereObservationReference"] = None
    "Matches the observation reference, if any."
    program: Optional["WhereProgram"] = None
    "Matches the associated program."
    subtitle: Optional["WhereOptionString"] = None
    "Matches the subtitle of the observation."
    science_band: Optional["WhereOptionOrderScienceBand"] = Field(
        alias=str("scienceBand"), default=None
    )
    "Matches the observation science band."
    priority: Optional["WhereOrderObservationPriority"] = None
    "Matches the PI's declared observation priority."
    instrument: Optional["WhereOptionEqInstrument"] = None
    "Matches on the instrument in use, if any."
    observing_mode_type: Optional["WhereOptionEqObservingModeType"] = Field(
        alias=str("observingModeType"), default=None
    )
    "Matches on the observation's observing mode type, if any."
    site: Optional["WhereOptionEqSite"] = None
    "Matches on the site associated with the observation's instrument, if any."
    workflow: Optional["WhereCalculatedObservationWorkflow"] = None
    "Matches on the observation workflow state."
    group_standing: Optional["WhereCalculatedGroupStanding"] = Field(
        alias=str("groupStanding"), default=None
    )
    "Matches on the observation's group standing."
    calibration_role: Optional["WhereOptionEqCalibrationRole"] = Field(
        alias=str("calibrationRole"), default=None
    )
    "Matches the calibration role."
    qa: Optional["WhereObservationQa"] = None
    "Matches the observation's QA state and science dataset QA counts."
    target_coordinates: Optional["WhereCone"] = Field(
        alias=str("targetCoordinates"), default=None
    )
    "Matches if the observation's stored base position lies within the angular\n`distance` of `center`. The stored position is the\nexplicit base if set, otherwise the asterism composite with every target\nproper-motion corrected to epoch J2000.\nAn observation has no stored position when its asterism contains a\nnon-sidereal or opportunity target and no explicit base is set, or when the\nbackground calculation has not yet caught up with recent edits; such\nobservations never match, and always match the negation."


class WhereConfigurationRequest(BaseModel):
    """Configuration request filter options.  All specified items must match."""

    and_: Optional[list["WhereConfigurationRequest"]] = Field(
        alias=str("AND"), default=None
    )
    "A list of nested filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereConfigurationRequest"]] = Field(
        alias=str("OR"), default=None
    )
    "A list of nested filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereConfigurationRequest"] = Field(alias=str("NOT"), default=None)
    "A nested filter that must not match in order for the NOT itself to match."
    id: Optional["WhereOrderConfigurationRequestId"] = None
    "Matches the configuration request id."
    program: Optional["WhereProgram"] = None
    "Matches the associated program."
    status: Optional["WhereOrderConfigurationRequestStatus"] = None
    "Matches the configuration request status."
    justification: Optional["WhereOptionString"] = None
    "Matches the justification."
    feedback: Optional["WhereOptionString"] = None
    "Matches the staff feedback."
    created_at: Optional["WhereOrderTimestamp"] = Field(
        alias=str("createdAt"), default=None
    )
    "Matches the creation time."
    updated_at: Optional["WhereOrderTimestamp"] = Field(
        alias=str("updatedAt"), default=None
    )
    "Matches the last update time."
    observing_mode_type: Optional["WhereOptionEqObservingModeType"] = Field(
        alias=str("observingModeType"), default=None
    )
    "Matches the configuration's observing mode type, if any."
    target_coordinates: Optional["WhereCone"] = Field(
        alias=str("targetCoordinates"), default=None
    )
    "Matches if the configuration's target reference coordinates lie within the\nangular `distance` of `center` (exact great-circle). Resolved out of band."


class WhereCone(BaseModel):
    """A cone (angular-distance) match over a sky position."""

    center: "CoordinatesInput"
    distance: "AngleInput"
    "Maximum angular separation between `center` and the target reference coords. Must be between 0° and 180°."


class WhereObservationReference(BaseModel):
    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "Matches if the observation reference is not defined."
    label: Optional["WhereString"] = None
    "Matches the observation reference label."
    program: Optional["WhereProgramReference"] = None
    "Matches the program reference."
    index: Optional["WhereOrderPosInt"] = None
    "Matches the observation index."


class WhereGroup(BaseModel):
    and_: Optional[list["WhereGroup"]] = Field(alias=str("AND"), default=None)
    "A list of nested group filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereGroup"]] = Field(alias=str("OR"), default=None)
    "A list of nested group filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereGroup"] = Field(alias=str("NOT"), default=None)
    "A nested group filter that must not match in order for the NOT itself to match."
    id: Optional["WhereOrderGroupId"] = None
    name: Optional["WhereOptionString"] = None
    description: Optional["WhereOptionString"] = None
    program: Optional["WhereProgram"] = None
    "Matches the program containing the group."
    standing: Optional["WhereCalculatedGroupStanding"] = None
    "Matches the group's standing (`Group.standing`).  A deleted group has no\nstanding, so it matches no standing filter."
    waivers: Optional["WhereGroupConstraintWaiver"] = None
    "Matches if some waiver of the group, revoked ones included, matches.  Every\ncondition in the filter, `NOT` included, applies to that one waiver: so\n`{ violation: { code: { EQ: ORDER } }, revoked: { IS_NULL: true } }` matches\nan active ORDER waiver, and `{ NOT: { revoked: { IS_NULL: true } } }` a\nrevoked one.\nThe filter can't express that no waiver matches, and negating it from\noutside (`NOT: { waivers: ... }`) has the same meaning as negating it inside.\nUse `hasWaiver` and `hasActiveWaiver` to match groups without waivers."
    has_waiver: Optional["WhereBoolean"] = Field(alias=str("hasWaiver"), default=None)
    "Matches whether the group has any waiver, revoked ones included."
    has_active_waiver: Optional["WhereBoolean"] = Field(
        alias=str("hasActiveWaiver"), default=None
    )
    "Matches whether the group has an active (unrevoked) waiver, whether or not\nits violation is found now: an OR group keeps the waivers it had as an AND\ngroup."
    system: Optional["WhereBoolean"] = None
    "Matches whether the group is managed by the system."
    constraints: Optional["WhereGroupConstraints"] = None
    "Matches the group's constraints (`Group.constraints`)."


class WhereGroupConstraints(BaseModel):
    """Matches a group's constraints (`GroupConstraints`).  `and` matches only AND
    groups and `or` only OR groups, so giving both matches nothing."""

    type_: Optional["WhereEqGroupConstraintsType"] = Field(
        alias=str("type"), default=None
    )
    "Matches the type of the constraints."
    and_: Optional["WhereAndGroupConstraints"] = Field(alias=str("and"), default=None)
    "Matches an AND group whose constraints match."
    or_: Optional["WhereOrGroupConstraints"] = Field(alias=str("or"), default=None)
    "Matches an OR group whose constraints match."


class WhereEqGroupConstraintsType(BaseModel):
    """Filters on equality (or not) of a group's constraints type and the supplied
    criteria.  All supplied criteria must match, but usually only one is selected."""

    eq: Optional[GroupConstraintsType] = Field(alias=str("EQ"), default=None)
    "Matches if the type is exactly the supplied value."
    neq: Optional[GroupConstraintsType] = Field(alias=str("NEQ"), default=None)
    "Matches if the type is not the supplied value."
    in_: Optional[list[GroupConstraintsType]] = Field(alias=str("IN"), default=None)
    "Matches if the type is any of the supplied options."
    nin: Optional[list[GroupConstraintsType]] = Field(alias=str("NIN"), default=None)
    "Matches if the type is none of the supplied values."


class WhereAndGroupConstraints(BaseModel):
    """Matches an AND group's constraints (`AndGroupConstraints`)."""

    ordered: Optional["WhereBoolean"] = None
    "Matches whether the group's elements must be observed in order."
    minimum_interval: Optional["WhereOptionOrderTimeSpan"] = Field(
        alias=str("minimumInterval"), default=None
    )
    "Matches the group's minimum interval between elements, if any."
    maximum_interval: Optional["WhereOptionOrderTimeSpan"] = Field(
        alias=str("maximumInterval"), default=None
    )
    "Matches the group's maximum interval between elements, if any."
    strict_intervals: Optional["WhereBoolean"] = Field(
        alias=str("strictIntervals"), default=None
    )
    "Matches whether violations of the group's intervals make it unschedulable."
    same_night: Optional["WhereBoolean"] = Field(alias=str("sameNight"), default=None)
    "Matches whether the group's elements must all be observed in one night."
    minimum_observations_per_night: Optional["WhereOptionOrderPosShort"] = Field(
        alias=str("minimumObservationsPerNight"), default=None
    )
    "Matches the group's minimum number of observations per night, if any."
    maximum_observations_per_night: Optional["WhereOptionOrderPosShort"] = Field(
        alias=str("maximumObservationsPerNight"), default=None
    )
    "Matches the group's maximum number of observations per night, if any."


class WhereOrGroupConstraints(BaseModel):
    """Matches an OR group's constraints (`OrGroupConstraints`)."""

    minimum_required: Optional["WhereOrderPosShort"] = Field(
        alias=str("minimumRequired"), default=None
    )
    "Matches how many of the group's elements must be observed."


class WhereGroupConstraintWaiver(BaseModel):
    """Matches a group constraint waiver, field by field as `GroupConstraintWaiver`
    has them, except its `groupId`: it is matched as one of the group's waivers."""

    and_: Optional[list["WhereGroupConstraintWaiver"]] = Field(
        alias=str("AND"), default=None
    )
    or_: Optional[list["WhereGroupConstraintWaiver"]] = Field(
        alias=str("OR"), default=None
    )
    not_: Optional["WhereGroupConstraintWaiver"] = Field(alias=str("NOT"), default=None)
    id: Optional["WhereOrderGroupConstraintWaiverId"] = None
    violation: Optional["WhereGroupConstraintViolation"] = None
    "Matches the violation accepted."
    granted: Optional["WhereAttribution"] = None
    "Matches who granted the waiver and when."
    revoked: Optional["WhereOptionAttribution"] = None
    "Matches who revoked the waiver and when.  `IS_NULL: true` matches an active\nwaiver, and `IS_NULL: false` a revoked one."


class WhereGroupConstraintViolation(BaseModel):
    """Matches a group constraint violation, as `GroupConstraintViolation` has it.
    Whether a violation is located by element or by night follows from its code."""

    code: Optional["WhereEqGroupConstraintViolationCode"] = None
    "Matches the kind of violation."
    element: Optional["WhereGroupElementId"] = None
    "Matches the element where it happened.  Never matches a night's violation."
    night: Optional["WhereObservingNight"] = None
    "Matches the night when it happened.  Never matches an element's violation."


class WhereGroupElementId(BaseModel):
    """Matches a group element id.  A condition on the id the element doesn't have
    (say `groupId` for an observation) never matches."""

    group_id: Optional["WhereOrderGroupId"] = Field(alias=str("groupId"), default=None)
    observation_id: Optional["WhereOrderObservationId"] = Field(
        alias=str("observationId"), default=None
    )


class WhereObservingNight(BaseModel):
    """Matches an observing night."""

    site: Optional["WhereEqSite"] = None
    date: Optional["WhereOrderDate"] = None
    "Matches the local date on which the night ends."


class WhereAttribution(BaseModel):
    """Matches who took an action and when."""

    by: Optional["WhereOrderUserId"] = None
    at: Optional["WhereOrderTimestamp"] = None


class WhereOptionAttribution(BaseModel):
    """Matches who took an action, if anyone did, and when."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the action hasn't been taken.  When `false` matches if\nit has."
    by: Optional["WhereOrderUserId"] = None
    at: Optional["WhereOrderTimestamp"] = None


class WhereOrderGroupConstraintWaiverId(BaseModel):
    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereEqGroupConstraintViolationCode(BaseModel):
    eq: Optional[GroupConstraintViolationCode] = Field(alias=str("EQ"), default=None)
    "Matches if the code is exactly the supplied value."
    neq: Optional[GroupConstraintViolationCode] = Field(alias=str("NEQ"), default=None)
    "Matches if the code is not the supplied value."
    in_: Optional[list[GroupConstraintViolationCode]] = Field(
        alias=str("IN"), default=None
    )
    "Matches if the code is any of the supplied options."
    nin: Optional[list[GroupConstraintViolationCode]] = Field(
        alias=str("NIN"), default=None
    )
    "Matches if the code is none of the supplied values."


class WhereOrderGroupId(BaseModel):
    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereEqFocalPlane(BaseModel):
    eq: Optional[FocalPlane] = Field(alias=str("EQ"), default=None)
    "Matches if the focal plane option is exactly the supplied value."
    neq: Optional[FocalPlane] = Field(alias=str("NEQ"), default=None)
    "Matches if the focal plane option is not the supplied value."
    in_: Optional[list[FocalPlane]] = Field(alias=str("IN"), default=None)
    "Matches if the focal plane option is any of the supplied values."
    nin: Optional[list[FocalPlane]] = Field(alias=str("NIN"), default=None)
    "Matches if the focal plane option is none of the supplied values."


class WhereEqInstrument(BaseModel):
    """Filters on equality (or not) of the instrument and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "GMOS_SOUTH"' will match when the property value is "GMOS_SOUTH"."""

    eq: Optional[Instrument] = Field(alias=str("EQ"), default=None)
    "Matches if the instrument is exactly the supplied value."
    neq: Optional[Instrument] = Field(alias=str("NEQ"), default=None)
    "Matches if the instrument is not the supplied value."
    in_: Optional[list[Instrument]] = Field(alias=str("IN"), default=None)
    "Matches if the instrument is any of the supplied options."
    nin: Optional[list[Instrument]] = Field(alias=str("NIN"), default=None)
    "Matches if the instrument is none of the supplied values."


class WhereEqTargetDisposition(BaseModel):
    """Filters on equality (or not) of the target disposition and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "SCIENCE"' will match when the property value is "SCIENCE"."""

    eq: Optional[TargetDisposition] = Field(alias=str("EQ"), default=None)
    "Matches if the target disposition is exactly the supplied value."
    neq: Optional[TargetDisposition] = Field(alias=str("NEQ"), default=None)
    "Matches if the target disposition is not the supplied value."
    in_: Optional[list[TargetDisposition]] = Field(alias=str("IN"), default=None)
    "Matches if the target disposition is any of the supplied options."
    nin: Optional[list[TargetDisposition]] = Field(alias=str("NIN"), default=None)
    "Matches if the target disposition is none of the supplied values."


class WhereObservationQa(BaseModel):
    """Observation QA filter options.  All specified items must match."""

    state: Optional["WhereOptionEqObservationQaState"] = None
    "Matches the effective QA state: the override when there is one, otherwise\nthe calculated state."
    computed: Optional["WhereOptionEqObservationQaState"] = None
    "Matches the QA state calculated from the science datasets, ignoring any\noverride."
    override: Optional["WhereOptionEqObservationQaState"] = None
    "Matches the staff-assigned QA state.  Use `IS_NULL: true` to match\nobservations without an override."
    datasets: Optional["WhereDatasetQaCounts"] = None
    "Matches the number of science datasets in each QA state."


class WhereDatasetQaCounts(BaseModel):
    """Science dataset QA count filter options.  All specified items must match.
    For example, `notAssessed: { GT: 0 }` matches observations with science
    datasets that have not yet been assessed."""

    total: Optional["WhereOrderNonNegInt"] = None
    "Matches the number of science datasets."
    pass_: Optional["WhereOrderNonNegInt"] = Field(alias=str("pass"), default=None)
    "Matches the number of science datasets whose QA state is PASS."
    usable: Optional["WhereOrderNonNegInt"] = None
    "Matches the number of science datasets whose QA state is USABLE."
    fail: Optional["WhereOrderNonNegInt"] = None
    "Matches the number of science datasets whose QA state is FAIL."
    not_assessed: Optional["WhereOrderNonNegInt"] = Field(
        alias=str("notAssessed"), default=None
    )
    "Matches the number of science datasets with no QA state yet."


class WhereOptionEqObservationQaState(BaseModel):
    """Filters on equality (or not) of an optional observation QA state.  All
    supplied criteria must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the QA state is not defined. When `false` matches if\nthe QA state is defined."
    eq: Optional[ObservationQaState] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[ObservationQaState] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[ObservationQaState]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[ObservationQaState]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereOptionEqCalibrationRole(BaseModel):
    """Filters on equality (or not) of the property value and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "Foo"' will match when the property value is "FOO".  Defining, `EQ`,
    `NEQ` etc. implies `IS_NULL` is `false`."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the calibration role is not defined. When `false`\nmatches if the calibration role is defined."
    eq: Optional[CalibrationRole] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[CalibrationRole] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[CalibrationRole]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[CalibrationRole]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereOptionEqPartner(BaseModel):
    """Filters on equality (or not) of the (optional) partner. All supplied criteria
    must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the partner is not defined. When `false` matches if\nthe partner is defined."
    eq: Optional[Partner] = Field(alias=str("EQ"), default=None)
    "Matches if the partrner is exactly the supplied value."
    neq: Optional[Partner] = Field(alias=str("NEQ"), default=None)
    "Matches if the partner is not the supplied value."
    in_: Optional[list[Partner]] = Field(alias=str("IN"), default=None)
    "Matches if the partner is any of the supplied options."
    nin: Optional[list[Partner]] = Field(alias=str("NIN"), default=None)
    "Matches if the partner is none of the supplied values."


class WhereOptionEqExchangePartner(BaseModel):
    """Filters on equality (or not) of the (optional) exchange partner. All supplied
    criteria must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the exchange partner is not defined. When `false`\nmatches if the exchange partner is defined."
    eq: Optional[ExchangePartner] = Field(alias=str("EQ"), default=None)
    "Matches if the exchange partrner is exactly the supplied value."
    neq: Optional[ExchangePartner] = Field(alias=str("NEQ"), default=None)
    "Matches if the exchange partner is not the supplied value."
    in_: Optional[list[ExchangePartner]] = Field(alias=str("IN"), default=None)
    "Matches if the exchange partner is any of the supplied options."
    nin: Optional[list[ExchangePartner]] = Field(alias=str("NIN"), default=None)
    "Matches if the exchange partner is none of the supplied values."


class WhereOptionEqQaState(BaseModel):
    """Filters on equality (or not) of the property value and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "Foo"' will match when the property value is "FOO".  Defining, `EQ`,
    `NEQ` etc. implies `IS_NULL` is `false`."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the QaState is not defined. When `false` matches if the QaState is defined."
    eq: Optional[DatasetQaState] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[DatasetQaState] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[DatasetQaState]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[DatasetQaState]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereEqScienceSubtype(BaseModel):
    """Filters on equality (or not) of the science subtype and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "QUEUE"' will match when the property value is "QUEUE".
    Defining, `EQ`, `NEQ` etc. implies `IS_NULL` is `false`."""

    eq: Optional[ScienceSubtype] = Field(alias=str("EQ"), default=None)
    "Matches if the subtype is exactly the supplied value."
    neq: Optional[ScienceSubtype] = Field(alias=str("NEQ"), default=None)
    "Matches if the subtype is not the supplied value."
    in_: Optional[list[ScienceSubtype]] = Field(alias=str("IN"), default=None)
    "Matches if the subtype is any of the supplied options."
    nin: Optional[list[ScienceSubtype]] = Field(alias=str("NIN"), default=None)
    "Matches if the subtype is none of the supplied values."


class WhereOptionEqImagingCapability(BaseModel):
    """Filters on equality (or not) of the ImagingCapability property. All
    supplied criteria must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the imaging capability value is not defined."
    eq: Optional[ImagingCapability] = Field(alias=str("EQ"), default=None)
    "Matches if the imaging capability is the supplied value."
    neq: Optional[ImagingCapability] = Field(alias=str("NEQ"), default=None)
    "Matches if the imaging capability is anything other than the supplied\nvalue."
    in_: Optional[list[ImagingCapability]] = Field(alias=str("IN"), default=None)
    "Matches if the imaging capability is any one of the supplied values."
    nin: Optional[list[ImagingCapability]] = Field(alias=str("NIN"), default=None)
    "Matches if the imaging capability is not any one of the supplied values."


class WhereOptionEqSpectroscopyCapability(BaseModel):
    """Filters on equality (or not) of the SpectroscopyCapability property. All
    supplied criteria must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the spectroscopy capability value is not defined."
    eq: Optional[SpectroscopyCapability] = Field(alias=str("EQ"), default=None)
    "Matches if the spectroscopy capability is the supplied value."
    neq: Optional[SpectroscopyCapability] = Field(alias=str("NEQ"), default=None)
    "Matches if the spectroscopy capability is anything other than the supplied\nvalue."
    in_: Optional[list[SpectroscopyCapability]] = Field(alias=str("IN"), default=None)
    "Matches if the spectroscopy capability is any one of the supplied values."
    nin: Optional[list[SpectroscopyCapability]] = Field(alias=str("NIN"), default=None)
    "Matches if the spectroscopy capability is not any one of the supplied values."


class WhereOptionEqTacCategory(BaseModel):
    """Filters on equality (or not) of the property value and the supplied criteria.
    All supplied criteria must match, but usually only one is selected.  E.g.
    'EQ = "Foo"' will match when the property value is "FOO".  Defining, `EQ`,
    `NEQ` etc. implies `IS_NULL` is `false`."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the TacCategory is not defined. When `false` matches if the TacCategory is defined."
    eq: Optional[TacCategory] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[TacCategory] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[TacCategory]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[TacCategory]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."


class WhereOptionString(BaseModel):
    """String matching options."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true` the string must not be defined.  When `false` the string must be defined."
    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    like: Optional[Any] = Field(alias=str("LIKE"), default=None)
    "Performs string matching with wildcard patterns.  The entire string must be matched.  Use % to match a sequence of any characters and _ to match any single character."
    nlike: Optional[Any] = Field(alias=str("NLIKE"), default=None)
    "Performs string matching with wildcard patterns.  The entire string must not match.  Use % to match a sequence of any characters and _ to match any single character."
    match_case: Optional[bool] = Field(alias=str("MATCH_CASE"), default=True)
    "Set to `true` (the default) for case sensitive matches, `false` to ignore case."


class WhereOrderBigDecimal(BaseModel):
    """Filters on equality or order comparisons of BigDecimal properties.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the BigDecimal is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the BigDecimal is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the BigDecimal is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the BigDecimal is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the BigDecimal is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the BigDecimal is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the BigDecimal is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the BigDecimal is ordered before or equal (<=) the supplied value."


class WhereOrderCallForProposalsId(BaseModel):
    """Filters on equality or order comparisons of call for proposals ids.  All
    supplied criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the id is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the id is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the id is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the id is none of the supplied options."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the id is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the id is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the id is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the id is ordered before or equal (<=) the supplied value."


class WhereOrderChronicleId(BaseModel):
    """Filters on equality or order comparisons of the chronicle id.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderDatasetId(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderDatasetStage(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[DatasetStage] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[DatasetStage] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[DatasetStage]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[DatasetStage]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[DatasetStage] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[DatasetStage] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[DatasetStage] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[DatasetStage] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderDate(BaseModel):
    """Filters on equality or order comparisons of the Date property.  All supplied
    criteria must match, but usually only one is selected.  Dates are specified
    in ISO 8601 format (e.g., YYYY-MM-DD)."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the date is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the date is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the date value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the date value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the date is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the date is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the date is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the date is ordered before or equal (<=) the supplied value."


class WhereOrderExecutionEventId(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderTimestamp(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOptionOrderTimestamp(BaseModel):
    """Filters on equality or order comparisons of an optional timestamp property.  All
    supplied criteria must match, but usually only one is selected.  Note that a
    property which is not defined matches nothing but `IS_NULL: true`."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the timestamp is not defined.  When `false` matches if\nthe timestamp is defined."
    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the timestamp is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the timestamp is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the timestamp is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the timestamp is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the timestamp is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the timestamp is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the timestamp is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the timestamp is ordered before or equal (<=) the supplied value."


class WhereOrderPosShort(BaseModel):
    """Filters on equality or order comparisons of a count property.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the count is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the count is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the count is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the count is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the count is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the count is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the count is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the count is ordered before or equal (<=) the supplied value."


class WhereOptionOrderPosShort(BaseModel):
    """Filters on equality or order comparisons of an optional count property.  All
    supplied criteria must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the count is not defined.  When `false` matches if\nthe count is defined."
    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the count is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the count is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the count is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the count is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the count is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the count is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the count is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the count is ordered before or equal (<=) the supplied value."


class WhereOrderTimeSpan(BaseModel):
    """Filters on equality or order comparisons of a time span property.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional["TimeSpanInput"] = Field(alias=str("EQ"), default=None)
    "Matches if the time span is exactly the supplied value."
    neq: Optional["TimeSpanInput"] = Field(alias=str("NEQ"), default=None)
    "Matches if the time span is not the supplied value."
    in_: Optional[list["TimeSpanInput"]] = Field(alias=str("IN"), default=None)
    "Matches if the time span is any of the supplied options."
    nin: Optional[list["TimeSpanInput"]] = Field(alias=str("NIN"), default=None)
    "Matches if the time span is none of the supplied values."
    gt: Optional["TimeSpanInput"] = Field(alias=str("GT"), default=None)
    "Matches if the time span is longer than (>) the supplied value."
    lt: Optional["TimeSpanInput"] = Field(alias=str("LT"), default=None)
    "Matches if the time span is shorter than (<) the supplied value."
    gte: Optional["TimeSpanInput"] = Field(alias=str("GTE"), default=None)
    "Matches if the time span is longer than or equal to (>=) the supplied value."
    lte: Optional["TimeSpanInput"] = Field(alias=str("LTE"), default=None)
    "Matches if the time span is shorter than or equal to (<=) the supplied value."


class WhereOptionOrderTimeSpan(BaseModel):
    """Filters on equality or order comparisons of an optional time span property.  All
    supplied criteria must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the time span is not defined.  When `false` matches if\nthe time span is defined."
    eq: Optional["TimeSpanInput"] = Field(alias=str("EQ"), default=None)
    "Matches if the time span is exactly the supplied value."
    neq: Optional["TimeSpanInput"] = Field(alias=str("NEQ"), default=None)
    "Matches if the time span is not the supplied value."
    in_: Optional[list["TimeSpanInput"]] = Field(alias=str("IN"), default=None)
    "Matches if the time span is any of the supplied options."
    nin: Optional[list["TimeSpanInput"]] = Field(alias=str("NIN"), default=None)
    "Matches if the time span is none of the supplied values."
    gt: Optional["TimeSpanInput"] = Field(alias=str("GT"), default=None)
    "Matches if the time span is ordered after (>) the supplied value."
    lt: Optional["TimeSpanInput"] = Field(alias=str("LT"), default=None)
    "Matches if the time span is ordered before (<) the supplied value."
    gte: Optional["TimeSpanInput"] = Field(alias=str("GTE"), default=None)
    "Matches if the time span is ordered after or equal (>=) the supplied value."
    lte: Optional["TimeSpanInput"] = Field(alias=str("LTE"), default=None)
    "Matches if the time span is ordered before or equal (<=) the supplied value."


class WhereOrderInt(BaseModel):
    """Filters on equality or order comparisons of the integer property.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[int] = Field(alias=str("EQ"), default=None)
    "Matches if the integer is exactly the supplied value."
    neq: Optional[int] = Field(alias=str("NEQ"), default=None)
    "Matches if the integer is not the supplied value."
    in_: Optional[list[int]] = Field(alias=str("IN"), default=None)
    "Matches if the integer is any of the supplied options."
    nin: Optional[list[int]] = Field(alias=str("NIN"), default=None)
    "Matches if the integer is none of the supplied values."
    gt: Optional[int] = Field(alias=str("GT"), default=None)
    "Matches if the integer is ordered after (>) the supplied value."
    lt: Optional[int] = Field(alias=str("LT"), default=None)
    "Matches if the integer is ordered before (<) the supplied value."
    gte: Optional[int] = Field(alias=str("GTE"), default=None)
    "Matches if the integer is ordered after or equal (>=) the supplied value."
    lte: Optional[int] = Field(alias=str("LTE"), default=None)
    "Matches if the integer is ordered before or equal (<=) the supplied value."


class WhereOrderLong(BaseModel):
    """Filters on equality or order comparisons of long property.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the Long is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the Long is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the Long is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the Long is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the Long is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the Long is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the Long is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the Long is ordered before or equal (<=) the supplied value."


class WhereOrderObservationId(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderConfigurationRequestId(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderConfigurationRequestStatus(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[ConfigurationRequestStatus] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[ConfigurationRequestStatus] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[ConfigurationRequestStatus]] = Field(
        alias=str("IN"), default=None
    )
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[ConfigurationRequestStatus]] = Field(
        alias=str("NIN"), default=None
    )
    "Matches if the property value is none of the supplied values."
    gt: Optional[ConfigurationRequestStatus] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[ConfigurationRequestStatus] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[ConfigurationRequestStatus] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[ConfigurationRequestStatus] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderPosBigDecimal(BaseModel):
    """Filters on equality or order comparisons of PosBigDecimal properties.  All
    supplied criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the PosBigDecimal is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the PosBigDecimal is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the PosBigDecimal is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the PosBigDecimal is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the PosBigDecimal is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the PosBigDecimal is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the PosBigDecimal is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the PosBigDecimal is ordered before or equal (<=) the supplied value."


class WhereOrderPosInt(BaseModel):
    """Filters on equality or order comparisons of the PosInt property.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the PosInt is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the PosInt is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the PosInt is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the PosInt is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the PosInt is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the PosInt is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the PosInt is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the PosInt is ordered before or equal (<=) the supplied value."


class WhereOrderNonNegInt(BaseModel):
    """Filters on equality or order comparisons of the NonNegInt property.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the NonNegInt is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the NonNegInt is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the NonNegInt is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the NonNegInt is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the NonNegInt is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the NonNegInt is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the NonNegInt is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the NonNegInt is ordered before or equal (<=) the supplied value."


class WhereOrderProgramId(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderProgramNoteId(BaseModel):
    """Filters on equality or order comparisons of the program note Id. All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the program note id is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the program note id is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the program note id is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the program note id is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the program note id is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the program note is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the program note id is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the program note id is ordered before or equal (<=) the supplied value."


class WhereOrderProgramUserId(BaseModel):
    """Filters on equality or order comparisons of the program user id.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the program user id is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the program user id is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the program user id is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the program user id is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the program user id is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the program user id is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the program user id is ordered after or equal (>=) the supplied\nvalue."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the program user id is ordered before or equal (<=) the supplied\nvalue."


class WhereOrderUserId(BaseModel):
    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the user id is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the user id is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the user id is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the user id is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the user id is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the user id is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the user id is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the user id is ordered before or equal (<=) the supplied value."


class WhereProposalReference(BaseModel):
    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "Matches if the proposal reference is not defined."
    label: Optional["WhereString"] = None
    "Matches the proposal reference label."
    semester: Optional["WhereOrderSemester"] = None
    "Matches the semester in the proposal reference."
    semester_index: Optional["WhereOrderPosInt"] = Field(
        alias=str("semesterIndex"), default=None
    )
    "Matches the index in the proposal reference."


class WhereOrderObservationPriority(BaseModel):
    """Filters on equality or order comparisons of observation priorities.  All
    supplied criteria must match, but usually only one is selected."""

    eq: Optional[ObservationPriority] = Field(alias=str("EQ"), default=None)
    "Matches if the priority is exactly the supplied value."
    neq: Optional[ObservationPriority] = Field(alias=str("NEQ"), default=None)
    "Matches if the priority is not the supplied value."
    in_: Optional[list[ObservationPriority]] = Field(alias=str("IN"), default=None)
    "Matches if the priority is any of the supplied options."
    nin: Optional[list[ObservationPriority]] = Field(alias=str("NIN"), default=None)
    "Matches if the priority is none of the supplied values."
    gt: Optional[ObservationPriority] = Field(alias=str("GT"), default=None)
    "Matches if the priority is ordered after (>) the supplied value."
    lt: Optional[ObservationPriority] = Field(alias=str("LT"), default=None)
    "Matches if the priority is ordered before (<) the supplied value."
    gte: Optional[ObservationPriority] = Field(alias=str("GTE"), default=None)
    "Matches if the priority is ordered after or equal (>=) the supplied value."
    lte: Optional[ObservationPriority] = Field(alias=str("LTE"), default=None)
    "Matches if the priority is ordered before or equal (<=) the supplied value."


class WhereOptionOrderScienceBand(BaseModel):
    """Filters on equality or order comparisons of science bands.  All supplied
    criteria must match, but usually only one is selected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the science band is not defined. When `false` matches\nif the science band is defined."
    eq: Optional[ScienceBand] = Field(alias=str("EQ"), default=None)
    "Matches if the science band is exactly the supplied value."
    neq: Optional[ScienceBand] = Field(alias=str("NEQ"), default=None)
    "Matches if the science band is not the supplied value."
    in_: Optional[list[ScienceBand]] = Field(alias=str("IN"), default=None)
    "Matches if the science band is any of the supplied options."
    nin: Optional[list[ScienceBand]] = Field(alias=str("NIN"), default=None)
    "Matches if the science band is none of the supplied values."
    gt: Optional[ScienceBand] = Field(alias=str("GT"), default=None)
    "Matches if the science band is ordered after (>) the supplied value."
    lt: Optional[ScienceBand] = Field(alias=str("LT"), default=None)
    "Matches if the science band is ordered before (<) the supplied value."
    gte: Optional[ScienceBand] = Field(alias=str("GTE"), default=None)
    "Matches if the science band is ordered after or equal (>=) the supplied value."
    lte: Optional[ScienceBand] = Field(alias=str("LTE"), default=None)
    "Matches if the science band is ordered before or equal (<=) the supplied value."


class WhereOrderSemester(BaseModel):
    """Filters on equality or order comparisons of Semester.  All supplied
    criteria must match, but usually only one is selected.  E.g.,
    'GT = "2024A"' will match when the value is "2024B" or later."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderSequenceCommand(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[SequenceCommand] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[SequenceCommand] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[SequenceCommand]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[SequenceCommand]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[SequenceCommand] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[SequenceCommand] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[SequenceCommand] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[SequenceCommand] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderSequenceType(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[SequenceType] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[SequenceType] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[SequenceType]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[SequenceType]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[SequenceType] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[SequenceType] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[SequenceType] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[SequenceType] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderSlewStage(BaseModel):
    """Filters on equality or order comparisons of the SlewStage.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[SlewStage] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[SlewStage] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[SlewStage]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[SlewStage]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[SlewStage] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[SlewStage] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[SlewStage] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[SlewStage] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderStepStage(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[StepStage] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[StepStage] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[StepStage]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[StepStage]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[StepStage] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[StepStage] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[StepStage] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[StepStage] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WhereOrderTargetId(BaseModel):
    """Filters on equality or order comparisons of the property.  All supplied
    criteria must match, but usually only one is selected.  E.g., 'GT = 2'
    for an integer property will match when the value is 3 or more."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    "Matches if the property is exactly the supplied value."
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    "Matches if the property is not the supplied value."
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    "Matches if the property value is any of the supplied options."
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    "Matches if the property value is none of the supplied values."
    gt: Optional[Any] = Field(alias=str("GT"), default=None)
    "Matches if the property is ordered after (>) the supplied value."
    lt: Optional[Any] = Field(alias=str("LT"), default=None)
    "Matches if the property is ordered before (<) the supplied value."
    gte: Optional[Any] = Field(alias=str("GTE"), default=None)
    "Matches if the property is ordered after or equal (>=) the supplied value."
    lte: Optional[Any] = Field(alias=str("LTE"), default=None)
    "Matches if the property is ordered before or equal (<=) the supplied value."


class WherePartnerLink(BaseModel):
    """Partner link filter options.  All specified items much match."""

    link_type: Optional["WhereEqPartnerLinkType"] = Field(
        alias=str("linkType"), default=None
    )
    "Matches on equality of the link type."
    gemini_partner: Optional["WhereOptionEqPartner"] = Field(
        alias=str("geminiPartner"), default=None
    )
    "Matches on the partner itself, if applicable.  Only `HAS_GEMINI_PARTNER` link\ntypes will have a partner.  For other link types it will be `null`."
    exchange_partner: Optional["WhereOptionEqExchangePartner"] = Field(
        alias=str("exchangePartner"), default=None
    )
    "Matches on the exchange partner itself, if applicable.  Only\n`HAS_EXCHANGE_PARTNER` link types will have an exchange partner.  For other\nlink types it will be `null`."


class WhereProgram(BaseModel):
    """Program filter options.  All specified items must match."""

    and_: Optional[list["WhereProgram"]] = Field(alias=str("AND"), default=None)
    "A list of nested program filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereProgram"]] = Field(alias=str("OR"), default=None)
    "A list of nested program filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereProgram"] = Field(alias=str("NOT"), default=None)
    "A nested program filter that must not match in order for the NOT itself to match."
    id: Optional["WhereOrderProgramId"] = None
    "Matches the program ID."
    name: Optional["WhereOptionString"] = None
    "Matches the program name."
    type_: Optional["WhereEqProgramType"] = Field(alias=str("type"), default=None)
    "Mathces the program type."
    reference: Optional["WhereProgramReference"] = None
    "Matches the program reference (if any)."
    pi: Optional["WhereProgramUser"] = None
    "Matches the PI."
    proposal_status: Optional["WhereEqProposalStatus"] = Field(
        alias=str("proposalStatus"), default=None
    )
    "Matches the proposalStatus."
    proposal: Optional["WhereProposal"] = None
    "Matches the proposal."
    calibration_role: Optional["WhereOptionEqCalibrationRole"] = Field(
        alias=str("calibrationRole"), default=None
    )
    "Matches the calibration role."
    active_start: Optional["WhereOrderDate"] = Field(
        alias=str("activeStart"), default=None
    )
    "Matches the active period start."
    active_end: Optional["WhereOrderDate"] = Field(alias=str("activeEnd"), default=None)
    "Matches the active period end."
    status: Optional["WhereEqProgramStatus"] = None
    "Matches the effective program status. Evaluated in the database, so the\nderived component is taken at transaction start."


class WhereProgramReference(BaseModel):
    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "Matches if the program reference is not defined."
    label: Optional["WhereString"] = None
    "Matches the program reference label."
    semester: Optional["WhereOrderSemester"] = None
    "Matches the semester in the proposal reference, if any."
    semester_index: Optional["WhereOrderPosInt"] = Field(
        alias=str("semesterIndex"), default=None
    )
    "Matches the index in the program reference, if any."
    instrument: Optional["WhereEqInstrument"] = None
    "Matches the instrument in the program reference, if any."
    description: Optional["WhereString"] = None
    "Matches the (library) description in the program reference, if any."
    science_subtype: Optional["WhereEqScienceSubtype"] = Field(
        alias=str("scienceSubtype"), default=None
    )
    "Matches the science subtype in the program reference, if any."


class WhereProgramNote(BaseModel):
    """Program note filter options.  All specified items must match."""

    and_: Optional[list["WhereProgramNote"]] = Field(alias=str("AND"), default=None)
    "A list of nested program note filters that all must match in order for the\nAND group as a whole to match."
    or_: Optional[list["WhereProgramNote"]] = Field(alias=str("OR"), default=None)
    "A list of nested program note filters where any one match causes the entire\nOR group as a whole to match."
    not_: Optional["WhereProgramNote"] = Field(alias=str("NOT"), default=None)
    "A nested program note filter that must not match in order for the NOT itself\nto match."
    id: Optional["WhereOrderProgramNoteId"] = None
    "Matches the program note ID."
    program: Optional["WhereProgram"] = None
    "Matches the program."
    title: Optional["WhereString"] = None
    "Matches the program note title."
    text: Optional["WhereOptionString"] = None
    "Mathces the program note text."
    is_private: Optional["WhereBoolean"] = Field(alias=str("isPrivate"), default=None)
    "Matches the private status."


class WhereProgramUser(BaseModel):
    """Program user options.  All specified items must match."""

    and_: Optional[list["WhereProgramUser"]] = Field(alias=str("AND"), default=None)
    "A list of nested program user filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereProgramUser"]] = Field(alias=str("OR"), default=None)
    "A list of nested program user filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereProgramUser"] = Field(alias=str("NOT"), default=None)
    "A nested program user filter that must not match in order for the NOT itself to match."
    id: Optional["WhereOrderProgramUserId"] = None
    "Matches the program user id."
    program: Optional["WhereProgram"] = None
    "Matches the program."
    user: Optional["WhereUser"] = None
    "Matches the user."
    role: Optional["WhereEqProgramUserRole"] = None
    "Matches the role."
    partner_link: Optional["WherePartnerLink"] = Field(
        alias=str("partnerLink"), default=None
    )
    "Matches the partner."
    preferred_profile: Optional["WhereUserProfile"] = Field(
        alias=str("preferredProfile"), default=None
    )
    "Matches the preferred profile."
    educational_status: Optional["WhereOptionEqEducationalStatus"] = Field(
        alias=str("educationalStatus"), default=None
    )
    "Matches the educational status."
    thesis: Optional["WhereOptionBoolean"] = None
    "Matches the thesis flag."
    gender: Optional["WhereOptionEqGender"] = None
    "Matches the gender status."
    has_data_access: Optional["WhereBoolean"] = Field(
        alias=str("hasDataAccess"), default=None
    )
    "Matches the data access flag."


class WhereProposal(BaseModel):
    """Proposal filter options.  All specified items must match."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the proposal is not defined. When `false` matches if the proposal is defined."
    and_: Optional[list["WhereProposal"]] = Field(alias=str("AND"), default=None)
    "A list of nested proposal filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereProposal"]] = Field(alias=str("OR"), default=None)
    "A list of nested proposal filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereProposal"] = Field(alias=str("NOT"), default=None)
    "A nested proposal filter that must not match in order for the NOT itself to match."
    title: Optional["WhereOptionString"] = None
    "Matches the proposal title."
    reference: Optional["WhereProposalReference"] = None
    "Matches on the proposal reference (if any)."
    call: Optional["WhereCallForProposals"] = None
    "Matches on the CfP details (if any)."


class WhereProposalPartnerEntry(BaseModel):
    """Proposal partner entry filter options. The set of partners is scanned for a matching partner and percentage entry."""

    and_: Optional[list["WhereProposalPartnerEntry"]] = Field(
        alias=str("AND"), default=None
    )
    "A list of nested partner entry filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereProposalPartnerEntry"]] = Field(
        alias=str("OR"), default=None
    )
    "A list of nested partner entry filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereProposalPartnerEntry"] = Field(alias=str("NOT"), default=None)
    "A nested partner entry filter that must not match in order for the NOT itself to match."
    partner: Optional["WhereEqPartner"] = None
    "Matches on partner equality"
    percent: Optional["WhereOrderInt"] = None
    "Matches on partner percentage"


class WhereProposalPartners(BaseModel):
    """Proposal partners matching.  Use `MATCH` for detailed matching options, `EQ` to just match against a partners list, and/or `isJoint` for checking joint vs individual proposals"""

    match: Optional["WhereProposalPartnerEntry"] = Field(
        alias=str("MATCH"), default=None
    )
    "Detailed partner matching.  Use EQ instead of a simple exact match."
    eq: Optional[list[Partner]] = Field(alias=str("EQ"), default=None)
    "A simple exact match for the supplied partners. Use `MATCH` instead for more advanced options."
    is_joint: Optional[bool] = Field(alias=str("isJoint"), default=None)
    "Matching based on whether the proposal is a joint (i.e., multi-partner) proposal."


class WhereSpectroscopyConfigOption(BaseModel):
    """Spectroscopy instrument configuration option matcher.  Configure with the
    properties of interest and pass it to the 'spectroscopyConfigOptions' query
    to find the corresponding configuration options."""

    and_: Optional[list["WhereSpectroscopyConfigOption"]] = Field(
        alias=str("AND"), default=None
    )
    or_: Optional[list["WhereSpectroscopyConfigOption"]] = Field(
        alias=str("OR"), default=None
    )
    not_: Optional["WhereSpectroscopyConfigOption"] = Field(
        alias=str("NOT"), default=None
    )
    adaptive_optics: Optional["WhereBoolean"] = Field(
        alias=str("adaptiveOptics"), default=None
    )
    capability: Optional["WhereOptionEqSpectroscopyCapability"] = None
    focal_plane: Optional["WhereEqFocalPlane"] = Field(
        alias=str("focalPlane"), default=None
    )
    instrument: Optional["WhereEqInstrument"] = None
    resolution: Optional["WhereOrderPosInt"] = None
    site: Optional["WhereEqSite"] = None
    slit_length: Optional["WhereAngle"] = Field(alias=str("slitLength"), default=None)
    slit_width: Optional["WhereAngle"] = Field(alias=str("slitWidth"), default=None)
    range_includes: Optional["WavelengthInput"] = Field(
        alias=str("rangeIncludes"), default=None
    )
    "Matches configuration options that support the provided wavelength. In other\nwords, those for which the given wavelength falls between the min and max\nlimits of the configuration."
    wavelength_optimal: Optional["WhereWavelength"] = Field(
        alias=str("wavelengthOptimal"), default=None
    )
    wavelength_coverage: Optional["WhereWavelength"] = Field(
        alias=str("wavelengthCoverage"), default=None
    )


class WhereImagingConfigOption(BaseModel):
    """Imaging instrument configuration option matcher.  Configure with the
    properties of interest and pass it to the 'imagingConfigOptions' query
    to find the corresponding configuration options."""

    and_: Optional[list["WhereImagingConfigOption"]] = Field(
        alias=str("AND"), default=None
    )
    or_: Optional[list["WhereImagingConfigOption"]] = Field(
        alias=str("OR"), default=None
    )
    not_: Optional["WhereImagingConfigOption"] = Field(alias=str("NOT"), default=None)
    adaptive_optics: Optional["WhereBoolean"] = Field(
        alias=str("adaptiveOptics"), default=None
    )
    instrument: Optional["WhereEqInstrument"] = None
    fov: Optional["WhereAngle"] = None
    site: Optional["WhereEqSite"] = None
    capability: Optional["WhereOptionEqImagingCapability"] = None


class WhereString(BaseModel):
    """String matching options."""

    eq: Optional[Any] = Field(alias=str("EQ"), default=None)
    neq: Optional[Any] = Field(alias=str("NEQ"), default=None)
    in_: Optional[list[Any]] = Field(alias=str("IN"), default=None)
    nin: Optional[list[Any]] = Field(alias=str("NIN"), default=None)
    like: Optional[Any] = Field(alias=str("LIKE"), default=None)
    "Performs string matching with wildcard patterns.  The entire string must be\nmatched.  Use % to match a sequence of any characters and _ to match any\nsingle character."
    nlike: Optional[Any] = Field(alias=str("NLIKE"), default=None)
    "Performs string matching with wildcard patterns.  The entire string must not\nmatch.  Use % to match a sequence of any characters and _ to match any single\ncharacter."
    match_case: Optional[bool] = Field(alias=str("MATCH_CASE"), default=True)
    "Set to `true` (the default) for case sensitive matches, `false` to ignore case."


class WhereTarget(BaseModel):
    """Target filter options.  All specified items must match."""

    and_: Optional[list["WhereTarget"]] = Field(alias=str("AND"), default=None)
    "A list of nested target filters that all must match in order for the AND group as a whole to match."
    or_: Optional[list["WhereTarget"]] = Field(alias=str("OR"), default=None)
    "A list of nested target filters where any one match causes the entire OR group as a whole to match."
    not_: Optional["WhereTarget"] = Field(alias=str("NOT"), default=None)
    "A nested target filter that must not match in order for the NOT itself to match."
    id: Optional["WhereOrderTargetId"] = None
    "Matches the target id."
    program: Optional["WhereProgram"] = None
    "Matches the associated program."
    name: Optional["WhereString"] = None
    "Matches the target name."
    disposition: Optional["WhereEqTargetDisposition"] = None
    "Matches the target disposition."
    calibration_role: Optional["WhereOptionEqCalibrationRole"] = Field(
        alias=str("calibrationRole"), default=None
    )
    "Matches the calibration role."


class WhereUnchargedTime(BaseModel):
    """Uncharged time filter options.  All specified items must match."""

    category: Optional["WhereEqUnchargedTimeCategory"] = None
    "Matches the category."
    duration: Optional["WhereOrderTimeSpan"] = None
    "Matches the length of the interval."


class WhereUser(BaseModel):
    """User filter options.  All specified items must match."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the user is not defined. When `false` matches if the\nuser is defined."
    and_: Optional[list["WhereUser"]] = Field(alias=str("AND"), default=None)
    "A list of nested user filters that all must match in order for the AND group\nas a whole to match."
    or_: Optional[list["WhereUser"]] = Field(alias=str("OR"), default=None)
    "A list of nested user filters that all must match in order for the OR group\nas a whole to match."
    not_: Optional["WhereUser"] = Field(alias=str("NOT"), default=None)
    "A nested user filter that must not match in order for the NOT itself to match."
    id: Optional["WhereOrderUserId"] = None
    "Matches the user Id."
    type_: Optional["WhereEqUserType"] = Field(alias=str("type"), default=None)
    "Matches the user type."
    orcid_id: Optional["WhereOptionString"] = Field(alias=str("orcidId"), default=None)
    profile: Optional["WhereUserProfile"] = None


class WhereUserProfile(BaseModel):
    given_name: Optional["WhereOptionString"] = Field(
        alias=str("givenName"), default=None
    )
    credit_name: Optional["WhereOptionString"] = Field(
        alias=str("creditName"), default=None
    )
    family_name: Optional["WhereOptionString"] = Field(
        alias=str("familyName"), default=None
    )
    email: Optional["WhereOptionString"] = None


class WhereWavelength(BaseModel):
    and_: Optional[list["WhereWavelength"]] = Field(alias=str("AND"), default=None)
    or_: Optional[list["WhereWavelength"]] = Field(alias=str("OR"), default=None)
    not_: Optional["WhereWavelength"] = Field(alias=str("NOT"), default=None)
    picometers: Optional["WhereOrderPosInt"] = None
    angstroms: Optional["WhereOrderPosBigDecimal"] = None
    nanometers: Optional["WhereOrderPosBigDecimal"] = None
    micrometers: Optional["WhereOrderPosBigDecimal"] = None


class WhereOrderObservationWorkflowState(BaseModel):
    """Filters on equality or order comparisons of the workflow state.  All supplied
    criteria must match, but usually only one is selected."""

    eq: Optional[ObservationWorkflowState] = Field(alias=str("EQ"), default=None)
    "Matches if the workflow state is exactly the supplied value."
    neq: Optional[ObservationWorkflowState] = Field(alias=str("NEQ"), default=None)
    "Matches if the workflow state is not the supplied value."
    in_: Optional[list[ObservationWorkflowState]] = Field(alias=str("IN"), default=None)
    "Matches if the workflow state value is any of the supplied options."
    nin: Optional[list[ObservationWorkflowState]] = Field(
        alias=str("NIN"), default=None
    )
    "Matches if the workflow state is none of the supplied values."
    gt: Optional[ObservationWorkflowState] = Field(alias=str("GT"), default=None)
    "Matches if the workflow state is ordered after (>) the supplied value."
    lt: Optional[ObservationWorkflowState] = Field(alias=str("LT"), default=None)
    "Matches if the workflow state is ordered before (<) the supplied value."
    gte: Optional[ObservationWorkflowState] = Field(alias=str("GTE"), default=None)
    "Matches if the workflow state is ordered after or equal (>=) the supplied value."
    lte: Optional[ObservationWorkflowState] = Field(alias=str("LTE"), default=None)
    "Matches if the workflow state is ordered before or equal (<=) the supplied value."


class WhereCalculatedObservationWorkflow(BaseModel):
    """Matches on the current state of the ObservationWorkflow, which may be in the
    process of being updated on the server.  Use the 'calculationState' if, for
    example, only interested in results for which no pending change is expected."""

    is_null: Optional[bool] = Field(alias=str("IS_NULL"), default=None)
    "When `true`, matches if the calculated workflow is not defined. When `false`\nmatches if the calculated workflow is defined."
    calculation_state: Optional["WhereOrderCalculationState"] = Field(
        alias=str("calculationState"), default=None
    )
    "Matches the current state of the background calculation."
    state: Optional["WhereOrderCalculationState"] = None
    "Matches the current state of the background calculation."
    workflow_state: Optional["WhereOrderObservationWorkflowState"] = Field(
        alias=str("workflowState"), default=None
    )
    "Matchs the workflow state itself."


class Flamingos2StepInput(BaseModel):
    instrument_config: "Flamingos2DynamicInput" = Field(alias=str("instrumentConfig"))
    breakpoint: Optional[Breakpoint] = None
    step_config: "StepConfigInput" = Field(alias=str("stepConfig"))
    telescope_config: Optional["TelescopeConfigInput"] = Field(
        alias=str("telescopeConfig"), default=None
    )
    observe_class: ObserveClass = Field(alias=str("observeClass"))


class GmosNorthStepInput(BaseModel):
    instrument_config: "GmosNorthDynamicInput" = Field(alias=str("instrumentConfig"))
    breakpoint: Optional[Breakpoint] = None
    step_config: "StepConfigInput" = Field(alias=str("stepConfig"))
    telescope_config: Optional["TelescopeConfigInput"] = Field(
        alias=str("telescopeConfig"), default=None
    )
    observe_class: ObserveClass = Field(alias=str("observeClass"))


class GmosSouthStepInput(BaseModel):
    instrument_config: "GmosSouthDynamicInput" = Field(alias=str("instrumentConfig"))
    breakpoint: Optional[Breakpoint] = None
    step_config: "StepConfigInput" = Field(alias=str("stepConfig"))
    telescope_config: Optional["TelescopeConfigInput"] = Field(
        alias=str("telescopeConfig"), default=None
    )
    observe_class: ObserveClass = Field(alias=str("observeClass"))


class Igrins2DynamicInput(BaseModel):
    exposure: "TimeSpanInput"


class Igrins2StepInput(BaseModel):
    instrument_config: "Igrins2DynamicInput" = Field(alias=str("instrumentConfig"))
    breakpoint: Optional[Breakpoint] = None
    step_config: "StepConfigInput" = Field(alias=str("stepConfig"))
    telescope_config: Optional["TelescopeConfigInput"] = Field(
        alias=str("telescopeConfig"), default=None
    )
    observe_class: ObserveClass = Field(alias=str("observeClass"))


class Flamingos2AtomInput(BaseModel):
    description: Optional[Any] = None
    steps: list["Flamingos2StepInput"]


class GmosNorthAtomInput(BaseModel):
    description: Optional[Any] = None
    steps: list["GmosNorthStepInput"]


class GmosSouthAtomInput(BaseModel):
    description: Optional[Any] = None
    steps: list["GmosSouthStepInput"]


class Igrins2AtomInput(BaseModel):
    description: Optional[Any] = None
    steps: list["Igrins2StepInput"]


class GnirsAcquisitionMirrorOutInput(BaseModel):
    """Spectroscopy configuration that travels with a GNIRS step when the acquisition
    mirror is out of the beam."""

    prism: GnirsPrism
    grating: GnirsGrating
    wavelength: "WavelengthInput"


class GnirsDynamicInput(BaseModel):
    """GNIRS dynamic step configuration input.

    Exactly one of `fpuSlit` / `fpuOther` / `fpuIfu` must be provided.
    `acquisitionMirrorOut` is provided when the acquisition mirror is "out"
    (spectroscopy mode); its absence indicates the mirror is "in".  `focusMotorSteps`
    is omitted when focus is "Best" (instrument-chosen)."""

    exposure: "TimeSpanInput"
    coadds: Any
    filter_: GnirsFilter = Field(alias=str("filter"))
    decker: GnirsDecker
    fpu_slit: Optional[GnirsFpuSlit] = Field(alias=str("fpuSlit"), default=None)
    fpu_other: Optional[GnirsFpuOther] = Field(alias=str("fpuOther"), default=None)
    fpu_ifu: Optional[GnirsFpuIfu] = Field(alias=str("fpuIfu"), default=None)
    acquisition_mirror_out: Optional["GnirsAcquisitionMirrorOutInput"] = Field(
        alias=str("acquisitionMirrorOut"), default=None
    )
    camera: GnirsCamera
    focus_motor_steps: Optional[int] = Field(alias=str("focusMotorSteps"), default=None)
    read_mode: GnirsReadMode = Field(alias=str("readMode"))


class GnirsStepInput(BaseModel):
    instrument_config: "GnirsDynamicInput" = Field(alias=str("instrumentConfig"))
    breakpoint: Optional[Breakpoint] = None
    step_config: "StepConfigInput" = Field(alias=str("stepConfig"))
    telescope_config: Optional["TelescopeConfigInput"] = Field(
        alias=str("telescopeConfig"), default=None
    )
    observe_class: ObserveClass = Field(alias=str("observeClass"))


class GnirsAtomInput(BaseModel):
    description: Optional[Any] = None
    steps: list["GnirsStepInput"]


class GhostDetectorInput(BaseModel):
    """GHOST detector configuration input for a single step."""

    exposure_time: "TimeSpanInput" = Field(alias=str("exposureTime"))
    exposure_count: Any = Field(alias=str("exposureCount"))
    binning: GhostBinning
    read_mode: GhostReadMode = Field(alias=str("readMode"))


class GhostDynamicInput(BaseModel):
    """GHOST dynamic step configuration input."""

    red: "GhostDetectorInput"
    blue: "GhostDetectorInput"
    ifu_1_fiber_agitator: GhostIfu1FiberAgitator = Field(alias=str("ifu1FiberAgitator"))
    ifu_2_fiber_agitator: GhostIfu2FiberAgitator = Field(alias=str("ifu2FiberAgitator"))


class GhostStepInput(BaseModel):
    instrument_config: "GhostDynamicInput" = Field(alias=str("instrumentConfig"))
    breakpoint: Optional[Breakpoint] = None
    step_config: "StepConfigInput" = Field(alias=str("stepConfig"))
    telescope_config: Optional["TelescopeConfigInput"] = Field(
        alias=str("telescopeConfig"), default=None
    )
    observe_class: ObserveClass = Field(alias=str("observeClass"))


class GhostAtomInput(BaseModel):
    description: Optional[Any] = None
    steps: list["GhostStepInput"]


class ReplaceFlamingos2SequenceInput(BaseModel):
    """Replace Flamingos 2 sequence input.  Select the observation using one of the
    observation ID or the observation reference.  If both are provided, they must
    refer to the same observation."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    sequence_type: SequenceType = Field(alias=str("sequenceType"))
    "Specifies which sequence should be replaced."
    sequence: Optional[list["Flamingos2AtomInput"]] = None
    "The new sequence.  Any unexecuted steps are deleted and replaced with the\nprovided sequence.  Steps that were previously executed, or for which at least\none execution event was received, are preserved."
    abandon_ongoing_step: Optional[bool] = Field(
        alias=str("abandonOngoingStep"), default=False
    )
    "Replace the sequence even while one of its steps is executing.  The executing\nstep is then marked abandoned, although Observe keeps running it, and the\nsteps of the new sequence run after it.  Defaults to false, in which case the\nmutation fails while a step of the sequence is executing."


class ReplaceGmosNorthSequenceInput(BaseModel):
    """Replace GMOS North sequence input.  Select the observation using one of the
    observation ID or the observation reference.  If both are provided, they must
    refer to the same observation."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    sequence_type: SequenceType = Field(alias=str("sequenceType"))
    "Specifies which sequence should be replaced."
    sequence: Optional[list["GmosNorthAtomInput"]] = None
    "The new sequence.  Any unexecuted steps are deleted and replaced with the\nprovided sequence.  Steps that were previously executed, or for which at least\none execution event was received, are preserved."
    abandon_ongoing_step: Optional[bool] = Field(
        alias=str("abandonOngoingStep"), default=False
    )
    "Replace the sequence even while one of its steps is executing.  The executing\nstep is then marked abandoned, although Observe keeps running it, and the\nsteps of the new sequence run after it.  Defaults to false, in which case the\nmutation fails while a step of the sequence is executing."


class ReplaceGmosSouthSequenceInput(BaseModel):
    """Replace GMOS South sequence input.  Select the observation using one of the
    observation ID or the observation reference.  If both are provided, they must
    refer to the same observation."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    sequence_type: SequenceType = Field(alias=str("sequenceType"))
    "Specifies which sequence should be replaced."
    sequence: Optional[list["GmosSouthAtomInput"]] = None
    "The new sequence.  Any unexecuted steps are deleted and replaced with the\nprovided sequence.  Steps that were previously executed, or for which at least\none execution event was received, are preserved."
    abandon_ongoing_step: Optional[bool] = Field(
        alias=str("abandonOngoingStep"), default=False
    )
    "Replace the sequence even while one of its steps is executing.  The executing\nstep is then marked abandoned, although Observe keeps running it, and the\nsteps of the new sequence run after it.  Defaults to false, in which case the\nmutation fails while a step of the sequence is executing."


class ReplaceIgrins2SequenceInput(BaseModel):
    """Replace IGRINS-2 sequence input.  Select the observation using one of the
    observation ID or the observation reference.  If both are provided, they must
    refer to the same observation."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    sequence_type: SequenceType = Field(alias=str("sequenceType"))
    "Specifies which sequence should be replaced."
    sequence: Optional[list["Igrins2AtomInput"]] = None
    "The new sequence.  Any unexecuted steps are deleted and replaced with the\nprovided sequence.  Steps that were previously executed, or for which at least\none execution event was received, are preserved."
    abandon_ongoing_step: Optional[bool] = Field(
        alias=str("abandonOngoingStep"), default=False
    )
    "Replace the sequence even while one of its steps is executing.  The executing\nstep is then marked abandoned, although Observe keeps running it, and the\nsteps of the new sequence run after it.  Defaults to false, in which case the\nmutation fails while a step of the sequence is executing."


class ReplaceGnirsSequenceInput(BaseModel):
    """Replace GNIRS sequence input.  Select the observation using one of the
    observation ID or the observation reference.  If both are provided, they must
    refer to the same observation."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    sequence_type: SequenceType = Field(alias=str("sequenceType"))
    "Specifies which sequence should be replaced."
    sequence: Optional[list["GnirsAtomInput"]] = None
    "The new sequence.  Any unexecuted steps are deleted and replaced with the\nprovided sequence.  Steps that were previously executed, or for which at least\none execution event was received, are preserved."
    abandon_ongoing_step: Optional[bool] = Field(
        alias=str("abandonOngoingStep"), default=False
    )
    "Replace the sequence even while one of its steps is executing.  The executing\nstep is then marked abandoned, although Observe keeps running it, and the\nsteps of the new sequence run after it.  Defaults to false, in which case the\nmutation fails while a step of the sequence is executing."


class ReplaceGhostSequenceInput(BaseModel):
    """Replace GHOST sequence input.  Select the observation using one of the
    observation ID or the observation reference.  If both are provided, they must
    refer to the same observation."""

    observation_id: Optional[Any] = Field(alias=str("observationId"), default=None)
    observation_reference: Optional[Any] = Field(
        alias=str("observationReference"), default=None
    )
    sequence_type: SequenceType = Field(alias=str("sequenceType"))
    "Specifies which sequence should be replaced."
    sequence: Optional[list["GhostAtomInput"]] = None
    "The new sequence.  Any unexecuted steps are deleted and replaced with the\nprovided sequence.  Steps that were previously executed, or for which at least\none execution event was received, are preserved."
    abandon_ongoing_step: Optional[bool] = Field(
        alias=str("abandonOngoingStep"), default=False
    )
    "Replace the sequence even while one of its steps is executing.  The executing\nstep is then marked abandoned, although Observe keeps running it, and the\nsteps of the new sequence run after it.  Defaults to false, in which case the\nmutation fails while a step of the sequence is executing."


AddProgramUserInput.model_rebuild()
AddEventBatchEntryInput.model_rebuild()
AddEventBatchInput.model_rebuild()
AddTimeChargeCorrectionInput.model_rebuild()
AllocationInput.model_rebuild()
BandNormalizedIntegratedInput.model_rebuild()
BandNormalizedSurfaceInput.model_rebuild()
GeminiCallPropertiesInput.model_rebuild()
KeckCallPropertiesInput.model_rebuild()
SubaruCallPropertiesInput.model_rebuild()
CallForProposalsPropertiesInput.model_rebuild()
SiteCoordinateLimitsInput.model_rebuild()
CoordinateLimitsInput.model_rebuild()
CloneObservationInput.model_rebuild()
CloneTargetInput.model_rebuild()
ConstraintSetInput.model_rebuild()
ConditionsEntryInput.model_rebuild()
ConditionsMeasurementInput.model_rebuild()
ConditionsIntuitionInput.model_rebuild()
ConditionsExpectationInput.model_rebuild()
CoordinatesInput.model_rebuild()
CreateCallForProposalsInput.model_rebuild()
CreateObservationInput.model_rebuild()
CreateProgramInput.model_rebuild()
CreateProgramNoteInput.model_rebuild()
CreateProposalInput.model_rebuild()
CreateTargetInput.model_rebuild()
ElevationRangeInput.model_rebuild()
EmissionLineIntegratedInput.model_rebuild()
EmissionLineSurfaceInput.model_rebuild()
EmissionLinesIntegratedInput.model_rebuild()
EmissionLinesSurfaceInput.model_rebuild()
ExposureTimeModeInput.model_rebuild()
TimeAndCountExposureTimeModeInput.model_rebuild()
FluxDensity.model_rebuild()
GaussianInput.model_rebuild()
GmosNodAndShuffleConfigInput.model_rebuild()
GmosNorthDynamicInput.model_rebuild()
GmosNorthFpuInput.model_rebuild()
GmosNorthGratingConfigInput.model_rebuild()
GmosNorthLongSlitAcquisitionInput.model_rebuild()
GmosNorthLongSlitInput.model_rebuild()
GmosNorthImagingInput.model_rebuild()
GmosSouthDynamicInput.model_rebuild()
GmosSouthFpuInput.model_rebuild()
GmosSouthGratingConfigInput.model_rebuild()
GmosSouthLongSlitAcquisitionInput.model_rebuild()
GmosSouthLongSlitInput.model_rebuild()
GmosNorthIfuInput.model_rebuild()
GmosNorthIfuAcquisitionInput.model_rebuild()
GmosSouthIfuInput.model_rebuild()
GmosSouthIfuAcquisitionInput.model_rebuild()
GmosNorthMosInput.model_rebuild()
GmosNorthMosAcquisitionInput.model_rebuild()
GmosSouthMosInput.model_rebuild()
GmosSouthMosAcquisitionInput.model_rebuild()
GmosSouthImagingFilterInput.model_rebuild()
GmosSouthImagingInput.model_rebuild()
CloneGroupInput.model_rebuild()
UserSuppliedEphemerisElement.model_rebuild()
UserSuppliedEphemeris.model_rebuild()
NonsiderealInput.model_rebuild()
SchedulingConstraintsInput.model_rebuild()
ObservationPropertiesInput.model_rebuild()
ObservationTimesInput.model_rebuild()
OffsetInput.model_rebuild()
ImagingPatternInput.model_rebuild()
TelescopeConfigGeneratorInput.model_rebuild()
EnumeratedTelescopeConfigGeneratorInput.model_rebuild()
RandomTelescopeConfigGeneratorInput.model_rebuild()
SpiralTelescopeConfigGeneratorInput.model_rebuild()
UniformTelescopeConfigGeneratorInput.model_rebuild()
FixedGridTelescopeConfigGeneratorInput.model_rebuild()
PosAngleConstraintInput.model_rebuild()
ProgramPropertiesInput.model_rebuild()
ProgramUserPropertiesInput.model_rebuild()
ProperMotionInput.model_rebuild()
GeminiProposalTypeInput.model_rebuild()
KeckProposalTypeInput.model_rebuild()
SubaruProposalTypeInput.model_rebuild()
ClassicalInput.model_rebuild()
LargeProgramInput.model_rebuild()
QueueInput.model_rebuild()
ProposalPropertiesInput.model_rebuild()
ObservingModeInput.model_rebuild()
VisitorInput.model_rebuild()
DaytimeCalibrationInput.model_rebuild()
CalibrationSetInput.model_rebuild()
ExchangeInput.model_rebuild()
ScienceRequirementsInput.model_rebuild()
SetAllocationsInput.model_rebuild()
SetTacFeedbackInput.model_rebuild()
GuideTargetSelectionInput.model_rebuild()
SetGuideTargetInput.model_rebuild()
SetProgramReferenceInput.model_rebuild()
ProgramReferencePropertiesInput.model_rebuild()
SiderealInput.model_rebuild()
OpportunityInput.model_rebuild()
RegionInput.model_rebuild()
RightAscensionArcInput.model_rebuild()
DeclinationArcInput.model_rebuild()
SignalToNoiseExposureTimeModeInput.model_rebuild()
SourceProfileInput.model_rebuild()
SpectralDefinitionIntegratedInput.model_rebuild()
SpectralDefinitionSurfaceInput.model_rebuild()
SpectroscopyScienceRequirementsInput.model_rebuild()
StepConfigInput.model_rebuild()
ObscalcUpdateInput.model_rebuild()
ExecutionEventAddedInput.model_rebuild()
TargetEnvironmentInput.model_rebuild()
TargetPropertiesInput.model_rebuild()
TelescopeConfigInput.model_rebuild()
TimingWindowRepeatInput.model_rebuild()
TimingWindowEndInput.model_rebuild()
TimingWindowInput.model_rebuild()
UnnormalizedSedInput.model_rebuild()
UpdateAsterismsInput.model_rebuild()
UpdateAttachmentsInput.model_rebuild()
UpdateCallsForProposalsInput.model_rebuild()
UpdateDatasetsInput.model_rebuild()
UpdateGroupsInput.model_rebuild()
UpdateObservationsInput.model_rebuild()
UpdateConfigurationRequestsInput.model_rebuild()
UpdateObservationsTimesInput.model_rebuild()
UpdateProgramUsersInput.model_rebuild()
UpdateProgramNotesInput.model_rebuild()
UpdateProgramsInput.model_rebuild()
UpdateProposalInput.model_rebuild()
UpdateTargetsInput.model_rebuild()
WhereDatasetChronicleEntry.model_rebuild()
Flamingos2DynamicInput.model_rebuild()
Flamingos2FpuMaskInput.model_rebuild()
Flamingos2LongSlitAcquisitionInput.model_rebuild()
Flamingos2LongSlitInput.model_rebuild()
Flamingos2MosAcquisitionInput.model_rebuild()
Flamingos2MosInput.model_rebuild()
Flamingos2ImagingFilterInput.model_rebuild()
Flamingos2ImagingInput.model_rebuild()
GhostDetectorConfigInput.model_rebuild()
GhostIfuInput.model_rebuild()
Igrins2LongSlitInput.model_rebuild()
Igrins2SvcInput.model_rebuild()
GnirsImagingFilterInput.model_rebuild()
GnirsImagingAcquisitionInput.model_rebuild()
GnirsImagingInput.model_rebuild()
GnirsCentralWavelengthConfigInput.model_rebuild()
GnirsSpectroscopyAcquisitionInput.model_rebuild()
TelescopeConfigAlongSlitInput.model_rebuild()
SlitTelescopeConfigsInput.model_rebuild()
GnirsSpectroscopyLongSlitInput.model_rebuild()
GnirsSpectroscopyIfuInput.model_rebuild()
GnirsSpectroscopyInput.model_rebuild()
GnirsLongSlitInput.model_rebuild()
GnirsIfuInput.model_rebuild()
GmosIfuAnalysisInput.model_rebuild()
ImagingVariantInput.model_rebuild()
GroupedImagingVariantInput.model_rebuild()
InterleavedImagingVariantInput.model_rebuild()
PreImagingVariantInput.model_rebuild()
GmosNorthImagingFilterInput.model_rebuild()
GroupConstraintViolationInput.model_rebuild()
WaiveGroupConstraintInput.model_rebuild()
WhereCalculatedGroupStanding.model_rebuild()
GroupConstraintsInput.model_rebuild()
AndGroupConstraintsInput.model_rebuild()
GroupPropertiesInput.model_rebuild()
CreateGroupInput.model_rebuild()
ScorpioLongSlitInput.model_rebuild()
ScorpioImagingInput.model_rebuild()
ImagingScienceRequirementsInput.model_rebuild()
TooTriggerEditInput.model_rebuild()
WhereTooTrigger.model_rebuild()
WhereTooTriggerChronicleEntry.model_rebuild()
CreateConfigurationRequestInput.model_rebuild()
TacFeedbackInput.model_rebuild()
TacRecommendedTimeInput.model_rebuild()
TimeChargeCorrectionInput.model_rebuild()
WhereAngle.model_rebuild()
WhereCallForProposals.model_rebuild()
WhereGeminiCallProperties.model_rebuild()
WhereAttachment.model_rebuild()
WhereDataset.model_rebuild()
WhereDatasetReference.model_rebuild()
WhereExecutionEvent.model_rebuild()
WhereObservation.model_rebuild()
WhereConfigurationRequest.model_rebuild()
WhereCone.model_rebuild()
WhereObservationReference.model_rebuild()
WhereGroup.model_rebuild()
WhereGroupConstraints.model_rebuild()
WhereAndGroupConstraints.model_rebuild()
WhereOrGroupConstraints.model_rebuild()
WhereGroupConstraintWaiver.model_rebuild()
WhereGroupConstraintViolation.model_rebuild()
WhereGroupElementId.model_rebuild()
WhereObservingNight.model_rebuild()
WhereAttribution.model_rebuild()
WhereOptionAttribution.model_rebuild()
WhereObservationQa.model_rebuild()
WhereDatasetQaCounts.model_rebuild()
WhereOrderTimeSpan.model_rebuild()
WhereOptionOrderTimeSpan.model_rebuild()
WhereProposalReference.model_rebuild()
WherePartnerLink.model_rebuild()
WhereProgram.model_rebuild()
WhereProgramReference.model_rebuild()
WhereProgramNote.model_rebuild()
WhereProgramUser.model_rebuild()
WhereProposal.model_rebuild()
WhereProposalPartnerEntry.model_rebuild()
WhereProposalPartners.model_rebuild()
WhereSpectroscopyConfigOption.model_rebuild()
WhereImagingConfigOption.model_rebuild()
WhereTarget.model_rebuild()
WhereUnchargedTime.model_rebuild()
WhereUser.model_rebuild()
WhereUserProfile.model_rebuild()
WhereWavelength.model_rebuild()
WhereCalculatedObservationWorkflow.model_rebuild()
Flamingos2StepInput.model_rebuild()
GmosNorthStepInput.model_rebuild()
GmosSouthStepInput.model_rebuild()
Igrins2DynamicInput.model_rebuild()
Igrins2StepInput.model_rebuild()
Flamingos2AtomInput.model_rebuild()
GmosNorthAtomInput.model_rebuild()
GmosSouthAtomInput.model_rebuild()
Igrins2AtomInput.model_rebuild()
GnirsAcquisitionMirrorOutInput.model_rebuild()
GnirsDynamicInput.model_rebuild()
GnirsStepInput.model_rebuild()
GnirsAtomInput.model_rebuild()
GhostDetectorInput.model_rebuild()
GhostDynamicInput.model_rebuild()
GhostStepInput.model_rebuild()
GhostAtomInput.model_rebuild()
ReplaceFlamingos2SequenceInput.model_rebuild()
ReplaceGmosNorthSequenceInput.model_rebuild()
ReplaceGmosSouthSequenceInput.model_rebuild()
ReplaceIgrins2SequenceInput.model_rebuild()
ReplaceGnirsSequenceInput.model_rebuild()
ReplaceGhostSequenceInput.model_rebuild()
