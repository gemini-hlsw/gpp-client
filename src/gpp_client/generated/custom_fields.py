from typing import Any, Optional, Union

from .base_operation import GraphQLField
from .custom_typing_fields import (
    AddConditionsEntryResultGraphQLField,
    AddDatasetEventResultGraphQLField,
    AddEventBatchResultGraphQLField,
    AddProgramUserResultGraphQLField,
    AddSequenceEventResultGraphQLField,
    AddSlewEventResultGraphQLField,
    AddStepEventResultGraphQLField,
    AddTimeChargeCorrectionResultGraphQLField,
    AeonMultiFacilityGraphQLField,
    AirMassRangeGraphQLField,
    AllConfigChangeEstimatesGraphQLField,
    AllDetectorEstimatesGraphQLField,
    AllocationGraphQLField,
    AltairGraphQLField,
    AndGroupConstraintsGraphQLField,
    AngleGraphQLField,
    ArchiveDuplicationGraphQLField,
    ArchiveMatchGraphQLField,
    AtomEventGraphQLField,
    AtomRecordGraphQLField,
    AtomRecordSelectResultGraphQLField,
    AttachmentGraphQLField,
    AttributionGraphQLField,
    BandBrightnessIntegratedGraphQLField,
    BandBrightnessSurfaceGraphQLField,
    BandedTimeGraphQLField,
    BandNormalizedGraphQLField,
    BandNormalizedIntegratedGraphQLField,
    BandNormalizedSurfaceGraphQLField,
    BasePositionGraphQLField,
    BiasGraphQLField,
    CalculatedBandedTimeGraphQLField,
    CalculatedCategorizedTimeRangeGraphQLField,
    CalculatedExecutedStepsGraphQLField,
    CalculatedExecutionDigestGraphQLField,
    CalculatedGroupProgressGraphQLField,
    CalculatedGroupStandingGraphQLField,
    CalculatedObservationWorkflowGraphQLField,
    CalibrationDigestGraphQLField,
    CalibrationEstimateGraphQLField,
    CalibrationProgramReferenceGraphQLField,
    CalibrationSetGcalGraphQLField,
    CalibrationSetGraphQLField,
    CallForProposalsExchangePartnerGraphQLField,
    CallForProposalsGraphQLField,
    CallForProposalsPartnerGraphQLField,
    CallsForProposalsSelectResultGraphQLField,
    CatalogInfoGraphQLField,
    CategorizedTimeGraphQLField,
    CategorizedTimeRangeGraphQLField,
    ChangePrincipalInvestigatorResultGraphQLField,
    ChangeProgramUserRoleResultGraphQLField,
    ClassicalGraphQLField,
    CloneGroupResultGraphQLField,
    CloneObservationResultGraphQLField,
    CloneTargetResultGraphQLField,
    CommissioningProgramReferenceGraphQLField,
    ConditionsEntryGraphQLField,
    ConditionsExpectationGraphQLField,
    ConditionsIntuitionGraphQLField,
    ConditionsMeasurementGraphQLField,
    ConfigChangeEstimateGraphQLField,
    ConfigurationConditionsGraphQLField,
    ConfigurationFlamingos2ImagingGraphQLField,
    ConfigurationFlamingos2LongSlitGraphQLField,
    ConfigurationFlamingos2MosGraphQLField,
    ConfigurationGhostIfuGraphQLField,
    ConfigurationGmosNorthIfuGraphQLField,
    ConfigurationGmosNorthImagingGraphQLField,
    ConfigurationGmosNorthLongSlitGraphQLField,
    ConfigurationGmosNorthMosGraphQLField,
    ConfigurationGmosSouthIfuGraphQLField,
    ConfigurationGmosSouthImagingGraphQLField,
    ConfigurationGmosSouthLongSlitGraphQLField,
    ConfigurationGmosSouthMosGraphQLField,
    ConfigurationGnirsIfuGraphQLField,
    ConfigurationGnirsImagingGraphQLField,
    ConfigurationGnirsLongSlitGraphQLField,
    ConfigurationGraphQLField,
    ConfigurationIgrins2LongSlitGraphQLField,
    ConfigurationObservingModeGraphQLField,
    ConfigurationRequestGraphQLField,
    ConfigurationRequestSelectResultGraphQLField,
    ConfigurationTargetGraphQLField,
    ConfigurationVisitorGraphQLField,
    ConstraintSetGraphQLField,
    CoordinateLimitsGraphQLField,
    CoordinatesGraphQLField,
    CopiedObservationGraphQLField,
    CopyObservationsResultGraphQLField,
    CreateCallForProposalsResultGraphQLField,
    CreateGroupResultGraphQLField,
    CreateObservationResultGraphQLField,
    CreateProgramNoteResultGraphQLField,
    CreateProgramResultGraphQLField,
    CreateProposalResultGraphQLField,
    CreateTargetResultGraphQLField,
    CreateUserInvitationResultGraphQLField,
    DarkGraphQLField,
    DatasetChronicleEntryGraphQLField,
    DatasetChronicleEntrySelectResultGraphQLField,
    DatasetEstimateGraphQLField,
    DatasetEventGraphQLField,
    DatasetGraphQLField,
    DatasetQaCountsGraphQLField,
    DatasetReferenceGraphQLField,
    DatasetSelectResultGraphQLField,
    DateIntervalGraphQLField,
    DaytimeCalibrationGhostGraphQLField,
    DaytimeCalibrationGnirsGraphQLField,
    DaytimeCalibrationGraphQLField,
    DeclinationArcGraphQLField,
    DeclinationGraphQLField,
    DeclineTooTriggerResultGraphQLField,
    DeleteProgramUserResultGraphQLField,
    DeleteProposalResultGraphQLField,
    DeleteSequenceResultGraphQLField,
    DeleteTacFeedbackResultGraphQLField,
    DemoScienceGraphQLField,
    DetectorEstimateGraphQLField,
    DirectorsTimeGraphQLField,
    ElevationRangeGraphQLField,
    EmailGraphQLField,
    EmissionLineIntegratedGraphQLField,
    EmissionLinesIntegratedGraphQLField,
    EmissionLinesSurfaceGraphQLField,
    EmissionLineSurfaceGraphQLField,
    EngineeringProgramReferenceGraphQLField,
    EnumeratedTelescopeConfigGeneratorGraphQLField,
    ExampleProgramReferenceGraphQLField,
    ExchangeGraphQLField,
    ExecutedStepsGraphQLField,
    ExecutionConfigGraphQLField,
    ExecutionDigestGraphQLField,
    ExecutionEventGraphQLField,
    ExecutionEventSelectResultGraphQLField,
    ExecutionGraphQLField,
    ExecutionTimestampsGraphQLField,
    ExposureTimeModeGraphQLField,
    FastTurnaroundGraphQLField,
    FixedGridTelescopeConfigGeneratorGraphQLField,
    Flamingos2AtomGraphQLField,
    Flamingos2CustomMaskGraphQLField,
    Flamingos2DynamicGraphQLField,
    Flamingos2ExecutionConfigGraphQLField,
    Flamingos2ExecutionSequenceGraphQLField,
    Flamingos2FpuMaskGraphQLField,
    Flamingos2ImagingFilterGraphQLField,
    Flamingos2ImagingGraphQLField,
    Flamingos2LongSlitAcquisitionGraphQLField,
    Flamingos2LongSlitGraphQLField,
    Flamingos2MosAcquisitionGraphQLField,
    Flamingos2MosGraphQLField,
    Flamingos2StaticGraphQLField,
    Flamingos2StepGraphQLField,
    FluxDensityContinuumIntegratedGraphQLField,
    FluxDensityContinuumSurfaceGraphQLField,
    FluxDensityEntryGraphQLField,
    GaussianSourceGraphQLField,
    GcalGraphQLField,
    GeminiCallPropertiesGraphQLField,
    GeminiProposalTypeGraphQLField,
    GhostAtomGraphQLField,
    GhostDetectorConfigGraphQLField,
    GhostDetectorGraphQLField,
    GhostDualTargetGraphQLField,
    GhostDynamicGraphQLField,
    GhostExecutionConfigGraphQLField,
    GhostExecutionSequenceGraphQLField,
    GhostIfuGraphQLField,
    GhostIfuMappingGraphQLField,
    GhostSingleTargetGraphQLField,
    GhostSkyPlusTargetGraphQLField,
    GhostStaticGraphQLField,
    GhostStepGraphQLField,
    GhostTargetPlusSkyGraphQLField,
    GmosCcdModeGraphQLField,
    GmosCustomMaskGraphQLField,
    GmosIfuAnalysisGraphQLField,
    GmosNodAndShuffleConfigGraphQLField,
    GmosNodAndShuffleGraphQLField,
    GmosNorthAtomGraphQLField,
    GmosNorthDynamicGraphQLField,
    GmosNorthExecutionConfigGraphQLField,
    GmosNorthExecutionSequenceGraphQLField,
    GmosNorthFpuGraphQLField,
    GmosNorthGratingConfigGraphQLField,
    GmosNorthIfuAcquisitionGraphQLField,
    GmosNorthIfuGraphQLField,
    GmosNorthImagingFilterGraphQLField,
    GmosNorthImagingGraphQLField,
    GmosNorthLongSlitAcquisitionGraphQLField,
    GmosNorthLongSlitGraphQLField,
    GmosNorthMosAcquisitionGraphQLField,
    GmosNorthMosGraphQLField,
    GmosNorthStaticGraphQLField,
    GmosNorthStepGraphQLField,
    GmosSouthAtomGraphQLField,
    GmosSouthDynamicGraphQLField,
    GmosSouthExecutionConfigGraphQLField,
    GmosSouthExecutionSequenceGraphQLField,
    GmosSouthFpuGraphQLField,
    GmosSouthGratingConfigGraphQLField,
    GmosSouthIfuAcquisitionGraphQLField,
    GmosSouthIfuGraphQLField,
    GmosSouthImagingFilterGraphQLField,
    GmosSouthImagingGraphQLField,
    GmosSouthLongSlitAcquisitionGraphQLField,
    GmosSouthLongSlitGraphQLField,
    GmosSouthMosAcquisitionGraphQLField,
    GmosSouthMosGraphQLField,
    GmosSouthStaticGraphQLField,
    GmosSouthStepGraphQLField,
    GnirsAcquisitionMirrorOutGraphQLField,
    GnirsAtomGraphQLField,
    GnirsCentralWavelengthConfigGraphQLField,
    GnirsDynamicGraphQLField,
    GnirsExecutionConfigGraphQLField,
    GnirsExecutionSequenceGraphQLField,
    GnirsIfuGraphQLField,
    GnirsImagingAcquisitionGraphQLField,
    GnirsImagingFilterGraphQLField,
    GnirsImagingGraphQLField,
    GnirsLongSlitGraphQLField,
    GnirsSpectroscopyAcquisitionGraphQLField,
    GnirsSpectroscopyGraphQLField,
    GnirsSpectroscopyIfuGraphQLField,
    GnirsSpectroscopyLongSlitGraphQLField,
    GnirsStaticGraphQLField,
    GnirsStepGraphQLField,
    GoaPropertiesGraphQLField,
    GroupConstraintsGraphQLField,
    GroupConstraintViolationGraphQLField,
    GroupConstraintWaiverGraphQLField,
    GroupedImagingVariantGraphQLField,
    GroupElementGraphQLField,
    GroupElementIdGraphQLField,
    GroupGraphQLField,
    GroupProgressGraphQLField,
    GroupSelectResultGraphQLField,
    GroupStandingGraphQLField,
    GroupWindowGraphQLField,
    GroupWindowIntervalGraphQLField,
    GuideAvailabilityPeriodGraphQLField,
    GuideEnvironmentGraphQLField,
    GuideTargetGraphQLField,
    GuideTargetSelectionGraphQLField,
    HasExchangePartnerGraphQLField,
    HasGeminiPartnerGraphQLField,
    HasNonPartnerGraphQLField,
    HasUnspecifiedPartnerGraphQLField,
    HourAngleRangeGraphQLField,
    Igrins2AtomGraphQLField,
    Igrins2DynamicGraphQLField,
    Igrins2ExecutionConfigGraphQLField,
    Igrins2ExecutionSequenceGraphQLField,
    Igrins2LongSlitGraphQLField,
    Igrins2StaticGraphQLField,
    Igrins2StepGraphQLField,
    Igrins2SvcConfigGraphQLField,
    ImagingConfigOptionFlamingos2GraphQLField,
    ImagingConfigOptionGmosNorthGraphQLField,
    ImagingConfigOptionGmosSouthGraphQLField,
    ImagingConfigOptionGnirsGraphQLField,
    ImagingConfigOptionGraphQLField,
    ImagingPatternGraphQLField,
    ImagingScienceRequirementsGraphQLField,
    ImagingSegmentGraphQLField,
    ImagingVariantGraphQLField,
    InsertSmartGcalResultGraphQLField,
    InterleavedImagingVariantGraphQLField,
    ItcFlamingos2ImagingGraphQLField,
    ItcFlamingos2ImagingResultSetGraphQLField,
    ItcGhostIfuGraphQLField,
    ItcGmosNorthImagingGraphQLField,
    ItcGmosNorthImagingResultSetGraphQLField,
    ItcGmosSouthImagingGraphQLField,
    ItcGmosSouthImagingResultSetGraphQLField,
    ItcGnirsImagingGraphQLField,
    ItcGnirsImagingResultSetGraphQLField,
    ItcGnirsSpectroscopyGraphQLField,
    ItcGnirsSpectroscopyResultSetGraphQLField,
    ItcGraphQLField,
    ItcPeakPixelGraphQLField,
    ItcResultGraphQLField,
    ItcResultSetGraphQLField,
    ItcScienceOnlySpectroscopyGraphQLField,
    ItcSpectroscopyGraphQLField,
    KeckCallPropertiesGraphQLField,
    KeckProgramReferenceGraphQLField,
    KeckProposalTypeGraphQLField,
    LargeProgramGraphQLField,
    LibraryProgramReferenceGraphQLField,
    LineFluxIntegratedGraphQLField,
    LineFluxSurfaceGraphQLField,
    LinkUserResultGraphQLField,
    MaskDefinitionGraphQLField,
    MaskNodAndShuffleGraphQLField,
    MaskSlitGraphQLField,
    MonitoringProgramReferenceGraphQLField,
    MosMaskSelectResultGraphQLField,
    NonsiderealGraphQLField,
    ObservationGraphQLField,
    ObservationGuideTargetSelectionGraphQLField,
    ObservationQaGraphQLField,
    ObservationReferenceGraphQLField,
    ObservationSelectResultGraphQLField,
    ObservationTimeEstimateGraphQLField,
    ObservationValidationGraphQLField,
    ObservationWorkflowGraphQLField,
    ObservingModeGraphQLField,
    ObservingNightGraphQLField,
    OffsetGraphQLField,
    OffsetPGraphQLField,
    OffsetQGraphQLField,
    OpportunityGraphQLField,
    OrGroupConstraintsGraphQLField,
    ParallaxGraphQLField,
    PartnerLinkGraphQLField,
    PartnerSplitGraphQLField,
    PoorWeatherGraphQLField,
    PosAngleConstraintGraphQLField,
    PreImagingVariantGraphQLField,
    ProgramGraphQLField,
    ProgramNoteGraphQLField,
    ProgramNoteSelectResultGraphQLField,
    ProgramReferenceGraphQLField,
    ProgramSelectResultGraphQLField,
    ProgramUserGraphQLField,
    ProgramUserSelectResultGraphQLField,
    ProperMotionDeclinationGraphQLField,
    ProperMotionGraphQLField,
    ProperMotionRAGraphQLField,
    ProposalGraphQLField,
    ProposalReferenceGraphQLField,
    ProposalStatusChangeGraphQLField,
    ProposalSummaryFailureGraphQLField,
    ProposalSummaryGenerationGraphQLField,
    ProposalSummaryPropertiesGraphQLField,
    QueueGraphQLField,
    RadialVelocityGraphQLField,
    RandomTelescopeConfigGeneratorGraphQLField,
    RecordDatasetResultGraphQLField,
    RecordVisitResultGraphQLField,
    RedeemUserInvitationResultGraphQLField,
    RefreshArchiveDuplicationResultGraphQLField,
    RegenerateProposalSummariesResultGraphQLField,
    RegionGraphQLField,
    ReplaceFlamingos2SequenceResultGraphQLField,
    ReplaceGhostSequenceResultGraphQLField,
    ReplaceGmosNorthSequenceResultGraphQLField,
    ReplaceGmosSouthSequenceResultGraphQLField,
    ReplaceGnirsSequenceResultGraphQLField,
    ReplaceIgrins2SequenceResultGraphQLField,
    ResetAcquisitionResultGraphQLField,
    RevokeGroupConstraintWaiverResultGraphQLField,
    RevokeUserInvitationResultGraphQLField,
    RightAscensionArcGraphQLField,
    RightAscensionGraphQLField,
    SchedulingConstraintsGraphQLField,
    ScienceGraphQLField,
    ScienceProgramReferenceGraphQLField,
    ScienceRequirementsGraphQLField,
    ScorpioAtomGraphQLField,
    ScorpioDynamicGraphQLField,
    ScorpioExecutionConfigGraphQLField,
    ScorpioExecutionSequenceGraphQLField,
    ScorpioImagingGraphQLField,
    ScorpioLongSlitGraphQLField,
    ScorpioStaticGraphQLField,
    ScorpioStepGraphQLField,
    ScorpioVisChannelGraphQLField,
    SequenceDigestGraphQLField,
    SequenceEventGraphQLField,
    SetAllocationsResultGraphQLField,
    SetGuideTargetResultGraphQLField,
    SetProgramReferenceResultGraphQLField,
    SetProgramResourceLimitResultGraphQLField,
    SetProposalStatusResultGraphQLField,
    SetupTimeGraphQLField,
    SiderealGraphQLField,
    SignalToNoiseAtGraphQLField,
    SignalToNoiseExposureTimeModeGraphQLField,
    SiteCoordinateLimitsGraphQLField,
    SlewEventGraphQLField,
    SlitTelescopeConfigsGraphQLField,
    SmartGcalGraphQLField,
    SourceProfileGraphQLField,
    SpectralDefinitionIntegratedGraphQLField,
    SpectralDefinitionSurfaceGraphQLField,
    SpectroscopyConfigOptionFlamingos2GraphQLField,
    SpectroscopyConfigOptionGhostGraphQLField,
    SpectroscopyConfigOptionGmosNorthGraphQLField,
    SpectroscopyConfigOptionGmosSouthGraphQLField,
    SpectroscopyConfigOptionGnirsGraphQLField,
    SpectroscopyConfigOptionGraphQLField,
    SpectroscopyConfigOptionScorpioGraphQLField,
    SpectroscopyScienceRequirementsGraphQLField,
    SpiralTelescopeConfigGeneratorGraphQLField,
    StepConfigGraphQLField,
    StepDigestGraphQLField,
    StepDigestsGraphQLField,
    StepEstimateGraphQLField,
    StepEventGraphQLField,
    StepRecordGraphQLField,
    StepRecordSelectResultGraphQLField,
    StepViolationGraphQLField,
    SubaruCallPropertiesGraphQLField,
    SubaruProgramReferenceGraphQLField,
    SubaruProposalTypeGraphQLField,
    SystemProgramReferenceGraphQLField,
    SystemVerificationGraphQLField,
    TacFeedbackGraphQLField,
    TacFeedbackResultGraphQLField,
    TacRecommendedTimeGraphQLField,
    TargetEnvironmentGraphQLField,
    TargetGraphQLField,
    TargetSelectResultGraphQLField,
    TelescopeConfigAlongSlitGraphQLField,
    TelescopeConfigGeneratorGraphQLField,
    TelescopeConfigGraphQLField,
    TelescopeConfigSpecGraphQLField,
    TelluricTypeGraphQLField,
    TimeAndCountExposureTimeModeGraphQLField,
    TimeChargeCorrectionGraphQLField,
    TimeChargeDaylightDiscountGraphQLField,
    TimeChargeDiscountGraphQLField,
    TimeChargeInvoiceGraphQLField,
    TimeChargeNoDataDiscountGraphQLField,
    TimeChargeOverlapDiscountGraphQLField,
    TimeChargeQaDiscountGraphQLField,
    TimeSpanGraphQLField,
    TimestampIntervalGraphQLField,
    TimingWindowEndAfterGraphQLField,
    TimingWindowEndAtGraphQLField,
    TimingWindowEndUnion,
    TimingWindowGraphQLField,
    TimingWindowRepeatGraphQLField,
    TooTriggerChronicleEntryGraphQLField,
    TooTriggerChronicleEntrySelectResultGraphQLField,
    TooTriggerGraphQLField,
    TooTriggerSelectResultGraphQLField,
    UnattributedTimeGraphQLField,
    UnchargedEndOfNightGraphQLField,
    UnchargedGapGraphQLField,
    UnchargedStartOfNightGraphQLField,
    UnchargedTimeGraphQLField,
    UnchargedTimeSelectResultGraphQLField,
    UnchargedTimeTotalsGraphQLField,
    UnfreezeTimeAccountingResultGraphQLField,
    UniformTelescopeConfigGeneratorGraphQLField,
    UnlinkUserResultGraphQLField,
    UnnormalizedSedGraphQLField,
    UpdateAsterismsResultGraphQLField,
    UpdateAttachmentsResultGraphQLField,
    UpdateCallsForProposalsResultGraphQLField,
    UpdateConfigurationRequestsResultGraphQLField,
    UpdateDatasetsResultGraphQLField,
    UpdateGroupsResultGraphQLField,
    UpdateObservationsResultGraphQLField,
    UpdateProgramNotesResultGraphQLField,
    UpdateProgramsResultGraphQLField,
    UpdateProgramUsersResultGraphQLField,
    UpdateProposalResultGraphQLField,
    UpdateTargetsResultGraphQLField,
    UserGraphQLField,
    UserInvitationGraphQLField,
    UserProfileGraphQLField,
    VisitGraphQLField,
    VisitorGraphQLField,
    VisitSelectResultGraphQLField,
    WaiveGroupConstraintResultGraphQLField,
    WavelengthDitherGraphQLField,
    WavelengthGraphQLField,
)


class AddConditionsEntryResultFields(GraphQLField):
    @classmethod
    def conditions_entry(cls) -> "ConditionsEntryFields":
        return ConditionsEntryFields("conditionsEntry")

    def fields(
        self,
        *subfields: Union[
            AddConditionsEntryResultGraphQLField, "ConditionsEntryFields"
        ],
    ) -> "AddConditionsEntryResultFields":
        """Subfields should come from the AddConditionsEntryResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AddConditionsEntryResultFields":
        self._alias = alias
        return self


class AddDatasetEventResultFields(GraphQLField):
    """The result of adding a dataset event."""

    @classmethod
    def event(cls) -> "DatasetEventFields":
        """The new dataset event that was added."""
        return DatasetEventFields("event")

    def fields(
        self, *subfields: Union[AddDatasetEventResultGraphQLField, "DatasetEventFields"]
    ) -> "AddDatasetEventResultFields":
        """Subfields should come from the AddDatasetEventResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AddDatasetEventResultFields":
        self._alias = alias
        return self


class AddEventBatchResultFields(GraphQLField):
    """The result of adding a batch of events."""

    @classmethod
    def events(cls) -> "ExecutionEventInterface":
        """The new events that were added, in the order they were recorded."""
        return ExecutionEventInterface("events")

    has_more: "AddEventBatchResultGraphQLField" = AddEventBatchResultGraphQLField(
        "hasMore"
    )
    "`true` when the batch contained more events than were returned (the default\nmaximum is 1000).  All submitted events are recorded regardless; only the\nreturned list is truncated."

    def fields(
        self,
        *subfields: Union[AddEventBatchResultGraphQLField, "ExecutionEventInterface"],
    ) -> "AddEventBatchResultFields":
        """Subfields should come from the AddEventBatchResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AddEventBatchResultFields":
        self._alias = alias
        return self


class AddProgramUserResultFields(GraphQLField):
    @classmethod
    def program_user(cls) -> "ProgramUserFields":
        return ProgramUserFields("programUser")

    def fields(
        self, *subfields: Union[AddProgramUserResultGraphQLField, "ProgramUserFields"]
    ) -> "AddProgramUserResultFields":
        """Subfields should come from the AddProgramUserResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AddProgramUserResultFields":
        self._alias = alias
        return self


class AddSequenceEventResultFields(GraphQLField):
    """The result of adding a sequence event."""

    @classmethod
    def event(cls) -> "SequenceEventFields":
        """The new sequence event that was added."""
        return SequenceEventFields("event")

    def fields(
        self,
        *subfields: Union[AddSequenceEventResultGraphQLField, "SequenceEventFields"],
    ) -> "AddSequenceEventResultFields":
        """Subfields should come from the AddSequenceEventResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AddSequenceEventResultFields":
        self._alias = alias
        return self


class AddSlewEventResultFields(GraphQLField):
    """The result of adding a slew event."""

    @classmethod
    def event(cls) -> "SlewEventFields":
        """The new slew event that was added."""
        return SlewEventFields("event")

    def fields(
        self, *subfields: Union[AddSlewEventResultGraphQLField, "SlewEventFields"]
    ) -> "AddSlewEventResultFields":
        """Subfields should come from the AddSlewEventResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AddSlewEventResultFields":
        self._alias = alias
        return self


class AddStepEventResultFields(GraphQLField):
    """The result of adding a step event."""

    @classmethod
    def event(cls) -> "StepEventFields":
        """The new step event that was added."""
        return StepEventFields("event")

    def fields(
        self, *subfields: Union[AddStepEventResultGraphQLField, "StepEventFields"]
    ) -> "AddStepEventResultFields":
        """Subfields should come from the AddStepEventResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AddStepEventResultFields":
        self._alias = alias
        return self


class AddTimeChargeCorrectionResultFields(GraphQLField):
    """The result of the 'addTimeChargeCorrection' mutation.  It contains the
    visit's updated TimeChargeInvoice after applying the correction."""

    @classmethod
    def time_charge_invoice(cls) -> "TimeChargeInvoiceFields":
        return TimeChargeInvoiceFields("timeChargeInvoice")

    def fields(
        self,
        *subfields: Union[
            AddTimeChargeCorrectionResultGraphQLField, "TimeChargeInvoiceFields"
        ],
    ) -> "AddTimeChargeCorrectionResultFields":
        """Subfields should come from the AddTimeChargeCorrectionResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AddTimeChargeCorrectionResultFields":
        self._alias = alias
        return self


class AeonMultiFacilityFields(GraphQLField):
    """The AEON/Multi-facility aspects of a Gemini proposal.  Its presence is what
    marks the proposal as part of the program."""

    required_instruments: "AeonMultiFacilityGraphQLField" = (
        AeonMultiFacilityGraphQLField("requiredInstruments")
    )
    "The instruments whose requested Gemini time is required for this\nmulti-facility project to be feasible.  Instruments not listed are not\nrequired, which is the default."

    def fields(
        self, *subfields: AeonMultiFacilityGraphQLField
    ) -> "AeonMultiFacilityFields":
        """Subfields should come from the AeonMultiFacilityFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AeonMultiFacilityFields":
        self._alias = alias
        return self


class AirMassRangeFields(GraphQLField):
    min: "AirMassRangeGraphQLField" = AirMassRangeGraphQLField("min")
    "Minimum AirMass (unitless)"
    max: "AirMassRangeGraphQLField" = AirMassRangeGraphQLField("max")
    "Maximum AirMass (unitless)"

    def fields(self, *subfields: AirMassRangeGraphQLField) -> "AirMassRangeFields":
        """Subfields should come from the AirMassRangeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AirMassRangeFields":
        self._alias = alias
        return self


class AllConfigChangeEstimatesFields(GraphQLField):
    """Time taken to update the configuration before a step is executed."""

    @classmethod
    def selected(cls) -> "ConfigChangeEstimateFields":
        """The selected ConfigChangeEstimate is a maximum of all the config change
        estimates.  In other words, one that takes the longest."""
        return ConfigChangeEstimateFields("selected")

    index: "AllConfigChangeEstimatesGraphQLField" = (
        AllConfigChangeEstimatesGraphQLField("index")
    )
    "Index of the selected config change estimate amongst all the estimates in\n`all`."

    @classmethod
    def all(cls) -> "ConfigChangeEstimateFields":
        """Complete collection of items that changed.  The selected estimate will be
        one of the longest (there may be multiple estimates tied for the longest)."""
        return ConfigChangeEstimateFields("all")

    @classmethod
    def estimate(cls) -> "TimeSpanFields":
        """Time required for the collection of estimates in `all`.  This should
        be the max of the individual entries because the execution happens in
        parallel."""
        return TimeSpanFields("estimate")

    def fields(
        self,
        *subfields: Union[
            AllConfigChangeEstimatesGraphQLField,
            "ConfigChangeEstimateFields",
            "TimeSpanFields",
        ],
    ) -> "AllConfigChangeEstimatesFields":
        """Subfields should come from the AllConfigChangeEstimatesFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AllConfigChangeEstimatesFields":
        self._alias = alias
        return self


class AllDetectorEstimatesFields(GraphQLField):
    """The collection of detector estimates involved in an individual step."""

    @classmethod
    def selected(cls) -> "DetectorEstimateFields":
        """The selected DetectorEstimate is a maximum of all the detector estimates.
        In other words, one that takes the longest."""
        return DetectorEstimateFields("selected")

    index: "AllDetectorEstimatesGraphQLField" = AllDetectorEstimatesGraphQLField(
        "index"
    )
    "Index of the selected detector estimate amongst all the estimates in\n`all`."

    @classmethod
    def all(cls) -> "DetectorEstimateFields":
        """Complete collection of detectors involved in a step.  The selected estimate
        will be one of the longest (there may be multiple estimates tied for the
        longest)."""
        return DetectorEstimateFields("all")

    @classmethod
    def estimate(cls) -> "TimeSpanFields":
        """Time required for the collection of estimates in `all`.  This should
        be the max of the individual entries because the execution happens in
        parallel."""
        return TimeSpanFields("estimate")

    def fields(
        self,
        *subfields: Union[
            AllDetectorEstimatesGraphQLField, "DetectorEstimateFields", "TimeSpanFields"
        ],
    ) -> "AllDetectorEstimatesFields":
        """Subfields should come from the AllDetectorEstimatesFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AllDetectorEstimatesFields":
        self._alias = alias
        return self


class AllocationFields(GraphQLField):
    """An individual time allocation."""

    category: "AllocationGraphQLField" = AllocationGraphQLField("category")
    science_band: "AllocationGraphQLField" = AllocationGraphQLField("scienceBand")

    @classmethod
    def duration(cls) -> "TimeSpanFields":
        return TimeSpanFields("duration")

    def fields(
        self, *subfields: Union[AllocationGraphQLField, "TimeSpanFields"]
    ) -> "AllocationFields":
        """Subfields should come from the AllocationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AllocationFields":
        self._alias = alias
        return self


class AltairFields(GraphQLField):
    """Altair (Gemini North adaptive optics) configuration. Only GNIRS observations
    may be configured to observe behind Altair."""

    mode: "AltairGraphQLField" = AltairGraphQLField("mode")
    "The Altair guiding mode."
    explicit_field_lens: "AltairGraphQLField" = AltairGraphQLField("explicitFieldLens")
    "The user's field lens override, or null for AUTO. When AUTO the field lens\nfollows the guide star separation. The LGS modes always use the field lens,\nso an explicit value of OUT is rejected for them."
    default_field_lens: "AltairGraphQLField" = AltairGraphQLField("defaultFieldLens")
    "The AUTO field lens resolution: IN for the LGS modes; for NGS, IN when the\nselected guide star is more than 1 arcsecond from the base, OUT otherwise.\nNull when no guide star is selected yet."
    field_lens: "AltairGraphQLField" = AltairGraphQLField("fieldLens")
    "The field lens that will be used: explicitFieldLens when set, otherwise\ndefaultFieldLens."
    cass_rotator: "AltairGraphQLField" = AltairGraphQLField("cassRotator")
    "The cassegrain rotator tracking mode used while observing behind Altair."
    nd_filter: "AltairGraphQLField" = AltairGraphQLField("ndFilter")
    "The Altair neutral density filter position."

    def fields(self, *subfields: AltairGraphQLField) -> "AltairFields":
        """Subfields should come from the AltairFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AltairFields":
        self._alias = alias
        return self


class AndGroupConstraintsFields(GraphQLField):
    """The constraints of an AND group, which requires all of its elements.
    Inactive elements are left out, and so are rejected ones once their rejection
    is waived (see `GroupProgress`)."""

    type_: "AndGroupConstraintsGraphQLField" = AndGroupConstraintsGraphQLField("type")
    "Which kind of constraints these are."
    ordered: "AndGroupConstraintsGraphQLField" = AndGroupConstraintsGraphQLField(
        "ordered"
    )
    "Whether the elements must be completed in order."

    @classmethod
    def minimum_interval(cls) -> "TimeSpanFields":
        """The least time between one element's completion and the start of the
        next, if any."""
        return TimeSpanFields("minimumInterval")

    @classmethod
    def maximum_interval(cls) -> "TimeSpanFields":
        """The most time between one element's completion and the completion of the
        next, if any.  Mutually exclusive with `sameNight`."""
        return TimeSpanFields("maximumInterval")

    strict_intervals: "AndGroupConstraintsGraphQLField" = (
        AndGroupConstraintsGraphQLField("strictIntervals")
    )
    "Whether a violation of `minimumInterval` or `maximumInterval` makes the group\nunschedulable until it is waived.  When false, the default, the violation is\nreported in the group's `GroupProgress.permitted` and the group carries on,\nand the intervals limit only when the next element is preferred, not when it\nis allowed (see `GroupWindow`).  Violations of the group's other constraints\nalways make it unschedulable until waived."
    same_night: "AndGroupConstraintsGraphQLField" = AndGroupConstraintsGraphQLField(
        "sameNight"
    )
    "If true, all observations in this group must be scheduled on the same night.\nMutually exclusive with `maximumInterval`."
    minimum_observations_per_night: "AndGroupConstraintsGraphQLField" = (
        AndGroupConstraintsGraphQLField("minimumObservationsPerNight")
    )
    "On any night when at least one of this group's observations completes, at\nleast this many must complete that night.  Nights on which none complete are\nunconstrained.  Null means no minimum.  A per-observation calibration group\n(a science observation with its calibrations) counts as one observation.\nDaytime calibrations are ignored, so it completes with its science\nobservation and any tellurics.  Mutually exclusive with `sameNight`."
    maximum_observations_per_night: "AndGroupConstraintsGraphQLField" = (
        AndGroupConstraintsGraphQLField("maximumObservationsPerNight")
    )
    "No more than this many of this group's observations may complete on any one\nnight.  Null means no maximum.  Counted as for `minimumObservationsPerNight`.\nMutually exclusive with `sameNight`."

    def fields(
        self, *subfields: Union[AndGroupConstraintsGraphQLField, "TimeSpanFields"]
    ) -> "AndGroupConstraintsFields":
        """Subfields should come from the AndGroupConstraintsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AndGroupConstraintsFields":
        self._alias = alias
        return self


class AngleFields(GraphQLField):
    """An angle in a variety of units.  Values are normalized to [0, 360°) unless
    the field documents a signed quantity, in which case negative values are
    rendered negative (as with `Declination`) rather than wrapped."""

    microarcseconds: "AngleGraphQLField" = AngleGraphQLField("microarcseconds")
    "Angle in µas"
    microseconds: "AngleGraphQLField" = AngleGraphQLField("microseconds")
    "Angle in µs"
    milliarcseconds: "AngleGraphQLField" = AngleGraphQLField("milliarcseconds")
    "Angle in mas"
    milliseconds: "AngleGraphQLField" = AngleGraphQLField("milliseconds")
    "Angle in ms"
    arcseconds: "AngleGraphQLField" = AngleGraphQLField("arcseconds")
    "Angle in asec"
    seconds: "AngleGraphQLField" = AngleGraphQLField("seconds")
    "Angle in sec"
    arcminutes: "AngleGraphQLField" = AngleGraphQLField("arcminutes")
    "Angle in amin"
    minutes: "AngleGraphQLField" = AngleGraphQLField("minutes")
    "Angle in min"
    degrees: "AngleGraphQLField" = AngleGraphQLField("degrees")
    "Angle in deg"
    hours: "AngleGraphQLField" = AngleGraphQLField("hours")
    "Angle in hrs"
    hms: "AngleGraphQLField" = AngleGraphQLField("hms")
    "Angle in HH:MM:SS"
    dms: "AngleGraphQLField" = AngleGraphQLField("dms")
    "Angle in DD:MM:SS"

    def fields(self, *subfields: AngleGraphQLField) -> "AngleFields":
        """Subfields should come from the AngleFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AngleFields":
        self._alias = alias
        return self


class ArchiveDuplicationFields(GraphQLField):
    """Archive Duplication Search result for an observation, as of the last time the
    search was run.

    When `state` is ERROR only `error` describes the failed attempt.  A failure
    leaves the previously found results in place rather than discarding them, so
    `matchCount`, `matches`, `lastCheckedAt` and the search area still
    describe the last search that succeeded, and `lastCheckedAt` says when that was."""

    state: "ArchiveDuplicationGraphQLField" = ArchiveDuplicationGraphQLField("state")
    "State of the stored snapshot.  Partly derived: an observation with no\nobserving mode reads NOT_APPLICABLE whatever was stored."
    stale: "ArchiveDuplicationGraphQLField" = ArchiveDuplicationGraphQLField("stale")
    "Whether the snapshot no longer describes the observation as it now stands:\nthe archive queries the search would run today differ from `queryUrls`.\nNever true when nothing was searched, when nothing can be searched now, or\nwhen a refresh would be rejected: the proposal is submitted or was not\naccepted, or the observation is completed."
    match_count: "ArchiveDuplicationGraphQLField" = ArchiveDuplicationGraphQLField(
        "matchCount"
    )
    "Number of matching archive files.  Counted per file rather than per archived\nobservation, to stay consistent with the PIT.  A floor rather than an exact\nfigure when `saturated`, and the count from the last successful search rather\nthan from the most recent attempt when `state` is ERROR."
    saturated: "ArchiveDuplicationGraphQLField" = ArchiveDuplicationGraphQLField(
        "saturated"
    )
    'Whether a constituent query came back filled to the archive\'s hard cap of 500\nrecords.  When true `matchCount` is a floor and should be rendered as "500+".'
    last_checked_at: "ArchiveDuplicationGraphQLField" = ArchiveDuplicationGraphQLField(
        "lastCheckedAt"
    )
    "When the reported matches were gathered, i.e. when the last successful\nsearch ran.  Null when no search ever succeeded."
    attempted_at: "ArchiveDuplicationGraphQLField" = ArchiveDuplicationGraphQLField(
        "attemptedAt"
    )
    "When a search last ran, successfully or not.  Later than `lastCheckedAt`\nexactly when the most recent attempt failed.  Null when the search never ran."
    error: "ArchiveDuplicationGraphQLField" = ArchiveDuplicationGraphQLField("error")
    "Why the most recent attempt failed.  Set when `state` is ERROR."

    @classmethod
    def search_coordinates(cls) -> "CoordinatesFields":
        """Coordinates searched around, for a sidereal pointing."""
        return CoordinatesFields("searchCoordinates")

    search_target_name: "ArchiveDuplicationGraphQLField" = (
        ArchiveDuplicationGraphQLField("searchTargetName")
    )
    "Target name searched for, for a non-sidereal pointing."

    @classmethod
    def search_radius(cls) -> "AngleFields":
        """Radius searched around the search center, half the observation's field of view."""
        return AngleFields("searchRadius")

    query_urls: "ArchiveDuplicationGraphQLField" = ArchiveDuplicationGraphQLField(
        "queryUrls"
    )
    "The GOA query URLs the snapshot was gathered from, one per fan-out query the\nsearch ran. Empty when the search could not be run or has never been run."

    @classmethod
    def matches(cls) -> "ArchiveMatchFields":
        """The matched archive files, ordered by file name."""
        return ArchiveMatchFields("matches")

    def fields(
        self,
        *subfields: Union[
            ArchiveDuplicationGraphQLField,
            "AngleFields",
            "ArchiveMatchFields",
            "CoordinatesFields",
        ],
    ) -> "ArchiveDuplicationFields":
        """Subfields should come from the ArchiveDuplicationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ArchiveDuplicationFields":
        self._alias = alias
        return self


class ArchiveMatchFields(GraphQLField):
    """One archived file matched by an Archive Duplication Search.

    The fields are the archive's own record of the file, assembled from its FITS
    headers, so which of them are populated varies by instrument and by era.
    Every nullable field here is null when the archive does not report a value for that
    file; where absence means something more specific than that, the field says so.
    fields are typed where possible."""

    name: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("name")
    "Archive file name, e.g. S20240101S0001.fits.  Always present, and unique."
    data_label: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("dataLabel")
    "Dataset label the file was recorded under, e.g. GN-2019A-Q-101-11-001."

    @classmethod
    def coordinates(cls) -> "CoordinatesFields":
        """Coordinates the file was taken at.  Null when the archive records no pointing
        for the file."""
        return CoordinatesFields("coordinates")

    instrument_string: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField(
        "instrumentString"
    )
    "Archive instrument name, e.g. GMOS-N.  Always present, and always one of the\ninstruments the search queried."
    instrument: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("instrument")
    "`instrumentString` as an `Instrument`, or null where the archive names an\ninstrument GPP has no case for."
    observe_class_string: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField(
        "observeClassString"
    )
    "Observation class as the archive reports it, e.g. science.  This is the\nlegacy GOA class."
    observe_class: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("observeClass")
    "`observeClassString` as an `ObserveClass`, or null where the archive's class\nhas no faithful GPP equivalent."
    qa_state_string: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField(
        "qaStateString"
    )
    "Quality assessment the file was given, e.g. Pass or Usable."
    qa_state: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("qaState")
    "`qaStateString` as a `DatasetQaState`, or null where the archive settled on\nno assessment (`Undefined`, or the retired transient `CHECK`).  PASS and\nUSABLE are what the search expects to see. FAIL may appear though GOA queries\nshould not return FAIL."
    ut_date_time: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("utDateTime")
    "UT date and time the file was taken."
    release_date: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("releaseDate")
    "Date the file's proprietary period ends and it becomes publicly available.\nMay be in the future."
    program_reference: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField(
        "programReference"
    )
    "Program reference as the archive reports it.  The archive holds both OCS- and\nGPP-era data, so this may be a GPP program reference or an OCS one."
    observation_reference: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField(
        "observationReference"
    )
    "Observation reference as the archive reports it.  A GPP observation reference\nor an OCS one, e.g. GN-2019A-Q-101-11, for the same reason as\n`programReference`."
    object_name: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("objectName")
    "Target name recorded for the file.  Free text as the observer entered it."

    @classmethod
    def exposure(cls) -> "TimeSpanFields":
        """Exposure time of the file."""
        return TimeSpanFields("exposure")

    disperser: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("disperser")
    "Name of the dispersing element in the beam, e.g. B600.  Null for an imaging\nframe, which has none."
    filter_: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("filter")
    "Name of the filter in the beam, e.g. g_G0301.  Null when there was none."

    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        """Central wavelength the file was taken at.  Null for a frame with no
        dispersing element."""
        return WavelengthFields("wavelength")

    airmass: "ArchiveMatchGraphQLField" = ArchiveMatchGraphQLField("airmass")
    "Airmass the file was taken at, a dimensionless ratio starting at 1 at zenith."

    @classmethod
    def azimuth(cls) -> "AngleFields":
        """Telescope azimuth the file was taken at."""
        return AngleFields("azimuth")

    @classmethod
    def elevation(cls) -> "AngleFields":
        """Telescope elevation above the horizon the file was taken at."""
        return AngleFields("elevation")

    @classmethod
    def distance(cls) -> "AngleFields":
        """Angular separation between this file's pointing and the search center,
        telling a match on the target apart from one merely nearby in the field.
        Null when the search ran by target name rather than coordinates, or when the
        file itself has no pointing."""
        return AngleFields("distance")

    def fields(
        self,
        *subfields: Union[
            ArchiveMatchGraphQLField,
            "AngleFields",
            "CoordinatesFields",
            "TimeSpanFields",
            "WavelengthFields",
        ],
    ) -> "ArchiveMatchFields":
        """Subfields should come from the ArchiveMatchFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ArchiveMatchFields":
        self._alias = alias
        return self


class AtomEventFields(GraphQLField):
    """Atom-level events.  The execution of a single atom will generate multiple events."""

    id: "AtomEventGraphQLField" = AtomEventGraphQLField("id")
    "Event id."

    @classmethod
    def visit(cls) -> "VisitFields":
        """Visit associated with the event."""
        return VisitFields("visit")

    @classmethod
    def observation(cls) -> "ObservationFields":
        """Observation whose execution produced this event."""
        return ObservationFields("observation")

    recorded_time: "AtomEventGraphQLField" = AtomEventGraphQLField("recordedTime")
    "Time at which this event was recorded in the database."
    received: "AtomEventGraphQLField" = AtomEventGraphQLField("received")
    "Deprecated alias for `recordedTime`."
    client_time: "AtomEventGraphQLField" = AtomEventGraphQLField("clientTime")
    "Client-supplied event time, if provided."
    effective_time: "AtomEventGraphQLField" = AtomEventGraphQLField("effectiveTime")
    "Time we associate with this event.  This is the client-supplied event time when\none was provided, otherwise the time the event was recorded (see `recordedTime`)."
    event_type: "AtomEventGraphQLField" = AtomEventGraphQLField("eventType")
    "Event type."

    @classmethod
    def atom(cls) -> "AtomRecordFields":
        """Atom record associated with this event, if any.  Atom records only materialize
        when the steps they contain execute.  An atom with several runs matches
        several atom records."""
        return AtomRecordFields("atom")

    atom_stage: "AtomEventGraphQLField" = AtomEventGraphQLField("atomStage")
    "Atom execution stage."
    idempotency_key: "AtomEventGraphQLField" = AtomEventGraphQLField("idempotencyKey")
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."

    def fields(
        self,
        *subfields: Union[
            AtomEventGraphQLField,
            "AtomRecordFields",
            "ObservationFields",
            "VisitFields",
        ],
    ) -> "AtomEventFields":
        """Subfields should come from the AtomEventFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AtomEventFields":
        self._alias = alias
        return self


class AtomRecordFields(GraphQLField):
    """A run of consecutive executed steps of one atom within one visit. An atom
    whose execution is interrupted by other steps (e.g., a reinserted acquisition)
    and then resumed, in the same visit or a later one, has one atom record per run.
    Listing a visit's atom records by `index`, and each record's steps by `index`,
    produces the steps in execution order."""

    id: "AtomRecordGraphQLField" = AtomRecordGraphQLField("id")
    "Atom ID. It is not unique among atom records: every run of the same atom\nshares it."

    @classmethod
    def visit(cls) -> "VisitFields":
        """Visit in which this atom executed."""
        return VisitFields("visit")

    index: "AtomRecordGraphQLField" = AtomRecordGraphQLField("index")
    "Atom execution order -- the index of its first executed step. It uniquely\nidentifies the atom record within the observation."
    description: "AtomRecordGraphQLField" = AtomRecordGraphQLField("description")
    "Description, if any."
    instrument: "AtomRecordGraphQLField" = AtomRecordGraphQLField("instrument")
    "The instrument associated with this atom."

    @classmethod
    def observation(cls) -> "ObservationFields":
        """Observation containing this atom."""
        return ObservationFields("observation")

    execution_state: "AtomRecordGraphQLField" = AtomRecordGraphQLField("executionState")
    "The execution state of this atom, according to events received (if any) from\nObserve."

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """Time interval during which this atom executed."""
        return TimestampIntervalFields("interval")

    sequence_type: "AtomRecordGraphQLField" = AtomRecordGraphQLField("sequenceType")
    "Sequence type."

    @classmethod
    def steps(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "StepRecordSelectResultFields":
        """Recorded steps associated with this atom, ordered by execution order."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "PosInt", "value": offset},
            "OFFSET_AT": {"type": "PosInt", "value": offset_at},
            "OFFSET_AFTER": {"type": "PosInt", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return StepRecordSelectResultFields("steps", arguments=cleared_arguments)

    def fields(
        self,
        *subfields: Union[
            AtomRecordGraphQLField,
            "ObservationFields",
            "StepRecordSelectResultFields",
            "TimestampIntervalFields",
            "VisitFields",
        ],
    ) -> "AtomRecordFields":
        """Subfields should come from the AtomRecordFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AtomRecordFields":
        self._alias = alias
        return self


class AtomRecordSelectResultFields(GraphQLField):
    """AtomRecord query results, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "AtomRecordFields":
        """Matching atom records up to the return size limit of 1000."""
        return AtomRecordFields("matches")

    has_more: "AtomRecordSelectResultGraphQLField" = AtomRecordSelectResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self, *subfields: Union[AtomRecordSelectResultGraphQLField, "AtomRecordFields"]
    ) -> "AtomRecordSelectResultFields":
        """Subfields should come from the AtomRecordSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AtomRecordSelectResultFields":
        self._alias = alias
        return self


class AttachmentFields(GraphQLField):
    """Attachment"""

    id: "AttachmentGraphQLField" = AttachmentGraphQLField("id")
    attachment_type: "AttachmentGraphQLField" = AttachmentGraphQLField("attachmentType")
    file_name: "AttachmentGraphQLField" = AttachmentGraphQLField("fileName")
    mask_name: "AttachmentGraphQLField" = AttachmentGraphQLField("maskName")
    "The identifier of the physical mask plate this attachment describes.  It is\nderived from the file name by dropping the `_ODF.fits` suffix.\nThe file name must follow the standard ODF naming convention, either\n`G(N|S)YYYY(A|B)<type>PPP-XX_ODF.fits` or\n`GYYYY(A|B)PPPP<type>-XX_ODF.fits`.\nNot settable.  Null when the attachment is not a MOS_MASK, always present when it is."

    @classmethod
    def mask(cls) -> "MaskDefinitionFields":
        """The design read from a MOS mask attachment's file when it was uploaded.
        Null when the attachment is not a MOS_MASK, and null for MOS_MASK
        attachments uploaded before mask parsing was introduced (re-uploading the
        file populates it).  Not settable."""
        return MaskDefinitionFields("mask")

    description: "AttachmentGraphQLField" = AttachmentGraphQLField("description")
    checked: "AttachmentGraphQLField" = AttachmentGraphQLField("checked")
    file_size: "AttachmentGraphQLField" = AttachmentGraphQLField("fileSize")
    updated_at: "AttachmentGraphQLField" = AttachmentGraphQLField("updatedAt")

    @classmethod
    def proposal_summary(cls) -> "ProposalSummaryPropertiesFields":
        """How an ODB-generated proposal summary was rendered.  Present exactly for
        SUMMARY attachments; null for every other type.  Not settable."""
        return ProposalSummaryPropertiesFields("proposalSummary")

    @classmethod
    def program(cls) -> "ProgramFields":
        return ProgramFields("program")

    def fields(
        self,
        *subfields: Union[
            AttachmentGraphQLField,
            "MaskDefinitionFields",
            "ProgramFields",
            "ProposalSummaryPropertiesFields",
        ],
    ) -> "AttachmentFields":
        """Subfields should come from the AttachmentFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AttachmentFields":
        self._alias = alias
        return self


class AttributionFields(GraphQLField):
    """Who took an action, when, and why, if they said."""

    by: "AttributionGraphQLField" = AttributionGraphQLField("by")
    at: "AttributionGraphQLField" = AttributionGraphQLField("at")
    reason: "AttributionGraphQLField" = AttributionGraphQLField("reason")

    def fields(self, *subfields: AttributionGraphQLField) -> "AttributionFields":
        """Subfields should come from the AttributionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "AttributionFields":
        self._alias = alias
        return self


class BandBrightnessIntegratedFields(GraphQLField):
    band: "BandBrightnessIntegratedGraphQLField" = BandBrightnessIntegratedGraphQLField(
        "band"
    )
    "Magnitude band"
    value: "BandBrightnessIntegratedGraphQLField" = (
        BandBrightnessIntegratedGraphQLField("value")
    )
    units: "BandBrightnessIntegratedGraphQLField" = (
        BandBrightnessIntegratedGraphQLField("units")
    )
    error: "BandBrightnessIntegratedGraphQLField" = (
        BandBrightnessIntegratedGraphQLField("error")
    )
    "Error, if any"

    def fields(
        self, *subfields: BandBrightnessIntegratedGraphQLField
    ) -> "BandBrightnessIntegratedFields":
        """Subfields should come from the BandBrightnessIntegratedFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "BandBrightnessIntegratedFields":
        self._alias = alias
        return self


class BandBrightnessSurfaceFields(GraphQLField):
    band: "BandBrightnessSurfaceGraphQLField" = BandBrightnessSurfaceGraphQLField(
        "band"
    )
    "Magnitude band"
    value: "BandBrightnessSurfaceGraphQLField" = BandBrightnessSurfaceGraphQLField(
        "value"
    )
    units: "BandBrightnessSurfaceGraphQLField" = BandBrightnessSurfaceGraphQLField(
        "units"
    )
    error: "BandBrightnessSurfaceGraphQLField" = BandBrightnessSurfaceGraphQLField(
        "error"
    )
    "Error, if any"

    def fields(
        self, *subfields: BandBrightnessSurfaceGraphQLField
    ) -> "BandBrightnessSurfaceFields":
        """Subfields should come from the BandBrightnessSurfaceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "BandBrightnessSurfaceFields":
        self._alias = alias
        return self


class BandNormalizedInterface(GraphQLField):
    """Band normalized common interface"""

    @classmethod
    def sed(cls) -> "UnnormalizedSedFields":
        """Un-normalized spectral energy distribution"""
        return UnnormalizedSedFields("sed")

    def fields(
        self, *subfields: Union[BandNormalizedGraphQLField, "UnnormalizedSedFields"]
    ) -> "BandNormalizedInterface":
        """Subfields should come from the BandNormalizedInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "BandNormalizedInterface":
        self._alias = alias
        return self

    def on(self, type_name: str, *subfields: GraphQLField) -> "BandNormalizedInterface":
        self._inline_fragments[type_name] = subfields
        return self


class BandNormalizedIntegratedFields(GraphQLField):
    @classmethod
    def brightnesses(cls) -> "BandBrightnessIntegratedFields":
        return BandBrightnessIntegratedFields("brightnesses")

    @classmethod
    def sed(cls) -> "UnnormalizedSedFields":
        """Un-normalized spectral energy distribution"""
        return UnnormalizedSedFields("sed")

    def fields(
        self,
        *subfields: Union[
            BandNormalizedIntegratedGraphQLField,
            "BandBrightnessIntegratedFields",
            "UnnormalizedSedFields",
        ],
    ) -> "BandNormalizedIntegratedFields":
        """Subfields should come from the BandNormalizedIntegratedFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "BandNormalizedIntegratedFields":
        self._alias = alias
        return self


class BandNormalizedSurfaceFields(GraphQLField):
    @classmethod
    def brightnesses(cls) -> "BandBrightnessSurfaceFields":
        return BandBrightnessSurfaceFields("brightnesses")

    @classmethod
    def sed(cls) -> "UnnormalizedSedFields":
        """Un-normalized spectral energy distribution"""
        return UnnormalizedSedFields("sed")

    def fields(
        self,
        *subfields: Union[
            BandNormalizedSurfaceGraphQLField,
            "BandBrightnessSurfaceFields",
            "UnnormalizedSedFields",
        ],
    ) -> "BandNormalizedSurfaceFields":
        """Subfields should come from the BandNormalizedSurfaceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "BandNormalizedSurfaceFields":
        self._alias = alias
        return self


class BandedTimeFields(GraphQLField):
    """CategorizedTime grouped with a ScienceBand.  A program may contain multiple
    observations in distinct bands.  Time accounting at the program level must
    distinguish time spent in observations of each of these bands."""

    band: "BandedTimeGraphQLField" = BandedTimeGraphQLField("band")
    "ScienceBand associated with the time, if any."

    @classmethod
    def time(cls) -> "CategorizedTimeFields":
        """Time distributed across the program and non-charged categories."""
        return CategorizedTimeFields("time")

    def fields(
        self, *subfields: Union[BandedTimeGraphQLField, "CategorizedTimeFields"]
    ) -> "BandedTimeFields":
        """Subfields should come from the BandedTimeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "BandedTimeFields":
        self._alias = alias
        return self


class BasePositionFields(GraphQLField):
    """The base position used by navigate to slew and track the target.
    The display name can be the original name or a composite.
    `type` indicates which of the tracking types are returned.
    At most one of `sidereal` / `nonsidereal` / `coordinates` is non-null."""

    type_: "BasePositionGraphQLField" = BasePositionGraphQLField("type")
    "Source of this base position: a single science target, the center\nposition of a multi-target asterism, or an explicit base override."
    name: "BasePositionGraphQLField" = BasePositionGraphQLField("name")
    "For single-target bases this is the target's name. For\nmulti-target asterisms this is a truncated comma-separated list of target names."

    @classmethod
    def sidereal(cls) -> "SiderealFields":
        """Sidereal tracking record.
        Populated only when the base is a single sidereal target with no explicit base override."""
        return SiderealFields("sidereal")

    @classmethod
    def nonsidereal(cls) -> "NonsiderealFields":
        """Nonsidereal tracking record.
        Populated only when the base is a single nonsidereal target with no explicit base override."""
        return NonsiderealFields("nonsidereal")

    @classmethod
    def coordinates(cls) -> "CoordinatesFields":
        """Fixed base coordinates at observation time. Populated for multi-target
        asterisms and for explicit base overrides."""
        return CoordinatesFields("coordinates")

    def fields(
        self,
        *subfields: Union[
            BasePositionGraphQLField,
            "CoordinatesFields",
            "NonsiderealFields",
            "SiderealFields",
        ],
    ) -> "BasePositionFields":
        """Subfields should come from the BasePositionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "BasePositionFields":
        self._alias = alias
        return self


class BiasFields(GraphQLField):
    """Bias calibration step"""

    step_type: "BiasGraphQLField" = BiasGraphQLField("stepType")
    "Step type"

    def fields(self, *subfields: BiasGraphQLField) -> "BiasFields":
        """Subfields should come from the BiasFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "BiasFields":
        self._alias = alias
        return self


class CalculatedBandedTimeFields(GraphQLField):
    """A BandedTime that is automatically updated by a background process."""

    calculation_state: "CalculatedBandedTimeGraphQLField" = (
        CalculatedBandedTimeGraphQLField("calculationState")
    )
    "The current state of the background calculation."
    state: "CalculatedBandedTimeGraphQLField" = CalculatedBandedTimeGraphQLField(
        "state"
    )
    "The current state of the background calculation."

    @classmethod
    def value(cls) -> "BandedTimeFields":
        return BandedTimeFields("value")

    def fields(
        self, *subfields: Union[CalculatedBandedTimeGraphQLField, "BandedTimeFields"]
    ) -> "CalculatedBandedTimeFields":
        """Subfields should come from the CalculatedBandedTimeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalculatedBandedTimeFields":
        self._alias = alias
        return self


class CalculatedCategorizedTimeRangeFields(GraphQLField):
    """A CategorizedTimeRange that is automatically updated by a background process."""

    calculation_state: "CalculatedCategorizedTimeRangeGraphQLField" = (
        CalculatedCategorizedTimeRangeGraphQLField("calculationState")
    )
    "The current state of the background calculation."
    state: "CalculatedCategorizedTimeRangeGraphQLField" = (
        CalculatedCategorizedTimeRangeGraphQLField("state")
    )
    "The current state of the background calculation."

    @classmethod
    def value(cls) -> "CategorizedTimeRangeFields":
        return CategorizedTimeRangeFields("value")

    def fields(
        self,
        *subfields: Union[
            CalculatedCategorizedTimeRangeGraphQLField, "CategorizedTimeRangeFields"
        ],
    ) -> "CalculatedCategorizedTimeRangeFields":
        """Subfields should come from the CalculatedCategorizedTimeRangeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalculatedCategorizedTimeRangeFields":
        self._alias = alias
        return self


class CalculatedExecutedStepsFields(GraphQLField):
    """Wraps ExecutedSteps with the background calculation state."""

    calculation_state: "CalculatedExecutedStepsGraphQLField" = (
        CalculatedExecutedStepsGraphQLField("calculationState")
    )
    "Background calculation state, shared with the execution digest."

    @classmethod
    def value(cls) -> "ExecutedStepsFields":
        """The executed steps themselves."""
        return ExecutedStepsFields("value")

    def fields(
        self,
        *subfields: Union[CalculatedExecutedStepsGraphQLField, "ExecutedStepsFields"],
    ) -> "CalculatedExecutedStepsFields":
        """Subfields should come from the CalculatedExecutedStepsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalculatedExecutedStepsFields":
        self._alias = alias
        return self


class CalculatedExecutionDigestFields(GraphQLField):
    """Wraps an ExecutionDigest with the background calculation state."""

    calculation_state: "CalculatedExecutionDigestGraphQLField" = (
        CalculatedExecutionDigestGraphQLField("calculationState")
    )
    "Background calculation state."
    state: "CalculatedExecutionDigestGraphQLField" = (
        CalculatedExecutionDigestGraphQLField("state")
    )
    "Background calculation state."

    @classmethod
    def value(cls) -> "ExecutionDigestFields":
        """The current execution digest itself."""
        return ExecutionDigestFields("value")

    def fields(
        self,
        *subfields: Union[
            CalculatedExecutionDigestGraphQLField, "ExecutionDigestFields"
        ],
    ) -> "CalculatedExecutionDigestFields":
        """Subfields should come from the CalculatedExecutionDigestFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalculatedExecutionDigestFields":
        self._alias = alias
        return self


class CalculatedGroupProgressFields(GraphQLField):
    """A group's progress, as last calculated in the background, together with its
    standing (`CalculatedGroupStanding`), whose calculation state it shares.

    The progress is recalculated whenever something that may change it happens:
    a change to the group or one of its observations, an observation in its tree
    starting or completing, or the time for observing a group's next element
    running out, or no longer being preferred.  Until then `calculationState` is
    `PENDING` (or `RETRY`, after a failed calculation), and `value` is the progress
    last calculated, which may be out of date.  It is `READY` once the progress
    reflects everything recorded.  As for the standing, each recalculation is
    reported by `groupCalculationUpdate`."""

    calculation_state: "CalculatedGroupProgressGraphQLField" = (
        CalculatedGroupProgressGraphQLField("calculationState")
    )
    "The current state of the background calculation."

    @classmethod
    def value(cls) -> "GroupProgressFields":
        """The progress, as last calculated.  Null until the group is first calculated."""
        return GroupProgressFields("value")

    def fields(
        self,
        *subfields: Union[CalculatedGroupProgressGraphQLField, "GroupProgressFields"],
    ) -> "CalculatedGroupProgressFields":
        """Subfields should come from the CalculatedGroupProgressFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalculatedGroupProgressFields":
        self._alias = alias
        return self


class CalculatedGroupStandingFields(GraphQLField):
    """A group standing, as last calculated in the background.

    The standing is recalculated whenever something that may change it happens:
    a change to the group or one of its observations, an observation in its tree
    starting or completing, or the time for observing a group's next element
    running out.  Until then `calculationState` is `PENDING` (or `RETRY`, after a
    failed calculation), and `value` is the standing last calculated, which may be
    out of date in either direction.  It is `READY` once the standing reflects
    everything recorded.

    Each time the standing is recalculated, or a retry is scheduled, the group,
    and every other group in its top-level group's tree, is reported by the
    `groupCalculationUpdate` subscription, even when the value didn't change,
    since `calculationState` did."""

    calculation_state: "CalculatedGroupStandingGraphQLField" = (
        CalculatedGroupStandingGraphQLField("calculationState")
    )
    "The current state of the background calculation."

    @classmethod
    def value(cls) -> "GroupStandingFields":
        """The standing, as last calculated."""
        return GroupStandingFields("value")

    def fields(
        self,
        *subfields: Union[CalculatedGroupStandingGraphQLField, "GroupStandingFields"],
    ) -> "CalculatedGroupStandingFields":
        """Subfields should come from the CalculatedGroupStandingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalculatedGroupStandingFields":
        self._alias = alias
        return self


class CalculatedObservationWorkflowFields(GraphQLField):
    calculation_state: "CalculatedObservationWorkflowGraphQLField" = (
        CalculatedObservationWorkflowGraphQLField("calculationState")
    )
    "The current state of the background calculation."
    state: "CalculatedObservationWorkflowGraphQLField" = (
        CalculatedObservationWorkflowGraphQLField("state")
    )
    "The current state of the background calculation."

    @classmethod
    def value(cls) -> "ObservationWorkflowFields":
        return ObservationWorkflowFields("value")

    def fields(
        self,
        *subfields: Union[
            CalculatedObservationWorkflowGraphQLField, "ObservationWorkflowFields"
        ],
    ) -> "CalculatedObservationWorkflowFields":
        """Subfields should come from the CalculatedObservationWorkflowFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalculatedObservationWorkflowFields":
        self._alias = alias
        return self


class CalibrationDigestFields(GraphQLField):
    """Calibrations an observation still needs over its remaining science time.
    Existing calibrations are observations of their own, so only the expected time
    is charged to the observation's total."""

    count: "CalibrationDigestGraphQLField" = CalibrationDigestGraphQLField("count")
    "Tellurics still needed: existing plus expected. Zero with no telluric."

    @classmethod
    def existing(cls) -> "CalibrationEstimateFields":
        """Calibrations already generated for this observation and still to be
        observed, each at its own estimate or a placeholder while it has none.
        Not part of the observation's total."""
        return CalibrationEstimateFields("existing")

    @classmethod
    def expected(cls) -> "CalibrationEstimateFields":
        """Calibrations predicted but not generated yet, each at the average estimate
        of the group's calibrations, or a placeholder while none has a digest.
        Zero when the observation uses no telluric. A declined telluric fills its
        slot, so none is expected in its place, but later ones still are.
        Included in the observation's total."""
        return CalibrationEstimateFields("expected")

    def fields(
        self,
        *subfields: Union[CalibrationDigestGraphQLField, "CalibrationEstimateFields"],
    ) -> "CalibrationDigestFields":
        """Subfields should come from the CalibrationDigestFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalibrationDigestFields":
        self._alias = alias
        return self


class CalibrationEstimateFields(GraphQLField):
    """Number of calibration observations and their estimated time."""

    count: "CalibrationEstimateGraphQLField" = CalibrationEstimateGraphQLField("count")
    "Number of calibration observations."

    @classmethod
    def time(cls) -> "CategorizedTimeFields":
        """Their estimated time, by charge class."""
        return CategorizedTimeFields("time")

    def fields(
        self,
        *subfields: Union[CalibrationEstimateGraphQLField, "CategorizedTimeFields"],
    ) -> "CalibrationEstimateFields":
        """Subfields should come from the CalibrationEstimateFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalibrationEstimateFields":
        self._alias = alias
        return self


class CalibrationProgramReferenceFields(GraphQLField):
    label: "CalibrationProgramReferenceGraphQLField" = (
        CalibrationProgramReferenceGraphQLField("label")
    )
    type_: "CalibrationProgramReferenceGraphQLField" = (
        CalibrationProgramReferenceGraphQLField("type")
    )
    instrument: "CalibrationProgramReferenceGraphQLField" = (
        CalibrationProgramReferenceGraphQLField("instrument")
    )
    semester: "CalibrationProgramReferenceGraphQLField" = (
        CalibrationProgramReferenceGraphQLField("semester")
    )
    semester_index: "CalibrationProgramReferenceGraphQLField" = (
        CalibrationProgramReferenceGraphQLField("semesterIndex")
    )

    def fields(
        self, *subfields: CalibrationProgramReferenceGraphQLField
    ) -> "CalibrationProgramReferenceFields":
        """Subfields should come from the CalibrationProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalibrationProgramReferenceFields":
        self._alias = alias
        return self


class CalibrationSetFields(GraphQLField):
    """One row of a daytime calibration: a kind, an exposure count, the GCAL
    configuration (flats and arcs only) and one instrument setup.  The generator
    expands it into steps of the daytime calibration's single atom: `count`
    identical DAY_CAL steps for a manual kind, the steps the Smart GCAL lookup
    returns for a smart kind.  A smart kind whose
    lookup finds no mapping is left out and reported as MISSING_SMART_GCAL."""

    kind: "CalibrationSetGraphQLField" = CalibrationSetGraphQLField("kind")
    count: "CalibrationSetGraphQLField" = CalibrationSetGraphQLField("count")
    "Steps this set contributes to the sequence: `explicitCount` for a manual\nstep, the number of steps the Smart GCAL lookup returns for a smart step\n(zero when the setup is marked as having no calibration), or null when the\nlookup finds no mapping for the setup.  A smart set that contributes no\nsteps is left out of the sequence."
    explicit_count: "CalibrationSetGraphQLField" = CalibrationSetGraphQLField(
        "explicitCount"
    )
    "Exposures requested for this setup, as given on input.  Always present for\na manual step, always null for a smart step."

    @classmethod
    def gcal(cls) -> "CalibrationSetGcalFields":
        """GCAL lamp configuration, present for FLAT and ARC only."""
        return CalibrationSetGcalFields("gcal")

    @classmethod
    def gmos_north(cls) -> "GmosNorthDynamicFields":
        """GMOS North setup, when the instrument is GMOS North."""
        return GmosNorthDynamicFields("gmosNorth")

    @classmethod
    def gmos_south(cls) -> "GmosSouthDynamicFields":
        """GMOS South setup, when the instrument is GMOS South."""
        return GmosSouthDynamicFields("gmosSouth")

    @classmethod
    def flamingos_2(cls) -> "Flamingos2DynamicFields":
        """Flamingos 2 setup, when the instrument is Flamingos 2.  Its window cover
        is exactly as entered; a set never defaults it."""
        return Flamingos2DynamicFields("flamingos2")

    @classmethod
    def igrins_2(cls) -> "Igrins2DynamicFields":
        """IGRINS-2 setup, when the instrument is IGRINS-2."""
        return Igrins2DynamicFields("igrins2")

    @classmethod
    def gnirs(cls) -> "GnirsDynamicFields":
        """GNIRS setup, when the instrument is GNIRS."""
        return GnirsDynamicFields("gnirs")

    @classmethod
    def ghost(cls) -> "GhostDynamicFields":
        """GHOST setup, when the instrument is GHOST."""
        return GhostDynamicFields("ghost")

    def fields(
        self,
        *subfields: Union[
            CalibrationSetGraphQLField,
            "CalibrationSetGcalFields",
            "Flamingos2DynamicFields",
            "GhostDynamicFields",
            "GmosNorthDynamicFields",
            "GmosSouthDynamicFields",
            "GnirsDynamicFields",
            "Igrins2DynamicFields",
        ],
    ) -> "CalibrationSetFields":
        """Subfields should come from the CalibrationSetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalibrationSetFields":
        self._alias = alias
        return self


class CalibrationSetGcalFields(GraphQLField):
    """GCAL configuration of a flat or arc calibration set."""

    continuum: "CalibrationSetGcalGraphQLField" = CalibrationSetGcalGraphQLField(
        "continuum"
    )
    "GCAL continuum, present for a flat"
    arcs: "CalibrationSetGcalGraphQLField" = CalibrationSetGcalGraphQLField("arcs")
    "GCAL arcs, one or more present for an arc"
    filter_: "CalibrationSetGcalGraphQLField" = CalibrationSetGcalGraphQLField("filter")
    diffuser: "CalibrationSetGcalGraphQLField" = CalibrationSetGcalGraphQLField(
        "diffuser"
    )
    shutter: "CalibrationSetGcalGraphQLField" = CalibrationSetGcalGraphQLField(
        "shutter"
    )

    def fields(
        self, *subfields: CalibrationSetGcalGraphQLField
    ) -> "CalibrationSetGcalFields":
        """Subfields should come from the CalibrationSetGcalFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CalibrationSetGcalFields":
        self._alias = alias
        return self


class CallForProposalsFields(GraphQLField):
    """A single Call for Proposals definition."""

    id: "CallForProposalsGraphQLField" = CallForProposalsGraphQLField("id")
    "The unique Call for Proposals id associated with this Call."
    title: "CallForProposalsGraphQLField" = CallForProposalsGraphQLField("title")
    "The title of this Call for Proposals."
    semester: "CallForProposalsGraphQLField" = CallForProposalsGraphQLField("semester")
    "The semester associated with the Call.  Some types may have multiple Calls\nper semester."

    @classmethod
    def active(cls) -> "DateIntervalFields":
        """The active period during which accepted observations for this call may be
        observed."""
        return DateIntervalFields("active")

    @classmethod
    def partners(cls) -> "CallForProposalsPartnerFields":
        """Partners that may participate in this Call."""
        return CallForProposalsPartnerFields("partners")

    submission_deadline_default: "CallForProposalsGraphQLField" = (
        CallForProposalsGraphQLField("submissionDeadlineDefault")
    )
    "The submission deadline to use for any partners without an explicit partner\ndeadline."
    existence: "CallForProposalsGraphQLField" = CallForProposalsGraphQLField(
        "existence"
    )
    "Whether this Call is PRESENT or has been DELETED."
    observatory: "CallForProposalsGraphQLField" = CallForProposalsGraphQLField(
        "observatory"
    )
    "The observatory for which proposals are being solicited.  Eactly one of\n`gemini`, `keck` or `subaru` will be non-null, corresponding to this value."

    @classmethod
    def gemini(cls) -> "GeminiCallPropertiesFields":
        """Gemini-observatory-specific properties.  Non-null iff the `observatory` is
        GEMINI."""
        return GeminiCallPropertiesFields("gemini")

    @classmethod
    def keck(cls) -> "KeckCallPropertiesFields":
        """Keck-observatory-specific properties.  Non-null iff the `observatory` is KECK."""
        return KeckCallPropertiesFields("keck")

    @classmethod
    def subaru(cls) -> "SubaruCallPropertiesFields":
        """Subaru-observatory-specific properties.  Non-null iff the `observatory` is
        SUBARU."""
        return SubaruCallPropertiesFields("subaru")

    def fields(
        self,
        *subfields: Union[
            CallForProposalsGraphQLField,
            "CallForProposalsPartnerFields",
            "DateIntervalFields",
            "GeminiCallPropertiesFields",
            "KeckCallPropertiesFields",
            "SubaruCallPropertiesFields",
        ],
    ) -> "CallForProposalsFields":
        """Subfields should come from the CallForProposalsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CallForProposalsFields":
        self._alias = alias
        return self


class CallForProposalsExchangePartnerFields(GraphQLField):
    exchange_partner: "CallForProposalsExchangePartnerGraphQLField" = (
        CallForProposalsExchangePartnerGraphQLField("exchangePartner")
    )
    submission_deadline_override: "CallForProposalsExchangePartnerGraphQLField" = (
        CallForProposalsExchangePartnerGraphQLField("submissionDeadlineOverride")
    )
    "Sets the submission deadline for this exchange partner, overriding the\n'submissionDeadlineDefault' for the Call for Proposals."
    submission_deadline: "CallForProposalsExchangePartnerGraphQLField" = (
        CallForProposalsExchangePartnerGraphQLField("submissionDeadline")
    )
    "The submission deadline for this exchange partner.  This will be the\n'submissionDeadlineOverride' if specified, but otherwise the\n'submissionDeadlineDefault' of the Call for Proposals itself."

    def fields(
        self, *subfields: CallForProposalsExchangePartnerGraphQLField
    ) -> "CallForProposalsExchangePartnerFields":
        """Subfields should come from the CallForProposalsExchangePartnerFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CallForProposalsExchangePartnerFields":
        self._alias = alias
        return self


class CallForProposalsPartnerFields(GraphQLField):
    """Groups a partner with its submission deadline."""

    gemini_partner: "CallForProposalsPartnerGraphQLField" = (
        CallForProposalsPartnerGraphQLField("geminiPartner")
    )
    submission_deadline_override: "CallForProposalsPartnerGraphQLField" = (
        CallForProposalsPartnerGraphQLField("submissionDeadlineOverride")
    )
    "Sets the submission deadline for this partner, overriding the\n'submissionDeadlineDefault' for the Call for Proposals."
    submission_deadline: "CallForProposalsPartnerGraphQLField" = (
        CallForProposalsPartnerGraphQLField("submissionDeadline")
    )
    "The submission deadline for this partner.  This will be the\n'submissionDeadlineOverride' if specified, but otherwise the\n'submissionDeadlineDefault' of the Call for Proposals itself."

    def fields(
        self, *subfields: CallForProposalsPartnerGraphQLField
    ) -> "CallForProposalsPartnerFields":
        """Subfields should come from the CallForProposalsPartnerFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CallForProposalsPartnerFields":
        self._alias = alias
        return self


class CallsForProposalsSelectResultFields(GraphQLField):
    @classmethod
    def matches(cls) -> "CallForProposalsFields":
        return CallForProposalsFields("matches")

    has_more: "CallsForProposalsSelectResultGraphQLField" = (
        CallsForProposalsSelectResultGraphQLField("hasMore")
    )

    def fields(
        self,
        *subfields: Union[
            CallsForProposalsSelectResultGraphQLField, "CallForProposalsFields"
        ],
    ) -> "CallsForProposalsSelectResultFields":
        """Subfields should come from the CallsForProposalsSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CallsForProposalsSelectResultFields":
        self._alias = alias
        return self


class CatalogInfoFields(GraphQLField):
    name: "CatalogInfoGraphQLField" = CatalogInfoGraphQLField("name")
    "Catalog name option"
    id: "CatalogInfoGraphQLField" = CatalogInfoGraphQLField("id")
    "Catalog id string"
    object_type: "CatalogInfoGraphQLField" = CatalogInfoGraphQLField("objectType")
    "Catalog description of object morphology"

    def fields(self, *subfields: CatalogInfoGraphQLField) -> "CatalogInfoFields":
        """Subfields should come from the CatalogInfoFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CatalogInfoFields":
        self._alias = alias
        return self


class CategorizedTimeFields(GraphQLField):
    """A time amount broken into charge class categories."""

    @classmethod
    def program(cls) -> "TimeSpanFields":
        """Time charged to the program / PI."""
        return TimeSpanFields("program")

    @classmethod
    def non_charged(cls) -> "TimeSpanFields":
        """Execution time that is not charged."""
        return TimeSpanFields("nonCharged")

    @classmethod
    def total(cls) -> "TimeSpanFields":
        """Total of program and uncharged times."""
        return TimeSpanFields("total")

    def fields(
        self, *subfields: Union[CategorizedTimeGraphQLField, "TimeSpanFields"]
    ) -> "CategorizedTimeFields":
        """Subfields should come from the CategorizedTimeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CategorizedTimeFields":
        self._alias = alias
        return self


class CategorizedTimeRangeFields(GraphQLField):
    """A minimum to maximum categorized time estimate.  The actual execution time
    should vary between the two extremes, depending upon which observations and
    groups are ultimately completed."""

    @classmethod
    def minimum(cls) -> "CategorizedTimeFields":
        """Minimum remaining time estimate."""
        return CategorizedTimeFields("minimum")

    @classmethod
    def maximum(cls) -> "CategorizedTimeFields":
        """Maximum remaining time estimate."""
        return CategorizedTimeFields("maximum")

    def fields(
        self,
        *subfields: Union[CategorizedTimeRangeGraphQLField, "CategorizedTimeFields"],
    ) -> "CategorizedTimeRangeFields":
        """Subfields should come from the CategorizedTimeRangeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CategorizedTimeRangeFields":
        self._alias = alias
        return self


class ChangePrincipalInvestigatorResultFields(GraphQLField):
    """Result of changePrincipalInvestigator, which is the program user who is now the PI."""

    @classmethod
    def program_user(cls) -> "ProgramUserFields":
        return ProgramUserFields("programUser")

    def fields(
        self,
        *subfields: Union[
            ChangePrincipalInvestigatorResultGraphQLField, "ProgramUserFields"
        ],
    ) -> "ChangePrincipalInvestigatorResultFields":
        """Subfields should come from the ChangePrincipalInvestigatorResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ChangePrincipalInvestigatorResultFields":
        self._alias = alias
        return self


class ChangeProgramUserRoleResultFields(GraphQLField):
    """Result of the program user role update, which is the updated program user itself."""

    @classmethod
    def program_user(cls) -> "ProgramUserFields":
        return ProgramUserFields("programUser")

    def fields(
        self,
        *subfields: Union[ChangeProgramUserRoleResultGraphQLField, "ProgramUserFields"],
    ) -> "ChangeProgramUserRoleResultFields":
        """Subfields should come from the ChangeProgramUserRoleResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ChangeProgramUserRoleResultFields":
        self._alias = alias
        return self


class ClassicalFields(GraphQLField):
    """Proposal properties for Regular Semester (Classical) CallForProposals."""

    science_subtype: "ClassicalGraphQLField" = ClassicalGraphQLField("scienceSubtype")
    "The science type of this Call for Proposals."
    min_percent_time: "ClassicalGraphQLField" = ClassicalGraphQLField("minPercentTime")
    "Minimum percentage of observing time required to consider this proposal\nsuccessful."

    @classmethod
    def partner_splits(cls) -> "PartnerSplitFields":
        """Describes how time for the program will be apportioned across partners."""
        return PartnerSplitFields("partnerSplits")

    exchange_partner: "ClassicalGraphQLField" = ClassicalGraphQLField("exchangePartner")
    "When the time request is made on behalf of an exchange partner community\n(i.e., the PI is from Keck or Subaru), the exchange partner is given here and\nthe entire request is associated with it.  In that case `partnerSplits` is\nempty.  Null when the request uses Gemini partner splits."

    @classmethod
    def aeon_multi_facility(cls) -> "AeonMultiFacilityFields":
        """The AEON/Multi-facility aspects of this proposal.  Null unless the proposal
        is part of the AEON/Multi-facility program."""
        return AeonMultiFacilityFields("aeonMultiFacility")

    jwst_synergy: "ClassicalGraphQLField" = ClassicalGraphQLField("jwstSynergy")
    "Whether this proposal has JWST synergy."
    us_long_term: "ClassicalGraphQLField" = ClassicalGraphQLField("usLongTerm")
    "Whether this is a US Long Term proposal."

    def fields(
        self,
        *subfields: Union[
            ClassicalGraphQLField, "AeonMultiFacilityFields", "PartnerSplitFields"
        ],
    ) -> "ClassicalFields":
        """Subfields should come from the ClassicalFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ClassicalFields":
        self._alias = alias
        return self


class CloneGroupResultFields(GraphQLField):
    @classmethod
    def new_group(cls) -> "GroupFields":
        return GroupFields("newGroup")

    def fields(
        self, *subfields: Union[CloneGroupResultGraphQLField, "GroupFields"]
    ) -> "CloneGroupResultFields":
        """Subfields should come from the CloneGroupResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CloneGroupResultFields":
        self._alias = alias
        return self


class CloneObservationResultFields(GraphQLField):
    """The result of cloning an observation, containing the new observation."""

    @classmethod
    def new_observation(cls) -> "ObservationFields":
        """The new cloned (but possibly modified) observation."""
        return ObservationFields("newObservation")

    def fields(
        self, *subfields: Union[CloneObservationResultGraphQLField, "ObservationFields"]
    ) -> "CloneObservationResultFields":
        """Subfields should come from the CloneObservationResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CloneObservationResultFields":
        self._alias = alias
        return self


class CloneTargetResultFields(GraphQLField):
    """The result of cloning a target, containing the original and new targets."""

    @classmethod
    def new_target(cls) -> "TargetFields":
        """The new cloned (but possibly modified) target"""
        return TargetFields("newTarget")

    def fields(
        self, *subfields: Union[CloneTargetResultGraphQLField, "TargetFields"]
    ) -> "CloneTargetResultFields":
        """Subfields should come from the CloneTargetResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CloneTargetResultFields":
        self._alias = alias
        return self


class CommissioningProgramReferenceFields(GraphQLField):
    label: "CommissioningProgramReferenceGraphQLField" = (
        CommissioningProgramReferenceGraphQLField("label")
    )
    type_: "CommissioningProgramReferenceGraphQLField" = (
        CommissioningProgramReferenceGraphQLField("type")
    )
    instrument: "CommissioningProgramReferenceGraphQLField" = (
        CommissioningProgramReferenceGraphQLField("instrument")
    )
    semester: "CommissioningProgramReferenceGraphQLField" = (
        CommissioningProgramReferenceGraphQLField("semester")
    )
    semester_index: "CommissioningProgramReferenceGraphQLField" = (
        CommissioningProgramReferenceGraphQLField("semesterIndex")
    )

    def fields(
        self, *subfields: CommissioningProgramReferenceGraphQLField
    ) -> "CommissioningProgramReferenceFields":
        """Subfields should come from the CommissioningProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CommissioningProgramReferenceFields":
        self._alias = alias
        return self


class ConditionsEntryFields(GraphQLField):
    id: "ConditionsEntryGraphQLField" = ConditionsEntryGraphQLField("id")
    transaction_id: "ConditionsEntryGraphQLField" = ConditionsEntryGraphQLField(
        "transactionId"
    )

    @classmethod
    def user(cls) -> "UserFields":
        return UserFields("user")

    timestamp: "ConditionsEntryGraphQLField" = ConditionsEntryGraphQLField("timestamp")

    @classmethod
    def measurement(cls) -> "ConditionsMeasurementFields":
        return ConditionsMeasurementFields("measurement")

    @classmethod
    def intuition(cls) -> "ConditionsIntuitionFields":
        return ConditionsIntuitionFields("intuition")

    def fields(
        self,
        *subfields: Union[
            ConditionsEntryGraphQLField,
            "ConditionsIntuitionFields",
            "ConditionsMeasurementFields",
            "UserFields",
        ],
    ) -> "ConditionsEntryFields":
        """Subfields should come from the ConditionsEntryFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConditionsEntryFields":
        self._alias = alias
        return self


class ConditionsExpectationFields(GraphQLField):
    type_: "ConditionsExpectationGraphQLField" = ConditionsExpectationGraphQLField(
        "type"
    )

    @classmethod
    def timeframe(cls) -> "TimeSpanFields":
        return TimeSpanFields("timeframe")

    def fields(
        self, *subfields: Union[ConditionsExpectationGraphQLField, "TimeSpanFields"]
    ) -> "ConditionsExpectationFields":
        """Subfields should come from the ConditionsExpectationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConditionsExpectationFields":
        self._alias = alias
        return self


class ConditionsIntuitionFields(GraphQLField):
    @classmethod
    def expectation(cls) -> "ConditionsExpectationFields":
        return ConditionsExpectationFields("expectation")

    seeing_trend: "ConditionsIntuitionGraphQLField" = ConditionsIntuitionGraphQLField(
        "seeingTrend"
    )

    def fields(
        self,
        *subfields: Union[
            ConditionsIntuitionGraphQLField, "ConditionsExpectationFields"
        ],
    ) -> "ConditionsIntuitionFields":
        """Subfields should come from the ConditionsIntuitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConditionsIntuitionFields":
        self._alias = alias
        return self


class ConditionsMeasurementFields(GraphQLField):
    source: "ConditionsMeasurementGraphQLField" = ConditionsMeasurementGraphQLField(
        "source"
    )

    @classmethod
    def seeing(cls) -> "AngleFields":
        return AngleFields("seeing")

    extinction: "ConditionsMeasurementGraphQLField" = ConditionsMeasurementGraphQLField(
        "extinction"
    )

    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        return WavelengthFields("wavelength")

    @classmethod
    def azimuth(cls) -> "AngleFields":
        return AngleFields("azimuth")

    @classmethod
    def elevation(cls) -> "AngleFields":
        return AngleFields("elevation")

    def fields(
        self,
        *subfields: Union[
            ConditionsMeasurementGraphQLField, "AngleFields", "WavelengthFields"
        ],
    ) -> "ConditionsMeasurementFields":
        """Subfields should come from the ConditionsMeasurementFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConditionsMeasurementFields":
        self._alias = alias
        return self


class ConfigChangeEstimateFields(GraphQLField):
    """An individual configuration change before a step is executed.  Multiple
    items may change simultaneously (e.g., the science fold may move while the
    Gcal filter is updated).  ConfigChangeEstimate identifies a single item that will
    be updated."""

    name: "ConfigChangeEstimateGraphQLField" = ConfigChangeEstimateGraphQLField("name")
    "Name of the item that changed."
    description: "ConfigChangeEstimateGraphQLField" = ConfigChangeEstimateGraphQLField(
        "description"
    )
    "A possibly longer description of what was updated."

    @classmethod
    def estimate(cls) -> "TimeSpanFields":
        """Estimated time required to effectuate the change."""
        return TimeSpanFields("estimate")

    def fields(
        self, *subfields: Union[ConfigChangeEstimateGraphQLField, "TimeSpanFields"]
    ) -> "ConfigChangeEstimateFields":
        """Subfields should come from the ConfigChangeEstimateFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigChangeEstimateFields":
        self._alias = alias
        return self


class ConfigurationFields(GraphQLField):
    @classmethod
    def conditions(cls) -> "ConfigurationConditionsFields":
        return ConfigurationConditionsFields("conditions")

    @classmethod
    def target(cls) -> "ConfigurationTargetFields":
        return ConfigurationTargetFields("target")

    @classmethod
    def observing_mode(cls) -> "ConfigurationObservingModeFields":
        return ConfigurationObservingModeFields("observingMode")

    altair_mode: "ConfigurationGraphQLField" = ConfigurationGraphQLField("altairMode")
    scheduling_mode: "ConfigurationGraphQLField" = ConfigurationGraphQLField(
        "schedulingMode"
    )
    "What the Scheduler may do to the observation.  Part of the configuration, and so\napproved with it: an approved mode covers itself and every looser one.  The\nTarget of Opportunity activation is not part of the configuration; it is\napproved program-wide, as the program's `tooActivationCeiling`."

    def fields(
        self,
        *subfields: Union[
            ConfigurationGraphQLField,
            "ConfigurationConditionsFields",
            "ConfigurationObservingModeFields",
            "ConfigurationTargetFields",
        ],
    ) -> "ConfigurationFields":
        """Subfields should come from the ConfigurationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationFields":
        self._alias = alias
        return self


class ConfigurationConditionsFields(GraphQLField):
    image_quality: "ConfigurationConditionsGraphQLField" = (
        ConfigurationConditionsGraphQLField("imageQuality")
    )
    cloud_extinction: "ConfigurationConditionsGraphQLField" = (
        ConfigurationConditionsGraphQLField("cloudExtinction")
    )
    sky_background: "ConfigurationConditionsGraphQLField" = (
        ConfigurationConditionsGraphQLField("skyBackground")
    )
    water_vapor: "ConfigurationConditionsGraphQLField" = (
        ConfigurationConditionsGraphQLField("waterVapor")
    )

    def fields(
        self, *subfields: ConfigurationConditionsGraphQLField
    ) -> "ConfigurationConditionsFields":
        """Subfields should come from the ConfigurationConditionsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationConditionsFields":
        self._alias = alias
        return self


class ConfigurationFlamingos2ImagingFields(GraphQLField):
    filters: "ConfigurationFlamingos2ImagingGraphQLField" = (
        ConfigurationFlamingos2ImagingGraphQLField("filters")
    )

    def fields(
        self, *subfields: ConfigurationFlamingos2ImagingGraphQLField
    ) -> "ConfigurationFlamingos2ImagingFields":
        """Subfields should come from the ConfigurationFlamingos2ImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationFlamingos2ImagingFields":
        self._alias = alias
        return self


class ConfigurationFlamingos2LongSlitFields(GraphQLField):
    disperser: "ConfigurationFlamingos2LongSlitGraphQLField" = (
        ConfigurationFlamingos2LongSlitGraphQLField("disperser")
    )

    def fields(
        self, *subfields: ConfigurationFlamingos2LongSlitGraphQLField
    ) -> "ConfigurationFlamingos2LongSlitFields":
        """Subfields should come from the ConfigurationFlamingos2LongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationFlamingos2LongSlitFields":
        self._alias = alias
        return self


class ConfigurationFlamingos2MosFields(GraphQLField):
    disperser: "ConfigurationFlamingos2MosGraphQLField" = (
        ConfigurationFlamingos2MosGraphQLField("disperser")
    )

    def fields(
        self, *subfields: ConfigurationFlamingos2MosGraphQLField
    ) -> "ConfigurationFlamingos2MosFields":
        """Subfields should come from the ConfigurationFlamingos2MosFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationFlamingos2MosFields":
        self._alias = alias
        return self


class ConfigurationGhostIfuFields(GraphQLField):
    resolution_mode: "ConfigurationGhostIfuGraphQLField" = (
        ConfigurationGhostIfuGraphQLField("resolutionMode")
    )

    def fields(
        self, *subfields: ConfigurationGhostIfuGraphQLField
    ) -> "ConfigurationGhostIfuFields":
        """Subfields should come from the ConfigurationGhostIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGhostIfuFields":
        self._alias = alias
        return self


class ConfigurationGmosNorthIfuFields(GraphQLField):
    grating: "ConfigurationGmosNorthIfuGraphQLField" = (
        ConfigurationGmosNorthIfuGraphQLField("grating")
    )
    fpu: "ConfigurationGmosNorthIfuGraphQLField" = (
        ConfigurationGmosNorthIfuGraphQLField("fpu")
    )

    def fields(
        self, *subfields: ConfigurationGmosNorthIfuGraphQLField
    ) -> "ConfigurationGmosNorthIfuFields":
        """Subfields should come from the ConfigurationGmosNorthIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGmosNorthIfuFields":
        self._alias = alias
        return self


class ConfigurationGmosNorthImagingFields(GraphQLField):
    filters: "ConfigurationGmosNorthImagingGraphQLField" = (
        ConfigurationGmosNorthImagingGraphQLField("filters")
    )

    def fields(
        self, *subfields: ConfigurationGmosNorthImagingGraphQLField
    ) -> "ConfigurationGmosNorthImagingFields":
        """Subfields should come from the ConfigurationGmosNorthImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGmosNorthImagingFields":
        self._alias = alias
        return self


class ConfigurationGmosNorthLongSlitFields(GraphQLField):
    grating: "ConfigurationGmosNorthLongSlitGraphQLField" = (
        ConfigurationGmosNorthLongSlitGraphQLField("grating")
    )
    is_nod_and_shuffle: "ConfigurationGmosNorthLongSlitGraphQLField" = (
        ConfigurationGmosNorthLongSlitGraphQLField("isNodAndShuffle")
    )
    "Whether the observation nods and shuffles.  None of the nod & shuffle\nsettings are part of the configuration."

    def fields(
        self, *subfields: ConfigurationGmosNorthLongSlitGraphQLField
    ) -> "ConfigurationGmosNorthLongSlitFields":
        """Subfields should come from the ConfigurationGmosNorthLongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGmosNorthLongSlitFields":
        self._alias = alias
        return self


class ConfigurationGmosNorthMosFields(GraphQLField):
    grating: "ConfigurationGmosNorthMosGraphQLField" = (
        ConfigurationGmosNorthMosGraphQLField("grating")
    )
    is_nod_and_shuffle: "ConfigurationGmosNorthMosGraphQLField" = (
        ConfigurationGmosNorthMosGraphQLField("isNodAndShuffle")
    )
    "Whether the observation nods and shuffles.  None of the nod & shuffle\nsettings are part of the configuration."

    def fields(
        self, *subfields: ConfigurationGmosNorthMosGraphQLField
    ) -> "ConfigurationGmosNorthMosFields":
        """Subfields should come from the ConfigurationGmosNorthMosFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGmosNorthMosFields":
        self._alias = alias
        return self


class ConfigurationGmosSouthIfuFields(GraphQLField):
    grating: "ConfigurationGmosSouthIfuGraphQLField" = (
        ConfigurationGmosSouthIfuGraphQLField("grating")
    )
    fpu: "ConfigurationGmosSouthIfuGraphQLField" = (
        ConfigurationGmosSouthIfuGraphQLField("fpu")
    )

    def fields(
        self, *subfields: ConfigurationGmosSouthIfuGraphQLField
    ) -> "ConfigurationGmosSouthIfuFields":
        """Subfields should come from the ConfigurationGmosSouthIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGmosSouthIfuFields":
        self._alias = alias
        return self


class ConfigurationGmosSouthImagingFields(GraphQLField):
    filters: "ConfigurationGmosSouthImagingGraphQLField" = (
        ConfigurationGmosSouthImagingGraphQLField("filters")
    )

    def fields(
        self, *subfields: ConfigurationGmosSouthImagingGraphQLField
    ) -> "ConfigurationGmosSouthImagingFields":
        """Subfields should come from the ConfigurationGmosSouthImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGmosSouthImagingFields":
        self._alias = alias
        return self


class ConfigurationGmosSouthLongSlitFields(GraphQLField):
    grating: "ConfigurationGmosSouthLongSlitGraphQLField" = (
        ConfigurationGmosSouthLongSlitGraphQLField("grating")
    )
    is_nod_and_shuffle: "ConfigurationGmosSouthLongSlitGraphQLField" = (
        ConfigurationGmosSouthLongSlitGraphQLField("isNodAndShuffle")
    )
    "Whether the observation nods and shuffles.  None of the nod & shuffle\nsettings are part of the configuration."

    def fields(
        self, *subfields: ConfigurationGmosSouthLongSlitGraphQLField
    ) -> "ConfigurationGmosSouthLongSlitFields":
        """Subfields should come from the ConfigurationGmosSouthLongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGmosSouthLongSlitFields":
        self._alias = alias
        return self


class ConfigurationGmosSouthMosFields(GraphQLField):
    grating: "ConfigurationGmosSouthMosGraphQLField" = (
        ConfigurationGmosSouthMosGraphQLField("grating")
    )
    is_nod_and_shuffle: "ConfigurationGmosSouthMosGraphQLField" = (
        ConfigurationGmosSouthMosGraphQLField("isNodAndShuffle")
    )
    "Whether the observation nods and shuffles.  None of the nod & shuffle\nsettings are part of the configuration."

    def fields(
        self, *subfields: ConfigurationGmosSouthMosGraphQLField
    ) -> "ConfigurationGmosSouthMosFields":
        """Subfields should come from the ConfigurationGmosSouthMosFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGmosSouthMosFields":
        self._alias = alias
        return self


class ConfigurationGnirsIfuFields(GraphQLField):
    grating: "ConfigurationGnirsIfuGraphQLField" = ConfigurationGnirsIfuGraphQLField(
        "grating"
    )
    fpu: "ConfigurationGnirsIfuGraphQLField" = ConfigurationGnirsIfuGraphQLField("fpu")

    def fields(
        self, *subfields: ConfigurationGnirsIfuGraphQLField
    ) -> "ConfigurationGnirsIfuFields":
        """Subfields should come from the ConfigurationGnirsIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGnirsIfuFields":
        self._alias = alias
        return self


class ConfigurationGnirsImagingFields(GraphQLField):
    camera: "ConfigurationGnirsImagingGraphQLField" = (
        ConfigurationGnirsImagingGraphQLField("camera")
    )
    filters: "ConfigurationGnirsImagingGraphQLField" = (
        ConfigurationGnirsImagingGraphQLField("filters")
    )

    def fields(
        self, *subfields: ConfigurationGnirsImagingGraphQLField
    ) -> "ConfigurationGnirsImagingFields":
        """Subfields should come from the ConfigurationGnirsImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGnirsImagingFields":
        self._alias = alias
        return self


class ConfigurationGnirsLongSlitFields(GraphQLField):
    grating: "ConfigurationGnirsLongSlitGraphQLField" = (
        ConfigurationGnirsLongSlitGraphQLField("grating")
    )
    camera: "ConfigurationGnirsLongSlitGraphQLField" = (
        ConfigurationGnirsLongSlitGraphQLField("camera")
    )
    prism: "ConfigurationGnirsLongSlitGraphQLField" = (
        ConfigurationGnirsLongSlitGraphQLField("prism")
    )

    def fields(
        self, *subfields: ConfigurationGnirsLongSlitGraphQLField
    ) -> "ConfigurationGnirsLongSlitFields":
        """Subfields should come from the ConfigurationGnirsLongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationGnirsLongSlitFields":
        self._alias = alias
        return self


class ConfigurationIgrins2LongSlitFields(GraphQLField):
    ignore: "ConfigurationIgrins2LongSlitGraphQLField" = (
        ConfigurationIgrins2LongSlitGraphQLField("ignore")
    )

    def fields(
        self, *subfields: ConfigurationIgrins2LongSlitGraphQLField
    ) -> "ConfigurationIgrins2LongSlitFields":
        """Subfields should come from the ConfigurationIgrins2LongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationIgrins2LongSlitFields":
        self._alias = alias
        return self


class ConfigurationObservingModeFields(GraphQLField):
    instrument: "ConfigurationObservingModeGraphQLField" = (
        ConfigurationObservingModeGraphQLField("instrument")
    )
    mode: "ConfigurationObservingModeGraphQLField" = (
        ConfigurationObservingModeGraphQLField("mode")
    )

    @classmethod
    def gmos_north_long_slit(cls) -> "ConfigurationGmosNorthLongSlitFields":
        return ConfigurationGmosNorthLongSlitFields("gmosNorthLongSlit")

    @classmethod
    def gmos_south_long_slit(cls) -> "ConfigurationGmosSouthLongSlitFields":
        return ConfigurationGmosSouthLongSlitFields("gmosSouthLongSlit")

    @classmethod
    def gmos_north_mos(cls) -> "ConfigurationGmosNorthMosFields":
        return ConfigurationGmosNorthMosFields("gmosNorthMos")

    @classmethod
    def gmos_south_mos(cls) -> "ConfigurationGmosSouthMosFields":
        return ConfigurationGmosSouthMosFields("gmosSouthMos")

    @classmethod
    def gmos_north_ifu(cls) -> "ConfigurationGmosNorthIfuFields":
        return ConfigurationGmosNorthIfuFields("gmosNorthIfu")

    @classmethod
    def gmos_south_ifu(cls) -> "ConfigurationGmosSouthIfuFields":
        return ConfigurationGmosSouthIfuFields("gmosSouthIfu")

    @classmethod
    def gmos_north_imaging(cls) -> "ConfigurationGmosNorthImagingFields":
        return ConfigurationGmosNorthImagingFields("gmosNorthImaging")

    @classmethod
    def gmos_south_imaging(cls) -> "ConfigurationGmosSouthImagingFields":
        return ConfigurationGmosSouthImagingFields("gmosSouthImaging")

    @classmethod
    def flamingos_2_imaging(cls) -> "ConfigurationFlamingos2ImagingFields":
        return ConfigurationFlamingos2ImagingFields("flamingos2Imaging")

    @classmethod
    def flamingos_2_long_slit(cls) -> "ConfigurationFlamingos2LongSlitFields":
        return ConfigurationFlamingos2LongSlitFields("flamingos2LongSlit")

    @classmethod
    def flamingos_2_mos(cls) -> "ConfigurationFlamingos2MosFields":
        return ConfigurationFlamingos2MosFields("flamingos2Mos")

    @classmethod
    def ghost_ifu(cls) -> "ConfigurationGhostIfuFields":
        return ConfigurationGhostIfuFields("ghostIfu")

    @classmethod
    def gnirs_long_slit(cls) -> "ConfigurationGnirsLongSlitFields":
        return ConfigurationGnirsLongSlitFields("gnirsLongSlit")

    @classmethod
    def gnirs_ifu(cls) -> "ConfigurationGnirsIfuFields":
        return ConfigurationGnirsIfuFields("gnirsIfu")

    @classmethod
    def gnirs_imaging(cls) -> "ConfigurationGnirsImagingFields":
        return ConfigurationGnirsImagingFields("gnirsImaging")

    @classmethod
    def igrins_2_long_slit(cls) -> "ConfigurationIgrins2LongSlitFields":
        return ConfigurationIgrins2LongSlitFields("igrins2LongSlit")

    @classmethod
    def visitor(cls) -> "ConfigurationVisitorFields":
        return ConfigurationVisitorFields("visitor")

    def fields(
        self,
        *subfields: Union[
            ConfigurationObservingModeGraphQLField,
            "ConfigurationFlamingos2ImagingFields",
            "ConfigurationFlamingos2LongSlitFields",
            "ConfigurationFlamingos2MosFields",
            "ConfigurationGhostIfuFields",
            "ConfigurationGmosNorthIfuFields",
            "ConfigurationGmosNorthImagingFields",
            "ConfigurationGmosNorthLongSlitFields",
            "ConfigurationGmosNorthMosFields",
            "ConfigurationGmosSouthIfuFields",
            "ConfigurationGmosSouthImagingFields",
            "ConfigurationGmosSouthLongSlitFields",
            "ConfigurationGmosSouthMosFields",
            "ConfigurationGnirsIfuFields",
            "ConfigurationGnirsImagingFields",
            "ConfigurationGnirsLongSlitFields",
            "ConfigurationIgrins2LongSlitFields",
            "ConfigurationVisitorFields",
        ],
    ) -> "ConfigurationObservingModeFields":
        """Subfields should come from the ConfigurationObservingModeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationObservingModeFields":
        self._alias = alias
        return self


class ConfigurationRequestFields(GraphQLField):
    id: "ConfigurationRequestGraphQLField" = ConfigurationRequestGraphQLField("id")

    @classmethod
    def program(cls) -> "ProgramFields":
        return ProgramFields("program")

    status: "ConfigurationRequestGraphQLField" = ConfigurationRequestGraphQLField(
        "status"
    )
    justification: "ConfigurationRequestGraphQLField" = (
        ConfigurationRequestGraphQLField("justification")
    )
    feedback: "ConfigurationRequestGraphQLField" = ConfigurationRequestGraphQLField(
        "feedback"
    )
    "Staff feedback on the request."
    created_at: "ConfigurationRequestGraphQLField" = ConfigurationRequestGraphQLField(
        "createdAt"
    )
    "Time at which the request was created."
    updated_at: "ConfigurationRequestGraphQLField" = ConfigurationRequestGraphQLField(
        "updatedAt"
    )
    "Time at which the request was last updated."

    @classmethod
    def configuration(cls) -> "ConfigurationFields":
        return ConfigurationFields("configuration")

    applicable_observations: "ConfigurationRequestGraphQLField" = (
        ConfigurationRequestGraphQLField("applicableObservations")
    )

    def fields(
        self,
        *subfields: Union[
            ConfigurationRequestGraphQLField, "ConfigurationFields", "ProgramFields"
        ],
    ) -> "ConfigurationRequestFields":
        """Subfields should come from the ConfigurationRequestFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationRequestFields":
        self._alias = alias
        return self


class ConfigurationRequestSelectResultFields(GraphQLField):
    """The matching configuration requests, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "ConfigurationRequestFields":
        """Matching configuration requests up to the return size limit of 1000"""
        return ConfigurationRequestFields("matches")

    has_more: "ConfigurationRequestSelectResultGraphQLField" = (
        ConfigurationRequestSelectResultGraphQLField("hasMore")
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self,
        *subfields: Union[
            ConfigurationRequestSelectResultGraphQLField, "ConfigurationRequestFields"
        ],
    ) -> "ConfigurationRequestSelectResultFields":
        """Subfields should come from the ConfigurationRequestSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationRequestSelectResultFields":
        self._alias = alias
        return self


class ConfigurationTargetFields(GraphQLField):
    """A configuration target will define either coordinates or a region."""

    @classmethod
    def coordinates(cls) -> "CoordinatesFields":
        return CoordinatesFields("coordinates")

    @classmethod
    def region(cls) -> "RegionFields":
        return RegionFields("region")

    def fields(
        self,
        *subfields: Union[
            ConfigurationTargetGraphQLField, "CoordinatesFields", "RegionFields"
        ],
    ) -> "ConfigurationTargetFields":
        """Subfields should come from the ConfigurationTargetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationTargetFields":
        self._alias = alias
        return self


class ConfigurationVisitorFields(GraphQLField):
    mode: "ConfigurationVisitorGraphQLField" = ConfigurationVisitorGraphQLField("mode")

    @classmethod
    def radius(cls) -> "AngleFields":
        return AngleFields("radius")

    def fields(
        self, *subfields: Union[ConfigurationVisitorGraphQLField, "AngleFields"]
    ) -> "ConfigurationVisitorFields":
        """Subfields should come from the ConfigurationVisitorFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConfigurationVisitorFields":
        self._alias = alias
        return self


class ConstraintSetFields(GraphQLField):
    image_quality: "ConstraintSetGraphQLField" = ConstraintSetGraphQLField(
        "imageQuality"
    )
    "Image quality"
    cloud_extinction: "ConstraintSetGraphQLField" = ConstraintSetGraphQLField(
        "cloudExtinction"
    )
    "Cloud extinction"
    sky_background: "ConstraintSetGraphQLField" = ConstraintSetGraphQLField(
        "skyBackground"
    )
    "Sky background"
    water_vapor: "ConstraintSetGraphQLField" = ConstraintSetGraphQLField("waterVapor")
    "Water vapor"

    @classmethod
    def elevation_range(cls) -> "ElevationRangeFields":
        """Either air mass range or elevation range"""
        return ElevationRangeFields("elevationRange")

    def fields(
        self, *subfields: Union[ConstraintSetGraphQLField, "ElevationRangeFields"]
    ) -> "ConstraintSetFields":
        """Subfields should come from the ConstraintSetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ConstraintSetFields":
        self._alias = alias
        return self


class CoordinateLimitsFields(GraphQLField):
    """RA/Dec limits."""

    @classmethod
    def ra_start(cls) -> "RightAscensionFields":
        """The start limit defines the beginning (inclusive) of an RA range in which
        observations will be accepted."""
        return RightAscensionFields("raStart")

    @classmethod
    def ra_end(cls) -> "RightAscensionFields":
        """The end limit defines the end (inclusive) of an RA range in which observations
        will be accepted."""
        return RightAscensionFields("raEnd")

    @classmethod
    def dec_start(cls) -> "DeclinationFields":
        """The start limit defines the beginning (inclusive) of a declination range in
        which observations will be accepted."""
        return DeclinationFields("decStart")

    @classmethod
    def dec_end(cls) -> "DeclinationFields":
        """The end limit defines the end (inclusive) of a declination range in which
        observations will be accepted."""
        return DeclinationFields("decEnd")

    def fields(
        self,
        *subfields: Union[
            CoordinateLimitsGraphQLField, "DeclinationFields", "RightAscensionFields"
        ],
    ) -> "CoordinateLimitsFields":
        """Subfields should come from the CoordinateLimitsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CoordinateLimitsFields":
        self._alias = alias
        return self


class CoordinatesFields(GraphQLField):
    @classmethod
    def ra(cls) -> "RightAscensionFields":
        """Right Ascension"""
        return RightAscensionFields("ra")

    @classmethod
    def dec(cls) -> "DeclinationFields":
        """Declination"""
        return DeclinationFields("dec")

    def fields(
        self,
        *subfields: Union[
            CoordinatesGraphQLField, "DeclinationFields", "RightAscensionFields"
        ],
    ) -> "CoordinatesFields":
        """Subfields should come from the CoordinatesFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CoordinatesFields":
        self._alias = alias
        return self


class CopiedObservationFields(GraphQLField):
    """An observation copied to another program."""

    original_observation_id: "CopiedObservationGraphQLField" = (
        CopiedObservationGraphQLField("originalObservationId")
    )
    "The observation the copy was made from."

    @classmethod
    def new_observation(cls) -> "ObservationFields":
        """The copy, in the destination program."""
        return ObservationFields("newObservation")

    def fields(
        self, *subfields: Union[CopiedObservationGraphQLField, "ObservationFields"]
    ) -> "CopiedObservationFields":
        """Subfields should come from the CopiedObservationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CopiedObservationFields":
        self._alias = alias
        return self


class CopyObservationsResultFields(GraphQLField):
    """The result of copying observations to another program."""

    @classmethod
    def copies(cls) -> "CopiedObservationFields":
        """The copies, in the order they were placed in the destination program."""
        return CopiedObservationFields("copies")

    has_more: "CopyObservationsResultGraphQLField" = CopyObservationsResultGraphQLField(
        "hasMore"
    )
    "Always `false`: every copy is returned."

    def fields(
        self,
        *subfields: Union[
            CopyObservationsResultGraphQLField, "CopiedObservationFields"
        ],
    ) -> "CopyObservationsResultFields":
        """Subfields should come from the CopyObservationsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CopyObservationsResultFields":
        self._alias = alias
        return self


class CreateCallForProposalsResultFields(GraphQLField):
    @classmethod
    def call_for_proposals(cls) -> "CallForProposalsFields":
        return CallForProposalsFields("callForProposals")

    def fields(
        self,
        *subfields: Union[
            CreateCallForProposalsResultGraphQLField, "CallForProposalsFields"
        ],
    ) -> "CreateCallForProposalsResultFields":
        """Subfields should come from the CreateCallForProposalsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CreateCallForProposalsResultFields":
        self._alias = alias
        return self


class CreateGroupResultFields(GraphQLField):
    """The result of creating a new group."""

    @classmethod
    def group(cls) -> "GroupFields":
        """The newly created group."""
        return GroupFields("group")

    def fields(
        self, *subfields: Union[CreateGroupResultGraphQLField, "GroupFields"]
    ) -> "CreateGroupResultFields":
        """Subfields should come from the CreateGroupResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CreateGroupResultFields":
        self._alias = alias
        return self


class CreateObservationResultFields(GraphQLField):
    """The result of creating a new observation."""

    @classmethod
    def observation(cls) -> "ObservationFields":
        """The newly created observation."""
        return ObservationFields("observation")

    def fields(
        self,
        *subfields: Union[CreateObservationResultGraphQLField, "ObservationFields"],
    ) -> "CreateObservationResultFields":
        """Subfields should come from the CreateObservationResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CreateObservationResultFields":
        self._alias = alias
        return self


class CreateProgramNoteResultFields(GraphQLField):
    @classmethod
    def program_note(cls) -> "ProgramNoteFields":
        """The newly create program note."""
        return ProgramNoteFields("programNote")

    def fields(
        self,
        *subfields: Union[CreateProgramNoteResultGraphQLField, "ProgramNoteFields"],
    ) -> "CreateProgramNoteResultFields":
        """Subfields should come from the CreateProgramNoteResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CreateProgramNoteResultFields":
        self._alias = alias
        return self


class CreateProgramResultFields(GraphQLField):
    """The result of creating a new program."""

    @classmethod
    def program(cls) -> "ProgramFields":
        """The newly created program."""
        return ProgramFields("program")

    def fields(
        self, *subfields: Union[CreateProgramResultGraphQLField, "ProgramFields"]
    ) -> "CreateProgramResultFields":
        """Subfields should come from the CreateProgramResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CreateProgramResultFields":
        self._alias = alias
        return self


class CreateProposalResultFields(GraphQLField):
    """The result of creating new proposal"""

    @classmethod
    def proposal(cls) -> "ProposalFields":
        """The newly created proposal."""
        return ProposalFields("proposal")

    def fields(
        self, *subfields: Union[CreateProposalResultGraphQLField, "ProposalFields"]
    ) -> "CreateProposalResultFields":
        """Subfields should come from the CreateProposalResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CreateProposalResultFields":
        self._alias = alias
        return self


class CreateTargetResultFields(GraphQLField):
    """The result of creating a new target."""

    @classmethod
    def target(cls) -> "TargetFields":
        """The newly created target."""
        return TargetFields("target")

    def fields(
        self, *subfields: Union[CreateTargetResultGraphQLField, "TargetFields"]
    ) -> "CreateTargetResultFields":
        """Subfields should come from the CreateTargetResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CreateTargetResultFields":
        self._alias = alias
        return self


class CreateUserInvitationResultFields(GraphQLField):
    @classmethod
    def invitation(cls) -> "UserInvitationFields":
        """The created invitation."""
        return UserInvitationFields("invitation")

    key: "CreateUserInvitationResultGraphQLField" = (
        CreateUserInvitationResultGraphQLField("key")
    )
    "Give this key to the person you wish to invite. They can later redeem the invitation."

    def fields(
        self,
        *subfields: Union[
            CreateUserInvitationResultGraphQLField, "UserInvitationFields"
        ],
    ) -> "CreateUserInvitationResultFields":
        """Subfields should come from the CreateUserInvitationResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "CreateUserInvitationResultFields":
        self._alias = alias
        return self


class DarkFields(GraphQLField):
    """Dark calibration step"""

    step_type: "DarkGraphQLField" = DarkGraphQLField("stepType")
    "Step type"

    def fields(self, *subfields: DarkGraphQLField) -> "DarkFields":
        """Subfields should come from the DarkFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DarkFields":
        self._alias = alias
        return self


class DatasetFields(GraphQLField):
    id: "DatasetGraphQLField" = DatasetGraphQLField("id")
    "Dataset id."

    @classmethod
    def step(cls) -> "StepRecordFields":
        """The corresponding step."""
        return StepRecordFields("step")

    index: "DatasetGraphQLField" = DatasetGraphQLField("index")
    "Exposure index within the step."

    @classmethod
    def reference(cls) -> "DatasetReferenceFields":
        """Dataset reference, assuming the observation has an observation reference."""
        return DatasetReferenceFields("reference")

    @classmethod
    def observation(cls) -> "ObservationFields":
        """Observation associated with this dataset."""
        return ObservationFields("observation")

    @classmethod
    def visit(cls) -> "VisitFields":
        """Visit associated with this dataset."""
        return VisitFields("visit")

    @classmethod
    def events(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "ExecutionEventSelectResultFields":
        """Events associated with the dataset."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "ExecutionEventId", "value": offset},
            "OFFSET_AT": {"type": "ExecutionEventId", "value": offset_at},
            "OFFSET_AFTER": {"type": "ExecutionEventId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return ExecutionEventSelectResultFields("events", arguments=cleared_arguments)

    filename: "DatasetGraphQLField" = DatasetGraphQLField("filename")
    "Dataset filename."
    qa_state: "DatasetGraphQLField" = DatasetGraphQLField("qaState")
    "Dataset QA state, if any has been set."
    comment: "DatasetGraphQLField" = DatasetGraphQLField("comment")
    "Dataset comment, if any has been set."
    idempotency_key: "DatasetGraphQLField" = DatasetGraphQLField("idempotencyKey")
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe dataset is created and is used to enable problem-free retry in the case of\nfailure."

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """Dataset time interval, if the dataset collection has started."""
        return TimestampIntervalFields("interval")

    is_written: "DatasetGraphQLField" = DatasetGraphQLField("isWritten")
    "Has the dataset been written to disk?  Note, we assume the dataset has been\nwritten when an `END_WRITE` event is received from Observe."

    def fields(
        self,
        *subfields: Union[
            DatasetGraphQLField,
            "DatasetReferenceFields",
            "ExecutionEventSelectResultFields",
            "ObservationFields",
            "StepRecordFields",
            "TimestampIntervalFields",
            "VisitFields",
        ],
    ) -> "DatasetFields":
        """Subfields should come from the DatasetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DatasetFields":
        self._alias = alias
        return self


class DatasetChronicleEntryFields(GraphQLField):
    """The Chronicle entry for dataset updates."""

    id: "DatasetChronicleEntryGraphQLField" = DatasetChronicleEntryGraphQLField("id")
    transaction_id: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("transactionId")
    )

    @classmethod
    def user(cls) -> "UserFields":
        """The user who performed the insertion or update."""
        return UserFields("user")

    timestamp: "DatasetChronicleEntryGraphQLField" = DatasetChronicleEntryGraphQLField(
        "timestamp"
    )
    "When the update happened."
    operation: "DatasetChronicleEntryGraphQLField" = DatasetChronicleEntryGraphQLField(
        "operation"
    )
    "The database operation that was performed."

    @classmethod
    def dataset(cls) -> "DatasetFields":
        """The dataset that was inserted or updated."""
        return DatasetFields("dataset")

    mod_dataset_id: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("modDatasetId")
    )
    mod_step_id: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("modStepId")
    )
    mod_observation_id: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("modObservationId")
    )
    mod_visit_id: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("modVisitId")
    )
    mod_reference: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("modReference")
    )
    mod_filename: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("modFilename")
    )
    mod_qa_state: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("modQaState")
    )
    mod_interval: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("modInterval")
    )
    mod_comment: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("modComment")
    )
    new_dataset_id: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("newDatasetId")
    )
    new_step_id: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("newStepId")
    )
    new_observation_id: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("newObservationId")
    )
    new_visit_id: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("newVisitId")
    )
    new_reference: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("newReference")
    )
    new_filename: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("newFilename")
    )
    new_qa_state: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("newQaState")
    )

    @classmethod
    def new_interval(cls) -> "TimestampIntervalFields":
        return TimestampIntervalFields("newInterval")

    new_comment: "DatasetChronicleEntryGraphQLField" = (
        DatasetChronicleEntryGraphQLField("newComment")
    )

    def fields(
        self,
        *subfields: Union[
            DatasetChronicleEntryGraphQLField,
            "DatasetFields",
            "TimestampIntervalFields",
            "UserFields",
        ],
    ) -> "DatasetChronicleEntryFields":
        """Subfields should come from the DatasetChronicleEntryFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DatasetChronicleEntryFields":
        self._alias = alias
        return self


class DatasetChronicleEntrySelectResultFields(GraphQLField):
    @classmethod
    def matches(cls) -> "DatasetChronicleEntryFields":
        """Matching entries up to the return size limit of 1000"""
        return DatasetChronicleEntryFields("matches")

    has_more: "DatasetChronicleEntrySelectResultGraphQLField" = (
        DatasetChronicleEntrySelectResultGraphQLField("hasMore")
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self,
        *subfields: Union[
            DatasetChronicleEntrySelectResultGraphQLField, "DatasetChronicleEntryFields"
        ],
    ) -> "DatasetChronicleEntrySelectResultFields":
        """Subfields should come from the DatasetChronicleEntrySelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DatasetChronicleEntrySelectResultFields":
        self._alias = alias
        return self


class DatasetEstimateFields(GraphQLField):
    """Time estimate for taking an individual dataset."""

    @classmethod
    def exposure(cls) -> "TimeSpanFields":
        """The exposure time itself.  For a GMOS nod & shuffle science step, the time
        the whole step takes: every cycle at both nod positions and its overhead."""
        return TimeSpanFields("exposure")

    @classmethod
    def readout(cls) -> "TimeSpanFields":
        """Time required to readout the detector"""
        return TimeSpanFields("readout")

    @classmethod
    def write(cls) -> "TimeSpanFields":
        """Time required to write the data to the storage system"""
        return TimeSpanFields("write")

    @classmethod
    def estimate(cls) -> "TimeSpanFields":
        """Total estimate for the dataset, summing exposure, readout and write"""
        return TimeSpanFields("estimate")

    def fields(
        self, *subfields: Union[DatasetEstimateGraphQLField, "TimeSpanFields"]
    ) -> "DatasetEstimateFields":
        """Subfields should come from the DatasetEstimateFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DatasetEstimateFields":
        self._alias = alias
        return self


class DatasetEventFields(GraphQLField):
    """Dataset-level events.  A single dataset will be associated with multiple events
    as it makes its way through observe, readout and write stages."""

    id: "DatasetEventGraphQLField" = DatasetEventGraphQLField("id")
    "Event id."

    @classmethod
    def visit(cls) -> "VisitFields":
        """Visit associated with the event."""
        return VisitFields("visit")

    @classmethod
    def observation(cls) -> "ObservationFields":
        """Observation whose execution produced this event."""
        return ObservationFields("observation")

    recorded_time: "DatasetEventGraphQLField" = DatasetEventGraphQLField("recordedTime")
    "Time at which this event was recorded in the database."
    received: "DatasetEventGraphQLField" = DatasetEventGraphQLField("received")
    "Deprecated alias for `recordedTime`."
    client_time: "DatasetEventGraphQLField" = DatasetEventGraphQLField("clientTime")
    "Client-supplied event time, if provided."
    effective_time: "DatasetEventGraphQLField" = DatasetEventGraphQLField(
        "effectiveTime"
    )
    "Time we associate with this event.  This is the client-supplied event time when\none was provided, otherwise the time the event was recorded (see `recordedTime`)."
    event_type: "DatasetEventGraphQLField" = DatasetEventGraphQLField("eventType")
    "Event type."

    @classmethod
    def atom(cls) -> "AtomRecordFields":
        """Atom associated with this event."""
        return AtomRecordFields("atom")

    @classmethod
    def step(cls) -> "StepRecordFields":
        """The associated step."""
        return StepRecordFields("step")

    dataset_stage: "DatasetEventGraphQLField" = DatasetEventGraphQLField("datasetStage")
    "Dataset execution stage."

    @classmethod
    def dataset(cls) -> "DatasetFields":
        """The associated dataset."""
        return DatasetFields("dataset")

    idempotency_key: "DatasetEventGraphQLField" = DatasetEventGraphQLField(
        "idempotencyKey"
    )
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."

    def fields(
        self,
        *subfields: Union[
            DatasetEventGraphQLField,
            "AtomRecordFields",
            "DatasetFields",
            "ObservationFields",
            "StepRecordFields",
            "VisitFields",
        ],
    ) -> "DatasetEventFields":
        """Subfields should come from the DatasetEventFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DatasetEventFields":
        self._alias = alias
        return self


class DatasetQaCountsFields(GraphQLField):
    """The number of an observation's written science datasets in each QA state.
    Datasets that were never written, such as those of aborted exposures, are not
    counted."""

    total: "DatasetQaCountsGraphQLField" = DatasetQaCountsGraphQLField("total")
    "All science datasets."
    pass_: "DatasetQaCountsGraphQLField" = DatasetQaCountsGraphQLField("pass")
    "Science datasets whose QA state is PASS."
    usable: "DatasetQaCountsGraphQLField" = DatasetQaCountsGraphQLField("usable")
    "Science datasets whose QA state is USABLE."
    fail: "DatasetQaCountsGraphQLField" = DatasetQaCountsGraphQLField("fail")
    "Science datasets whose QA state is FAIL."
    not_assessed: "DatasetQaCountsGraphQLField" = DatasetQaCountsGraphQLField(
        "notAssessed"
    )
    "Science datasets with no QA state yet."

    def fields(
        self, *subfields: DatasetQaCountsGraphQLField
    ) -> "DatasetQaCountsFields":
        """Subfields should come from the DatasetQaCountsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DatasetQaCountsFields":
        self._alias = alias
        return self


class DatasetReferenceFields(GraphQLField):
    """Dataset reference type, broken into its constituient parts and including
    a formatted label."""

    label: "DatasetReferenceGraphQLField" = DatasetReferenceGraphQLField("label")
    "Formatted dataset reference label."

    @classmethod
    def observation(cls) -> "ObservationReferenceFields":
        """The observation reference."""
        return ObservationReferenceFields("observation")

    step_index: "DatasetReferenceGraphQLField" = DatasetReferenceGraphQLField(
        "stepIndex"
    )
    "The step index relative to its observation."
    exposure_index: "DatasetReferenceGraphQLField" = DatasetReferenceGraphQLField(
        "exposureIndex"
    )
    "The exposure index relative to its step."

    def fields(
        self,
        *subfields: Union[DatasetReferenceGraphQLField, "ObservationReferenceFields"],
    ) -> "DatasetReferenceFields":
        """Subfields should come from the DatasetReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DatasetReferenceFields":
        self._alias = alias
        return self


class DatasetSelectResultFields(GraphQLField):
    """The matching dataset results, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "DatasetFields":
        """Matching datasets up to the return size limit of 1000"""
        return DatasetFields("matches")

    has_more: "DatasetSelectResultGraphQLField" = DatasetSelectResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self, *subfields: Union[DatasetSelectResultGraphQLField, "DatasetFields"]
    ) -> "DatasetSelectResultFields":
        """Subfields should come from the DatasetSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DatasetSelectResultFields":
        self._alias = alias
        return self


class DateIntervalFields(GraphQLField):
    """Date interval marked by a start 'Date' (inclusive) and an end 'Date' (exclusive).
    Dates are interpreted as local dates."""

    start: "DateIntervalGraphQLField" = DateIntervalGraphQLField("start")
    "Start date, local to the observation site, of the interval (inclusive)."
    end: "DateIntervalGraphQLField" = DateIntervalGraphQLField("end")
    "End date, local to the observation site, of the interval (exclusive)."

    def fields(self, *subfields: DateIntervalGraphQLField) -> "DateIntervalFields":
        """Subfields should come from the DateIntervalFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DateIntervalFields":
        self._alias = alias
        return self


class DaytimeCalibrationFields(GraphQLField):
    """Daytime calibration mode: a staff-created calibration with no target, ITC,
    guide star or acquisition.  The instrument is the only parameter.  Every step
    of its sequence must be a DAY_CAL with guiding disabled."""

    mode: "DaytimeCalibrationGraphQLField" = DaytimeCalibrationGraphQLField("mode")
    instrument: "DaytimeCalibrationGraphQLField" = DaytimeCalibrationGraphQLField(
        "instrument"
    )
    "Instrument of the calibration."

    @classmethod
    def calibration_sets(cls) -> "CalibrationSetFields":
        """Ordered calibration sets that generate the sequence.  Empty until staff add
        rows (or enter the sequence by hand)."""
        return CalibrationSetFields("calibrationSets")

    @classmethod
    def ghost(cls) -> "DaytimeCalibrationGhostFields":
        """GHOST settings, null for any other instrument."""
        return DaytimeCalibrationGhostFields("ghost")

    @classmethod
    def gnirs(cls) -> "DaytimeCalibrationGnirsFields":
        """GNIRS settings, null for any other instrument."""
        return DaytimeCalibrationGnirsFields("gnirs")

    def fields(
        self,
        *subfields: Union[
            DaytimeCalibrationGraphQLField,
            "CalibrationSetFields",
            "DaytimeCalibrationGhostFields",
            "DaytimeCalibrationGnirsFields",
        ],
    ) -> "DaytimeCalibrationFields":
        """Subfields should come from the DaytimeCalibrationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DaytimeCalibrationFields":
        self._alias = alias
        return self


class DaytimeCalibrationGhostFields(GraphQLField):
    """GHOST settings of a daytime calibration, shared by all its calibration sets."""

    resolution_mode: "DaytimeCalibrationGhostGraphQLField" = (
        DaytimeCalibrationGhostGraphQLField("resolutionMode")
    )
    "Resolution mode of the sequence.  It also selects the Smart GCAL rows."

    def fields(
        self, *subfields: DaytimeCalibrationGhostGraphQLField
    ) -> "DaytimeCalibrationGhostFields":
        """Subfields should come from the DaytimeCalibrationGhostFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DaytimeCalibrationGhostFields":
        self._alias = alias
        return self


class DaytimeCalibrationGnirsFields(GraphQLField):
    """GNIRS settings of a daytime calibration, shared by all its calibration sets."""

    well_depth: "DaytimeCalibrationGnirsGraphQLField" = (
        DaytimeCalibrationGnirsGraphQLField("wellDepth")
    )
    "Well depth of the sequence.  It also selects the Smart GCAL rows."

    def fields(
        self, *subfields: DaytimeCalibrationGnirsGraphQLField
    ) -> "DaytimeCalibrationGnirsFields":
        """Subfields should come from the DaytimeCalibrationGnirsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DaytimeCalibrationGnirsFields":
        self._alias = alias
        return self


class DeclinationFields(GraphQLField):
    dms: "DeclinationGraphQLField" = DeclinationGraphQLField("dms")
    "Declination in DD:MM:SS.SS format"
    degrees: "DeclinationGraphQLField" = DeclinationGraphQLField("degrees")
    "Declination in signed degrees"
    microarcseconds: "DeclinationGraphQLField" = DeclinationGraphQLField(
        "microarcseconds"
    )
    "Declination in signed µas"

    def fields(self, *subfields: DeclinationGraphQLField) -> "DeclinationFields":
        """Subfields should come from the DeclinationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DeclinationFields":
        self._alias = alias
        return self


class DeclinationArcFields(GraphQLField):
    type_: "DeclinationArcGraphQLField" = DeclinationArcGraphQLField("type")

    @classmethod
    def start(cls) -> "DeclinationFields":
        return DeclinationFields("start")

    @classmethod
    def end(cls) -> "DeclinationFields":
        return DeclinationFields("end")

    def fields(
        self, *subfields: Union[DeclinationArcGraphQLField, "DeclinationFields"]
    ) -> "DeclinationArcFields":
        """Subfields should come from the DeclinationArcFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DeclinationArcFields":
        self._alias = alias
        return self


class DeclineTooTriggerResultFields(GraphQLField):
    @classmethod
    def too_trigger(cls) -> "TooTriggerFields":
        """The declined trigger."""
        return TooTriggerFields("tooTrigger")

    def fields(
        self, *subfields: Union[DeclineTooTriggerResultGraphQLField, "TooTriggerFields"]
    ) -> "DeclineTooTriggerResultFields":
        """Subfields should come from the DeclineTooTriggerResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DeclineTooTriggerResultFields":
        self._alias = alias
        return self


class DeleteProgramUserResultFields(GraphQLField):
    """The result of deleting a program user."""

    result: "DeleteProgramUserResultGraphQLField" = DeleteProgramUserResultGraphQLField(
        "result"
    )
    "`true` if a program user was deleted, `false` otherwise."

    def fields(
        self, *subfields: DeleteProgramUserResultGraphQLField
    ) -> "DeleteProgramUserResultFields":
        """Subfields should come from the DeleteProgramUserResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DeleteProgramUserResultFields":
        self._alias = alias
        return self


class DeleteProposalResultFields(GraphQLField):
    """The result of deleting a proposal."""

    result: "DeleteProposalResultGraphQLField" = DeleteProposalResultGraphQLField(
        "result"
    )
    "`true` if a proposal was deleted, `false` otherwise."

    def fields(
        self, *subfields: DeleteProposalResultGraphQLField
    ) -> "DeleteProposalResultFields":
        """Subfields should come from the DeleteProposalResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DeleteProposalResultFields":
        self._alias = alias
        return self


class DeleteSequenceResultFields(GraphQLField):
    """The result of deleting a materialized sequence."""

    @classmethod
    def observation(cls) -> "ObservationFields":
        """The observation whose sequence was deleted."""
        return ObservationFields("observation")

    def fields(
        self, *subfields: Union[DeleteSequenceResultGraphQLField, "ObservationFields"]
    ) -> "DeleteSequenceResultFields":
        """Subfields should come from the DeleteSequenceResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DeleteSequenceResultFields":
        self._alias = alias
        return self


class DeleteTacFeedbackResultFields(GraphQLField):
    """The result of deleting TAC feedback."""

    result: "DeleteTacFeedbackResultGraphQLField" = DeleteTacFeedbackResultGraphQLField(
        "result"
    )
    "`true` if TAC feedback was deleted, `false` otherwise."

    def fields(
        self, *subfields: DeleteTacFeedbackResultGraphQLField
    ) -> "DeleteTacFeedbackResultFields":
        """Subfields should come from the DeleteTacFeedbackResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DeleteTacFeedbackResultFields":
        self._alias = alias
        return self


class DemoScienceFields(GraphQLField):
    """Proposal properties for Demo Science CallForProposals."""

    science_subtype: "DemoScienceGraphQLField" = DemoScienceGraphQLField(
        "scienceSubtype"
    )
    "The science type of this Call for Proposals."
    min_percent_time: "DemoScienceGraphQLField" = DemoScienceGraphQLField(
        "minPercentTime"
    )
    "Minimum percentage of observing time required to consider this proposal\nsuccessful."

    def fields(self, *subfields: DemoScienceGraphQLField) -> "DemoScienceFields":
        """Subfields should come from the DemoScienceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DemoScienceFields":
        self._alias = alias
        return self


class DetectorEstimateFields(GraphQLField):
    """Time estimate for a single detector.  Some instruments will employ multiple
    detectors per step."""

    name: "DetectorEstimateGraphQLField" = DetectorEstimateGraphQLField("name")
    "Indicates which detector is estimated here"
    description: "DetectorEstimateGraphQLField" = DetectorEstimateGraphQLField(
        "description"
    )
    "Detector description"

    @classmethod
    def dataset(cls) -> "DatasetEstimateFields":
        """Time estimate for a single dataset produced by this detector"""
        return DatasetEstimateFields("dataset")

    count: "DetectorEstimateGraphQLField" = DetectorEstimateGraphQLField("count")
    "Count of datasets to be produced by the detector"

    @classmethod
    def estimate(cls) -> "TimeSpanFields":
        """Total time estimate for the detector, which is the sum of the individual
        dataset estimate multiplied by the count."""
        return TimeSpanFields("estimate")

    def fields(
        self,
        *subfields: Union[
            DetectorEstimateGraphQLField, "DatasetEstimateFields", "TimeSpanFields"
        ],
    ) -> "DetectorEstimateFields":
        """Subfields should come from the DetectorEstimateFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DetectorEstimateFields":
        self._alias = alias
        return self


class DirectorsTimeFields(GraphQLField):
    """Proposal properties for Director's Time CallForProposals."""

    science_subtype: "DirectorsTimeGraphQLField" = DirectorsTimeGraphQLField(
        "scienceSubtype"
    )
    "The science type of this Call for Proposals."
    min_percent_time: "DirectorsTimeGraphQLField" = DirectorsTimeGraphQLField(
        "minPercentTime"
    )
    "Minimum percentage of observing time required to consider this proposal\nsuccessful."

    def fields(self, *subfields: DirectorsTimeGraphQLField) -> "DirectorsTimeFields":
        """Subfields should come from the DirectorsTimeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "DirectorsTimeFields":
        self._alias = alias
        return self


class ElevationRangeFields(GraphQLField):
    """Either air mass range or elevation range"""

    @classmethod
    def air_mass(cls) -> "AirMassRangeFields":
        """AirMass range if elevation range is an Airmass range"""
        return AirMassRangeFields("airMass")

    @classmethod
    def hour_angle(cls) -> "HourAngleRangeFields":
        """Hour angle range if elevation range is an Hour angle range"""
        return HourAngleRangeFields("hourAngle")

    def fields(
        self,
        *subfields: Union[
            ElevationRangeGraphQLField, "AirMassRangeFields", "HourAngleRangeFields"
        ],
    ) -> "ElevationRangeFields":
        """Subfields should come from the ElevationRangeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ElevationRangeFields":
        self._alias = alias
        return self


class EmailFields(GraphQLField):
    sender_email: "EmailGraphQLField" = EmailGraphQLField("senderEmail")
    "Sender email address"
    recipient_email: "EmailGraphQLField" = EmailGraphQLField("recipientEmail")
    "Recipient email address"
    reply_to_email: "EmailGraphQLField" = EmailGraphQLField("replyToEmail")
    "Address that replies should go to, if different from the sender"
    subject: "EmailGraphQLField" = EmailGraphQLField("subject")
    "Email subject"
    text_message: "EmailGraphQLField" = EmailGraphQLField("textMessage")
    "Text format message"
    html_message: "EmailGraphQLField" = EmailGraphQLField("htmlMessage")
    "Html format message"
    original_time: "EmailGraphQLField" = EmailGraphQLField("originalTime")
    "Original time of the email sending attempt"
    status: "EmailGraphQLField" = EmailGraphQLField("status")
    "The status of the email"
    status_time: "EmailGraphQLField" = EmailGraphQLField("statusTime")
    "The time of the last status update"

    def fields(self, *subfields: EmailGraphQLField) -> "EmailFields":
        """Subfields should come from the EmailFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "EmailFields":
        self._alias = alias
        return self


class EmissionLineIntegratedFields(GraphQLField):
    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        return WavelengthFields("wavelength")

    line_width: "EmissionLineIntegratedGraphQLField" = (
        EmissionLineIntegratedGraphQLField("lineWidth")
    )
    "km/s"

    @classmethod
    def line_flux(cls) -> "LineFluxIntegratedFields":
        return LineFluxIntegratedFields("lineFlux")

    def fields(
        self,
        *subfields: Union[
            EmissionLineIntegratedGraphQLField,
            "LineFluxIntegratedFields",
            "WavelengthFields",
        ],
    ) -> "EmissionLineIntegratedFields":
        """Subfields should come from the EmissionLineIntegratedFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "EmissionLineIntegratedFields":
        self._alias = alias
        return self


class EmissionLineSurfaceFields(GraphQLField):
    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        return WavelengthFields("wavelength")

    line_width: "EmissionLineSurfaceGraphQLField" = EmissionLineSurfaceGraphQLField(
        "lineWidth"
    )
    "km/s"

    @classmethod
    def line_flux(cls) -> "LineFluxSurfaceFields":
        return LineFluxSurfaceFields("lineFlux")

    def fields(
        self,
        *subfields: Union[
            EmissionLineSurfaceGraphQLField, "LineFluxSurfaceFields", "WavelengthFields"
        ],
    ) -> "EmissionLineSurfaceFields":
        """Subfields should come from the EmissionLineSurfaceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "EmissionLineSurfaceFields":
        self._alias = alias
        return self


class EmissionLinesIntegratedFields(GraphQLField):
    @classmethod
    def lines(cls) -> "EmissionLineIntegratedFields":
        return EmissionLineIntegratedFields("lines")

    @classmethod
    def flux_density_continuum(cls) -> "FluxDensityContinuumIntegratedFields":
        return FluxDensityContinuumIntegratedFields("fluxDensityContinuum")

    def fields(
        self,
        *subfields: Union[
            EmissionLinesIntegratedGraphQLField,
            "EmissionLineIntegratedFields",
            "FluxDensityContinuumIntegratedFields",
        ],
    ) -> "EmissionLinesIntegratedFields":
        """Subfields should come from the EmissionLinesIntegratedFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "EmissionLinesIntegratedFields":
        self._alias = alias
        return self


class EmissionLinesSurfaceFields(GraphQLField):
    @classmethod
    def lines(cls) -> "EmissionLineSurfaceFields":
        return EmissionLineSurfaceFields("lines")

    @classmethod
    def flux_density_continuum(cls) -> "FluxDensityContinuumSurfaceFields":
        return FluxDensityContinuumSurfaceFields("fluxDensityContinuum")

    def fields(
        self,
        *subfields: Union[
            EmissionLinesSurfaceGraphQLField,
            "EmissionLineSurfaceFields",
            "FluxDensityContinuumSurfaceFields",
        ],
    ) -> "EmissionLinesSurfaceFields":
        """Subfields should come from the EmissionLinesSurfaceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "EmissionLinesSurfaceFields":
        self._alias = alias
        return self


class EngineeringProgramReferenceFields(GraphQLField):
    label: "EngineeringProgramReferenceGraphQLField" = (
        EngineeringProgramReferenceGraphQLField("label")
    )
    type_: "EngineeringProgramReferenceGraphQLField" = (
        EngineeringProgramReferenceGraphQLField("type")
    )
    instrument: "EngineeringProgramReferenceGraphQLField" = (
        EngineeringProgramReferenceGraphQLField("instrument")
    )
    semester: "EngineeringProgramReferenceGraphQLField" = (
        EngineeringProgramReferenceGraphQLField("semester")
    )
    semester_index: "EngineeringProgramReferenceGraphQLField" = (
        EngineeringProgramReferenceGraphQLField("semesterIndex")
    )

    def fields(
        self, *subfields: EngineeringProgramReferenceGraphQLField
    ) -> "EngineeringProgramReferenceFields":
        """Subfields should come from the EngineeringProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "EngineeringProgramReferenceFields":
        self._alias = alias
        return self


class EnumeratedTelescopeConfigGeneratorFields(GraphQLField):
    """In the `ENUMERATED` option offsets are explicitly specified instead of calculated."""

    @classmethod
    def values(cls) -> "TelescopeConfigFields":
        return TelescopeConfigFields("values")

    def fields(
        self,
        *subfields: Union[
            EnumeratedTelescopeConfigGeneratorGraphQLField, "TelescopeConfigFields"
        ],
    ) -> "EnumeratedTelescopeConfigGeneratorFields":
        """Subfields should come from the EnumeratedTelescopeConfigGeneratorFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "EnumeratedTelescopeConfigGeneratorFields":
        self._alias = alias
        return self


class ExampleProgramReferenceFields(GraphQLField):
    label: "ExampleProgramReferenceGraphQLField" = ExampleProgramReferenceGraphQLField(
        "label"
    )
    type_: "ExampleProgramReferenceGraphQLField" = ExampleProgramReferenceGraphQLField(
        "type"
    )
    instrument: "ExampleProgramReferenceGraphQLField" = (
        ExampleProgramReferenceGraphQLField("instrument")
    )

    def fields(
        self, *subfields: ExampleProgramReferenceGraphQLField
    ) -> "ExampleProgramReferenceFields":
        """Subfields should come from the ExampleProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExampleProgramReferenceFields":
        self._alias = alias
        return self


class ExchangeFields(GraphQLField):
    mode: "ExchangeGraphQLField" = ExchangeGraphQLField("mode")
    keck_instrument: "ExchangeGraphQLField" = ExchangeGraphQLField("keckInstrument")
    "Keck instrument, present when mode is EXCHANGE_KECK."
    subaru_instrument: "ExchangeGraphQLField" = ExchangeGraphQLField("subaruInstrument")
    "Subaru instrument, present when mode is EXCHANGE_SUBARU."

    @classmethod
    def total_request_time(cls) -> "TimeSpanFields":
        """Total requested observing time."""
        return TimeSpanFields("totalRequestTime")

    def fields(
        self, *subfields: Union[ExchangeGraphQLField, "TimeSpanFields"]
    ) -> "ExchangeFields":
        """Subfields should come from the ExchangeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExchangeFields":
        self._alias = alias
        return self


class ExecutedStepsFields(GraphQLField):
    """Steps that have been executed, by outcome.  A step counts once it has
    finished, however it finished."""

    successful: "ExecutedStepsGraphQLField" = ExecutedStepsGraphQLField("successful")
    "Steps that completed or were stopped, and none of whose datasets has been\nmarked USABLE or FAIL (datasets not yet assessed count as passing)."
    unsuccessful: "ExecutedStepsGraphQLField" = ExecutedStepsGraphQLField(
        "unsuccessful"
    )
    "Steps that were aborted or abandoned, or that have a dataset marked USABLE or\nFAIL."
    total: "ExecutedStepsGraphQLField" = ExecutedStepsGraphQLField("total")
    "All executed steps: `successful` plus `unsuccessful`."

    def fields(self, *subfields: ExecutedStepsGraphQLField) -> "ExecutedStepsFields":
        """Subfields should come from the ExecutedStepsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExecutedStepsFields":
        self._alias = alias
        return self


class ExecutionFields(GraphQLField):
    @classmethod
    def digest(cls) -> "CalculatedExecutionDigestFields":
        """Calculations dependent on the sequence, such as planned time and offsets.
        If a sequence cannot be generated for this observation, `null` is returned
        along with warning messages."""
        return CalculatedExecutionDigestFields("digest")

    @classmethod
    def executed_steps(cls) -> "CalculatedExecutedStepsFields":
        """The science sequence's steps of type SCIENCE that have been executed, by
        outcome.  Calculated along with the `digest`, so that the executed count goes
        with the remaining count in `digest.value.science.steps.science`: progress
        through the sequence is `total` executed out of `total` plus remaining.
        Acquisition steps and calibration steps (such as flats and arcs) are not
        counted.  Observations without a sequence (for example visitor instrument
        observations) have no executed steps.  Null, like `digest`, only if the
        background calculation has no entry for the observation."""
        return CalculatedExecutedStepsFields("executedSteps")

    execution_state: "ExecutionGraphQLField" = ExecutionGraphQLField("executionState")
    "Determines the execution state as a whole of this observation."

    @classmethod
    def atom_records(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "AtomRecordSelectResultFields":
        """Executed (or at least partially executed) atom records, across all visits,
        ordered by execution order of the first contained step."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "PosInt", "value": offset},
            "OFFSET_AT": {"type": "PosInt", "value": offset_at},
            "OFFSET_AFTER": {"type": "PosInt", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return AtomRecordSelectResultFields("atomRecords", arguments=cleared_arguments)

    @classmethod
    def datasets(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "DatasetSelectResultFields":
        """Datasets associated with the observation, across all visits."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "DatasetId", "value": offset},
            "OFFSET_AT": {"type": "DatasetId", "value": offset_at},
            "OFFSET_AFTER": {"type": "DatasetId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return DatasetSelectResultFields("datasets", arguments=cleared_arguments)

    @classmethod
    def events(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "ExecutionEventSelectResultFields":
        """Events associated with the observation, across all visits."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "ExecutionEventId", "value": offset},
            "OFFSET_AT": {"type": "ExecutionEventId", "value": offset_at},
            "OFFSET_AFTER": {"type": "ExecutionEventId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return ExecutionEventSelectResultFields("events", arguments=cleared_arguments)

    @classmethod
    def visits(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "VisitSelectResultFields":
        """Visits associated with the observation."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "VisitId", "value": offset},
            "OFFSET_AT": {"type": "VisitId", "value": offset_at},
            "OFFSET_AFTER": {"type": "VisitId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return VisitSelectResultFields("visits", arguments=cleared_arguments)

    @classmethod
    def original_estimate(cls) -> "ObservationTimeEstimateFields":
        """The observation time estimate as it stood when the first 'observe' visit was
        recorded, at which point the execution sequence was fixed and execution
        began.  This is null until the first observe visit is recorded, and never
        changes thereafter."""
        return ObservationTimeEstimateFields("originalEstimate")

    @classmethod
    def time_charge(cls) -> "CategorizedTimeFields":
        """Time accounting calculation for this observation."""
        return CategorizedTimeFields("timeCharge")

    @classmethod
    def timestamps(cls) -> "ExecutionTimestampsFields":
        """When execution events were recorded for this observation, and when it completed."""
        return ExecutionTimestampsFields("timestamps")

    science_sequence_is_materialized: "ExecutionGraphQLField" = ExecutionGraphQLField(
        "scienceSequenceIsMaterialized"
    )
    "Whether the science sequence has been materialized.\nThis will happen when the sequence is executed or if it is manually edited."
    acquisition_sequence_is_materialized: "ExecutionGraphQLField" = (
        ExecutionGraphQLField("acquisitionSequenceIsMaterialized")
    )
    "Whether the acquisition sequence has been materialized.\nThis will happen when the sequence is executed or if it is manually edited."
    science_sequence_is_customized: "ExecutionGraphQLField" = ExecutionGraphQLField(
        "scienceSequenceIsCustomized"
    )
    "Whether the science sequence has been customized via `replace*Sequence`\n(regardless of whether the replacement differs from what would have been\ngenerated).  Cleared by `deleteSequence`."
    acquisition_sequence_is_customized: "ExecutionGraphQLField" = ExecutionGraphQLField(
        "acquisitionSequenceIsCustomized"
    )
    "Whether the acquisition sequence has been customized via `replace*Sequence`\n(regardless of whether the replacement differs from what would have been\ngenerated).  Cleared by `deleteSequence` or by `resetAcquisition` with\n`regenerate` set."

    def fields(
        self,
        *subfields: Union[
            ExecutionGraphQLField,
            "AtomRecordSelectResultFields",
            "CalculatedExecutedStepsFields",
            "CalculatedExecutionDigestFields",
            "CategorizedTimeFields",
            "DatasetSelectResultFields",
            "ExecutionEventSelectResultFields",
            "ExecutionTimestampsFields",
            "ObservationTimeEstimateFields",
            "VisitSelectResultFields",
        ],
    ) -> "ExecutionFields":
        """Subfields should come from the ExecutionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExecutionFields":
        self._alias = alias
        return self


class ExecutionConfigFields(GraphQLField):
    """Execution configuration.  All but one of the instruments will be `null`."""

    instrument: "ExecutionConfigGraphQLField" = ExecutionConfigGraphQLField(
        "instrument"
    )
    "Instrument type.  This will indicate which of the instrument-specific fields\nis defined.  Null for exchange observations, which have no Gemini instrument."

    @classmethod
    def flamingos_2(cls) -> "Flamingos2ExecutionConfigFields":
        """Flamingos 2 execution config.  This will be null unless the `instrument` is
        `FLAMINGOS2`."""
        return Flamingos2ExecutionConfigFields("flamingos2")

    @classmethod
    def ghost(cls) -> "GhostExecutionConfigFields":
        """GHOST execution config.  This will be null unless the `instrument` is `GHOST`."""
        return GhostExecutionConfigFields("ghost")

    @classmethod
    def gmos_north(cls) -> "GmosNorthExecutionConfigFields":
        """GMOS North execution config.  This will be null unless the `instrument` is
        `GMOS_NORTH`."""
        return GmosNorthExecutionConfigFields("gmosNorth")

    @classmethod
    def gmos_south(cls) -> "GmosSouthExecutionConfigFields":
        """GMOS South execution config.  This will be null unless the `instrument` is
        `GMOS_SOUTH`."""
        return GmosSouthExecutionConfigFields("gmosSouth")

    @classmethod
    def gnirs(cls) -> "GnirsExecutionConfigFields":
        """GNIRS execution config.  This will be null unless the `instrument` is
        `GNIRS`."""
        return GnirsExecutionConfigFields("gnirs")

    @classmethod
    def igrins_2(cls) -> "Igrins2ExecutionConfigFields":
        """IGRINS-2 execution config.  This will be null unless the `instrument` is
        `IGRINS2`."""
        return Igrins2ExecutionConfigFields("igrins2")

    @classmethod
    def scorpio(cls) -> "ScorpioExecutionConfigFields":
        """SCORPIO execution config.  This will be null unless the `instrument` is
        `SCORPIO`."""
        return ScorpioExecutionConfigFields("scorpio")

    def fields(
        self,
        *subfields: Union[
            ExecutionConfigGraphQLField,
            "Flamingos2ExecutionConfigFields",
            "GhostExecutionConfigFields",
            "GmosNorthExecutionConfigFields",
            "GmosSouthExecutionConfigFields",
            "GnirsExecutionConfigFields",
            "Igrins2ExecutionConfigFields",
            "ScorpioExecutionConfigFields",
        ],
    ) -> "ExecutionConfigFields":
        """Subfields should come from the ExecutionConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExecutionConfigFields":
        self._alias = alias
        return self


class ExecutionDigestFields(GraphQLField):
    """Summarizes the execution setup time and sequences."""

    @classmethod
    def estimate(cls) -> "ObservationTimeEstimateFields":
        """Time estimate for executing the observation."""
        return ObservationTimeEstimateFields("estimate")

    @classmethod
    def setup(cls) -> "SetupTimeFields":
        """Setup time calculations."""
        return SetupTimeFields("setup")

    setup_count: "ExecutionDigestGraphQLField" = ExecutionDigestGraphQLField(
        "setupCount"
    )
    "Estimated number of setups required to complete this observation."

    @classmethod
    def acquisition(cls) -> "SequenceDigestFields":
        """Acquisition sequence summary."""
        return SequenceDigestFields("acquisition")

    @classmethod
    def science(cls) -> "SequenceDigestFields":
        """Science sequence summary."""
        return SequenceDigestFields("science")

    @classmethod
    def full_time_estimate(cls) -> "CategorizedTimeFields":
        """Full time estimate: science time plus setup time for every setup and reacquisition."""
        return CategorizedTimeFields("fullTimeEstimate")

    def fields(
        self,
        *subfields: Union[
            ExecutionDigestGraphQLField,
            "CategorizedTimeFields",
            "ObservationTimeEstimateFields",
            "SequenceDigestFields",
            "SetupTimeFields",
        ],
    ) -> "ExecutionDigestFields":
        """Subfields should come from the ExecutionDigestFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExecutionDigestFields":
        self._alias = alias
        return self


class ExecutionEventInterface(GraphQLField):
    """Execution event (sequence, step, or dataset events)"""

    id: "ExecutionEventGraphQLField" = ExecutionEventGraphQLField("id")
    "Event id."

    @classmethod
    def visit(cls) -> "VisitFields":
        """Visit associated with the event."""
        return VisitFields("visit")

    @classmethod
    def observation(cls) -> "ObservationFields":
        """Observation whose execution produced this event."""
        return ObservationFields("observation")

    recorded_time: "ExecutionEventGraphQLField" = ExecutionEventGraphQLField(
        "recordedTime"
    )
    "Time at which this event was recorded in the database."
    received: "ExecutionEventGraphQLField" = ExecutionEventGraphQLField("received")
    "Deprecated alias for `recordedTime`."
    client_time: "ExecutionEventGraphQLField" = ExecutionEventGraphQLField("clientTime")
    "Client-supplied event time, if provided."
    effective_time: "ExecutionEventGraphQLField" = ExecutionEventGraphQLField(
        "effectiveTime"
    )
    "Time we associate with this event.  This is the client-supplied event time when\none was provided, otherwise the time the event was recorded (see `recordedTime`)."
    event_type: "ExecutionEventGraphQLField" = ExecutionEventGraphQLField("eventType")
    "Event type."
    idempotency_key: "ExecutionEventGraphQLField" = ExecutionEventGraphQLField(
        "idempotencyKey"
    )
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."

    def fields(
        self,
        *subfields: Union[
            ExecutionEventGraphQLField, "ObservationFields", "VisitFields"
        ],
    ) -> "ExecutionEventInterface":
        """Subfields should come from the ExecutionEventInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExecutionEventInterface":
        self._alias = alias
        return self

    def on(self, type_name: str, *subfields: GraphQLField) -> "ExecutionEventInterface":
        self._inline_fragments[type_name] = subfields
        return self


class ExecutionEventSelectResultFields(GraphQLField):
    """The matching ExecutionEvent results, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "ExecutionEventInterface":
        """Matching ExecutionEvents up to the return size limit of 1000"""
        return ExecutionEventInterface("matches")

    has_more: "ExecutionEventSelectResultGraphQLField" = (
        ExecutionEventSelectResultGraphQLField("hasMore")
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self,
        *subfields: Union[
            ExecutionEventSelectResultGraphQLField, "ExecutionEventInterface"
        ],
    ) -> "ExecutionEventSelectResultFields":
        """Subfields should come from the ExecutionEventSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExecutionEventSelectResultFields":
        self._alias = alias
        return self


class ExecutionTimestampsFields(GraphQLField):
    """Execution event times for an observation, across all of its visits, derived
    from the events available in `Execution.events`.  Every event counts, slews
    included.  All fields are null until the first event is recorded."""

    first_event_time: "ExecutionTimestampsGraphQLField" = (
        ExecutionTimestampsGraphQLField("firstEventTime")
    )
    "Time of the observation's earliest execution event, across all of its\nvisits (ordinarily in the first visit).  The earliest and latest events\ngenerally fall in different visits, so `lastEventTime - firstEventTime` is not\nthe execution time."
    start_time: "ExecutionTimestampsGraphQLField" = ExecutionTimestampsGraphQLField(
        "startTime"
    )
    "Time of the observation's first execution event other than a slew, which is\nwhen its execution started.  This is null until such an event is recorded,\neven if the telescope has slewed to the target."
    last_event_time: "ExecutionTimestampsGraphQLField" = (
        ExecutionTimestampsGraphQLField("lastEventTime")
    )
    "Time of the observation's latest execution event, across all of its visits\n(ordinarily in the most recent visit).  The earliest and latest events\ngenerally fall in different visits, so `lastEventTime - firstEventTime` is not\nthe execution time."
    completion_time: "ExecutionTimestampsGraphQLField" = (
        ExecutionTimestampsGraphQLField("completionTime")
    )
    "Time of the observation's last execution event, once its execution state is\n`COMPLETED` or `DECLARED_COMPLETE`, and null otherwise.  Declaring an\nobservation complete does not itself set the time, so a declared-complete\nobservation without any events has no completion time.  The value follows\nany events recorded after completion."

    def fields(
        self, *subfields: ExecutionTimestampsGraphQLField
    ) -> "ExecutionTimestampsFields":
        """Subfields should come from the ExecutionTimestampsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExecutionTimestampsFields":
        self._alias = alias
        return self


class ExposureTimeModeFields(GraphQLField):
    """Exposure time mode, either signal to noise or fixed"""

    @classmethod
    def signal_to_noise(cls) -> "SignalToNoiseExposureTimeModeFields":
        """Signal to noise exposure time mode data, if applicable."""
        return SignalToNoiseExposureTimeModeFields("signalToNoise")

    @classmethod
    def time_and_count(cls) -> "TimeAndCountExposureTimeModeFields":
        """Time and Count mode data, if applicable."""
        return TimeAndCountExposureTimeModeFields("timeAndCount")

    def fields(
        self,
        *subfields: Union[
            ExposureTimeModeGraphQLField,
            "SignalToNoiseExposureTimeModeFields",
            "TimeAndCountExposureTimeModeFields",
        ],
    ) -> "ExposureTimeModeFields":
        """Subfields should come from the ExposureTimeModeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ExposureTimeModeFields":
        self._alias = alias
        return self


class FastTurnaroundFields(GraphQLField):
    """Proposal properties for Fast Turnaround CallForProposals."""

    science_subtype: "FastTurnaroundGraphQLField" = FastTurnaroundGraphQLField(
        "scienceSubtype"
    )
    "The science type of this Call for Proposals."
    min_percent_time: "FastTurnaroundGraphQLField" = FastTurnaroundGraphQLField(
        "minPercentTime"
    )
    "Minimum percentage of observing time required to consider this proposal\nsuccessful."

    @classmethod
    def reviewer(cls) -> "ProgramUserFields":
        """Program User that will be selected as a reviewer for this program"""
        return ProgramUserFields("reviewer")

    @classmethod
    def mentor(cls) -> "ProgramUserFields":
        """Program User that will be selected as a mentor for this program.
        Required when the reviewer does not have PhD educational status."""
        return ProgramUserFields("mentor")

    def fields(
        self, *subfields: Union[FastTurnaroundGraphQLField, "ProgramUserFields"]
    ) -> "FastTurnaroundFields":
        """Subfields should come from the FastTurnaroundFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "FastTurnaroundFields":
        self._alias = alias
        return self


class FixedGridTelescopeConfigGeneratorFields(GraphQLField):
    """A fixed 2×2 or 3×3 grid of offsets spaced by `stepP` and `stepQ` around
    `center`.  The center, when the shape includes it, comes first, then the outer
    ring clockwise from the largest p and q corner.  If the integration time
    calculator prescribes more steps than grid positions the pattern repeats; if
    fewer, it is truncated."""

    shape: "FixedGridTelescopeConfigGeneratorGraphQLField" = (
        FixedGridTelescopeConfigGeneratorGraphQLField("shape")
    )

    @classmethod
    def step_p(cls) -> "AngleFields":
        return AngleFields("stepP")

    @classmethod
    def step_q(cls) -> "AngleFields":
        return AngleFields("stepQ")

    @classmethod
    def center(cls) -> "OffsetFields":
        return OffsetFields("center")

    def fields(
        self,
        *subfields: Union[
            FixedGridTelescopeConfigGeneratorGraphQLField, "AngleFields", "OffsetFields"
        ],
    ) -> "FixedGridTelescopeConfigGeneratorFields":
        """Subfields should come from the FixedGridTelescopeConfigGeneratorFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "FixedGridTelescopeConfigGeneratorFields":
        self._alias = alias
        return self


class Flamingos2AtomFields(GraphQLField):
    """Flamingos 2 atom, a collection of steps that should be executed in their entirety"""

    id: "Flamingos2AtomGraphQLField" = Flamingos2AtomGraphQLField("id")
    "Atom id"
    description: "Flamingos2AtomGraphQLField" = Flamingos2AtomGraphQLField(
        "description"
    )
    "Optional description of the atom."
    observe_class: "Flamingos2AtomGraphQLField" = Flamingos2AtomGraphQLField(
        "observeClass"
    )
    "Observe class for this atom as a whole (combined observe class for each of\nits steps)."

    @classmethod
    def steps(cls) -> "Flamingos2StepFields":
        """Individual steps that comprise the atom"""
        return Flamingos2StepFields("steps")

    def fields(
        self, *subfields: Union[Flamingos2AtomGraphQLField, "Flamingos2StepFields"]
    ) -> "Flamingos2AtomFields":
        """Subfields should come from the Flamingos2AtomFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2AtomFields":
        self._alias = alias
        return self


class Flamingos2CustomMaskFields(GraphQLField):
    """Flamingos 2 Custom Mask"""

    attachment_id: "Flamingos2CustomMaskGraphQLField" = (
        Flamingos2CustomMaskGraphQLField("attachmentId")
    )
    "The MOS mask attachment id, or null if the mask has not yet been defined."
    slit_width: "Flamingos2CustomMaskGraphQLField" = Flamingos2CustomMaskGraphQLField(
        "slitWidth"
    )
    "Custom Slit Width"

    def fields(
        self, *subfields: Flamingos2CustomMaskGraphQLField
    ) -> "Flamingos2CustomMaskFields":
        """Subfields should come from the Flamingos2CustomMaskFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2CustomMaskFields":
        self._alias = alias
        return self


class Flamingos2DynamicFields(GraphQLField):
    """Flamingos 2 dynamic step configuration"""

    @classmethod
    def exposure(cls) -> "TimeSpanFields":
        """Flamingos 2 exposure time"""
        return TimeSpanFields("exposure")

    disperser: "Flamingos2DynamicGraphQLField" = Flamingos2DynamicGraphQLField(
        "disperser"
    )
    "Flamingos 2 disperser, if any."
    filter_: "Flamingos2DynamicGraphQLField" = Flamingos2DynamicGraphQLField("filter")
    "Flamingos 2 filter."
    read_mode: "Flamingos2DynamicGraphQLField" = Flamingos2DynamicGraphQLField(
        "readMode"
    )
    "Flamingos 2 read mode."
    lyot_wheel: "Flamingos2DynamicGraphQLField" = Flamingos2DynamicGraphQLField(
        "lyotWheel"
    )
    "Flamingos 2 Lyot Wheel."

    @classmethod
    def fpu(cls) -> "Flamingos2FpuMaskFields":
        """Flamingos 2 FPU, if any."""
        return Flamingos2FpuMaskFields("fpu")

    decker: "Flamingos2DynamicGraphQLField" = Flamingos2DynamicGraphQLField("decker")
    "Flamingos 2 decker."
    readout_mode: "Flamingos2DynamicGraphQLField" = Flamingos2DynamicGraphQLField(
        "readoutMode"
    )
    "Flamingos 2 readout mode."
    reads: "Flamingos2DynamicGraphQLField" = Flamingos2DynamicGraphQLField("reads")
    "Flamingos 2 reads."
    window_cover: "Flamingos2DynamicGraphQLField" = Flamingos2DynamicGraphQLField(
        "windowCover"
    )
    "Flamingos 2 window cover. Null means automatic."

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """Central wavelength, which is taken from the filter wavelength."""
        return WavelengthFields("centralWavelength")

    def fields(
        self,
        *subfields: Union[
            Flamingos2DynamicGraphQLField,
            "Flamingos2FpuMaskFields",
            "TimeSpanFields",
            "WavelengthFields",
        ],
    ) -> "Flamingos2DynamicFields":
        """Subfields should come from the Flamingos2DynamicFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2DynamicFields":
        self._alias = alias
        return self


class Flamingos2ExecutionConfigFields(GraphQLField):
    """Flamingos 2 Execution Config"""

    @classmethod
    def static(cls) -> "Flamingos2StaticFields":
        """Flamingos 2 static configuration"""
        return Flamingos2StaticFields("static")

    @classmethod
    def acquisition(cls) -> "Flamingos2ExecutionSequenceFields":
        """Flamingos 2 acquisition execution sequence"""
        return Flamingos2ExecutionSequenceFields("acquisition")

    @classmethod
    def science(cls) -> "Flamingos2ExecutionSequenceFields":
        """Flamingos 2 science execution"""
        return Flamingos2ExecutionSequenceFields("science")

    def fields(
        self,
        *subfields: Union[
            Flamingos2ExecutionConfigGraphQLField,
            "Flamingos2ExecutionSequenceFields",
            "Flamingos2StaticFields",
        ],
    ) -> "Flamingos2ExecutionConfigFields":
        """Subfields should come from the Flamingos2ExecutionConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2ExecutionConfigFields":
        self._alias = alias
        return self


class Flamingos2ExecutionSequenceFields(GraphQLField):
    """Next atom to execute and potential future atoms."""

    @classmethod
    def next_atom(cls) -> "Flamingos2AtomFields":
        """Next atom to execute."""
        return Flamingos2AtomFields("nextAtom")

    @classmethod
    def possible_future(cls) -> "Flamingos2AtomFields":
        """(Prefix of the) remaining atoms to execute, if any."""
        return Flamingos2AtomFields("possibleFuture")

    has_more: "Flamingos2ExecutionSequenceGraphQLField" = (
        Flamingos2ExecutionSequenceGraphQLField("hasMore")
    )
    "Whether there are more anticipated atoms than those that appear in\n'possibleFuture'."

    def fields(
        self,
        *subfields: Union[
            Flamingos2ExecutionSequenceGraphQLField, "Flamingos2AtomFields"
        ],
    ) -> "Flamingos2ExecutionSequenceFields":
        """Subfields should come from the Flamingos2ExecutionSequenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2ExecutionSequenceFields":
        self._alias = alias
        return self


class Flamingos2FpuMaskFields(GraphQLField):
    """Flamingos 2 mask option, either builtin or custom mask"""

    @classmethod
    def custom_mask(cls) -> "Flamingos2CustomMaskFields":
        """The custom mask, if in use"""
        return Flamingos2CustomMaskFields("customMask")

    builtin: "Flamingos2FpuMaskGraphQLField" = Flamingos2FpuMaskGraphQLField("builtin")
    "Flamingos 2 builtin FPU, if in use"

    def fields(
        self,
        *subfields: Union[Flamingos2FpuMaskGraphQLField, "Flamingos2CustomMaskFields"],
    ) -> "Flamingos2FpuMaskFields":
        """Subfields should come from the Flamingos2FpuMaskFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2FpuMaskFields":
        self._alias = alias
        return self


class Flamingos2ImagingFields(GraphQLField):
    """Flamingos2 Imaging mode"""

    @classmethod
    def variant(cls) -> "ImagingVariantFields":
        """Details specific to the type of imaging being performed."""
        return ImagingVariantFields("variant")

    @classmethod
    def filters(cls) -> "Flamingos2ImagingFilterFields":
        """The filters (at least one is required) to be used for data collection."""
        return Flamingos2ImagingFilterFields("filters")

    @classmethod
    def initial_filters(cls) -> "Flamingos2ImagingFilterFields":
        """Filters as initially selected when creating the imaging mode."""
        return Flamingos2ImagingFilterFields("initialFilters")

    decker: "Flamingos2ImagingGraphQLField" = Flamingos2ImagingGraphQLField("decker")
    "The decker field is either explicitly specified in explicitDecker or else taken\nfrom defaultDecker."
    default_decker: "Flamingos2ImagingGraphQLField" = Flamingos2ImagingGraphQLField(
        "defaultDecker"
    )
    "Default decker."
    explicit_decker: "Flamingos2ImagingGraphQLField" = Flamingos2ImagingGraphQLField(
        "explicitDecker"
    )
    "Optional explicitly specified F2 Decker. If set it overrides the default."
    readout_mode: "Flamingos2ImagingGraphQLField" = Flamingos2ImagingGraphQLField(
        "readoutMode"
    )
    "The readoutMode field is either explicitly specified in explicitReadoutMode or\nelse taken from defaultReadoutMode."
    default_readout_mode: "Flamingos2ImagingGraphQLField" = (
        Flamingos2ImagingGraphQLField("defaultReadoutMode")
    )
    "Default readout mode."
    explicit_readout_mode: "Flamingos2ImagingGraphQLField" = (
        Flamingos2ImagingGraphQLField("explicitReadoutMode")
    )
    "Optional explicitly specified F2 Readout mode. If set it overrides the default."

    def fields(
        self,
        *subfields: Union[
            Flamingos2ImagingGraphQLField,
            "Flamingos2ImagingFilterFields",
            "ImagingVariantFields",
        ],
    ) -> "Flamingos2ImagingFields":
        """Subfields should come from the Flamingos2ImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2ImagingFields":
        self._alias = alias
        return self


class Flamingos2ImagingFilterFields(GraphQLField):
    """Imaging filters combine an actual filter with an exposure time mode."""

    filter_: "Flamingos2ImagingFilterGraphQLField" = (
        Flamingos2ImagingFilterGraphQLField("filter")
    )
    "The filter to use for this imaging configuration."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """Exposure time mode for this filter.
        If not specified, it is taken from the observation's requirements."""
        return ExposureTimeModeFields("exposureTimeMode")

    explicit_read_mode: "Flamingos2ImagingFilterGraphQLField" = (
        Flamingos2ImagingFilterGraphQLField("explicitReadMode")
    )
    "Explicitly specified read mode for this filter in time-and-count mode.  When\nnull (Auto), the Bright read mode is used in time-and-count mode.  Always null\nin signal-to-noise mode, where the ITC selects the read mode instead."
    explicit_reads: "Flamingos2ImagingFilterGraphQLField" = (
        Flamingos2ImagingFilterGraphQLField("explicitReads")
    )
    "Explicitly specified reads for this filter in time-and-count mode.  When null,\nthe reads follow the read mode.  Always null in signal-to-noise mode."

    def fields(
        self,
        *subfields: Union[
            Flamingos2ImagingFilterGraphQLField, "ExposureTimeModeFields"
        ],
    ) -> "Flamingos2ImagingFilterFields":
        """Subfields should come from the Flamingos2ImagingFilterFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2ImagingFilterFields":
        self._alias = alias
        return self


class Flamingos2LongSlitFields(GraphQLField):
    """Flamingos2 Long Slit mode"""

    disperser: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField(
        "disperser"
    )
    "Flamingos2 Disperser"
    filter_: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField("filter")
    "Flamingos2 Filter"
    fpu: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField("fpu")
    "Flamingos2 FPU"

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the science sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    explicit_read_mode: "Flamingos2LongSlitGraphQLField" = (
        Flamingos2LongSlitGraphQLField("explicitReadMode")
    )
    "Optional explicitly specified F2 ReadMode. If set it overrides the\ndefault."
    explicit_reads: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField(
        "explicitReads"
    )
    "Optional explicitly specified F2 Reads. If set it overrides the\ndefault."
    decker: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField("decker")
    "The decker field is either explicitly specified in explicitDecker or else taken\nfrom defaultDecker"
    default_decker: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField(
        "defaultDecker"
    )
    "Default decker, calculated based on the exposure time"
    explicit_decker: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField(
        "explicitDecker"
    )
    "Optional explicitly specified F2 Decker. If set it overrides the\ndefault."
    readout_mode: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField(
        "readoutMode"
    )
    "The readoutMode field is either explicitly specified in explicitReadoutMode or else taken\nfrom defaultReadoutMode"
    default_readout_mode: "Flamingos2LongSlitGraphQLField" = (
        Flamingos2LongSlitGraphQLField("defaultReadoutMode")
    )
    "Default readout mode, science"
    explicit_readout_mode: "Flamingos2LongSlitGraphQLField" = (
        Flamingos2LongSlitGraphQLField("explicitReadoutMode")
    )
    "Optional explicitly specified F2 Readout mode. If set it overrides the\ndefault."

    @classmethod
    def telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Effective telescope configs (explicit override coalesced with the default)."""
        return SlitTelescopeConfigsFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Default telescope configs. For a telluric derived from a MOS observation
        these are the MOS telluric offsets, so such a telluric normally has no
        explicit override."""
        return SlitTelescopeConfigsFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Optional explicitly specified telescope configs. If set they override the
        preset default."""
        return SlitTelescopeConfigsFields("explicitTelescopeConfigs")

    @classmethod
    def telluric_type(cls) -> "TelluricTypeFields":
        """Telluric type configuration for this observation."""
        return TelluricTypeFields("telluricType")

    @classmethod
    def acquisition(cls) -> "Flamingos2LongSlitAcquisitionFields":
        """Acquisition properties."""
        return Flamingos2LongSlitAcquisitionFields("acquisition")

    initial_disperser: "Flamingos2LongSlitGraphQLField" = (
        Flamingos2LongSlitGraphQLField("initialDisperser")
    )
    "The disperser as it was initially selected.  See the `disperser` field for the\ndisperser that will be used in the observation."
    initial_filter: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField(
        "initialFilter"
    )
    "The filter as it was initially selected (if any).  See the `filter` field\nfor the filter that will be used in the observation."
    initial_fpu: "Flamingos2LongSlitGraphQLField" = Flamingos2LongSlitGraphQLField(
        "initialFpu"
    )
    "The FPU as it was initially selected.  See the `fpu` field for the FPU that\nwill be used in the observation."

    def fields(
        self,
        *subfields: Union[
            Flamingos2LongSlitGraphQLField,
            "ExposureTimeModeFields",
            "Flamingos2LongSlitAcquisitionFields",
            "SlitTelescopeConfigsFields",
            "TelluricTypeFields",
        ],
    ) -> "Flamingos2LongSlitFields":
        """Subfields should come from the Flamingos2LongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2LongSlitFields":
        self._alias = alias
        return self


class Flamingos2LongSlitAcquisitionFields(GraphQLField):
    """Flamingos2 Long Slit acquisition settings."""

    filter_: "Flamingos2LongSlitAcquisitionGraphQLField" = (
        Flamingos2LongSlitAcquisitionGraphQLField("filter")
    )
    "The filter that will be used in the acquisition sequence.  This will be the\n`explicitFilter` if specified, but otherwise the `defaultFilter`."
    default_filter: "Flamingos2LongSlitAcquisitionGraphQLField" = (
        Flamingos2LongSlitAcquisitionGraphQLField("defaultFilter")
    )
    "The filter that will be used by default, if an explicit acquisition filter was\nnot specified.  The default is calculated as the acquisition filter closest in\nwavelength to the observation's science filter."
    explicit_filter: "Flamingos2LongSlitAcquisitionGraphQLField" = (
        Flamingos2LongSlitAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified filter to use in acquisition (if any)."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the acquisition sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    explicit_acquisition_type: "Flamingos2LongSlitAcquisitionGraphQLField" = (
        Flamingos2LongSlitAcquisitionGraphQLField("explicitAcquisitionType")
    )
    "An explicitly specified acquisition type (if any). When null, the ITC\nclassifies the target: BRIGHT when it reaches a signal-to-noise of 10 in a\ntotal exposure time of at most 2 seconds, FAINT otherwise."

    @classmethod
    def sky_offset(cls) -> "OffsetFields":
        """Where the sky frames of a FAINT acquisition are taken. Present exactly when
        `explicitAcquisitionType` is FAINT."""
        return OffsetFields("skyOffset")

    def fields(
        self,
        *subfields: Union[
            Flamingos2LongSlitAcquisitionGraphQLField,
            "ExposureTimeModeFields",
            "OffsetFields",
        ],
    ) -> "Flamingos2LongSlitAcquisitionFields":
        """Subfields should come from the Flamingos2LongSlitAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2LongSlitAcquisitionFields":
        self._alias = alias
        return self


class Flamingos2MosFields(GraphQLField):
    """Flamingos 2 MOS mode.

    This is Flamingos 2 long slit with the builtin FPU replaced by a custom mask.
    The acquisition images the field with the mask out of the beam before confirming
    the alignment through it."""

    disperser: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField("disperser")
    "Flamingos2 Disperser"
    filter_: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField("filter")
    "Flamingos2 Filter"

    @classmethod
    def custom_mask(cls) -> "Flamingos2CustomMaskFields":
        """The custom mask through which the observation is taken.  Its `attachmentId` is
        null until the mask has been designed."""
        return Flamingos2CustomMaskFields("customMask")

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the science sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    explicit_read_mode: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField(
        "explicitReadMode"
    )
    "Optional explicitly specified F2 ReadMode. If set it overrides the\ndefault."
    explicit_reads: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField(
        "explicitReads"
    )
    "Optional explicitly specified F2 Reads. If set it overrides the\ndefault."
    decker: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField("decker")
    "The decker field is either explicitly specified in explicitDecker or else taken\nfrom defaultDecker"
    default_decker: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField(
        "defaultDecker"
    )
    "Default decker, which for a custom mask is MOS."
    explicit_decker: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField(
        "explicitDecker"
    )
    "Optional explicitly specified F2 Decker. If set it overrides the\ndefault."
    readout_mode: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField("readoutMode")
    "The readoutMode field is either explicitly specified in explicitReadoutMode or else taken\nfrom defaultReadoutMode"
    default_readout_mode: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField(
        "defaultReadoutMode"
    )
    "Default readout mode, science"
    explicit_readout_mode: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField(
        "explicitReadoutMode"
    )
    "Optional explicitly specified F2 Readout mode. If set it overrides the\ndefault."

    @classmethod
    def telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Effective telescope configs (explicit override coalesced with the default)."""
        return SlitTelescopeConfigsFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Default telescope configs for the selected offset preset."""
        return SlitTelescopeConfigsFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Optional explicitly specified telescope configs. If set they override the
        preset default."""
        return SlitTelescopeConfigsFields("explicitTelescopeConfigs")

    @classmethod
    def telluric_type(cls) -> "TelluricTypeFields":
        """Telluric type configuration for this observation."""
        return TelluricTypeFields("telluricType")

    @classmethod
    def acquisition(cls) -> "Flamingos2MosAcquisitionFields":
        """Acquisition settings for the acquisition sequence."""
        return Flamingos2MosAcquisitionFields("acquisition")

    initial_disperser: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField(
        "initialDisperser"
    )
    "The disperser as it was initially selected.  See the `disperser` field for the\ndisperser that will be used in the observation."
    initial_filter: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField(
        "initialFilter"
    )
    "The filter as it was initially selected.  See the `filter` field for the filter\nthat will be used in the observation."
    initial_slit_width: "Flamingos2MosGraphQLField" = Flamingos2MosGraphQLField(
        "initialSlitWidth"
    )
    "The custom slit width as it was initially selected.  See the `customMask` field\nfor the mask that will be used in the observation."

    def fields(
        self,
        *subfields: Union[
            Flamingos2MosGraphQLField,
            "ExposureTimeModeFields",
            "Flamingos2CustomMaskFields",
            "Flamingos2MosAcquisitionFields",
            "SlitTelescopeConfigsFields",
            "TelluricTypeFields",
        ],
    ) -> "Flamingos2MosFields":
        """Subfields should come from the Flamingos2MosFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2MosFields":
        self._alias = alias
        return self


class Flamingos2MosAcquisitionFields(GraphQLField):
    """Flamingos2 MOS acquisition settings."""

    filter_: "Flamingos2MosAcquisitionGraphQLField" = (
        Flamingos2MosAcquisitionGraphQLField("filter")
    )
    "The filter that will be used in the acquisition sequence.  This will be the\n`explicitFilter` if specified, but otherwise the `defaultFilter`."
    default_filter: "Flamingos2MosAcquisitionGraphQLField" = (
        Flamingos2MosAcquisitionGraphQLField("defaultFilter")
    )
    "The filter that will be used by default, if an explicit acquisition filter was\nnot specified.  The default is calculated as the acquisition filter closest in\nwavelength to the observation's science filter."
    explicit_filter: "Flamingos2MosAcquisitionGraphQLField" = (
        Flamingos2MosAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified filter to use in acquisition (if any)."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The Time & Count exposure time mode used for the acquisition sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    explicit_acquisition_type: "Flamingos2MosAcquisitionGraphQLField" = (
        Flamingos2MosAcquisitionGraphQLField("explicitAcquisitionType")
    )
    "An explicitly specified acquisition type (if any). When null, the acquisition\nis FAINT: the brightness of the mask's acquisition stars is unknown."

    @classmethod
    def sky_offset(cls) -> "OffsetFields":
        """Where the sky frames of a FAINT acquisition are taken. Present exactly when
        `explicitAcquisitionType` is FAINT."""
        return OffsetFields("skyOffset")

    def fields(
        self,
        *subfields: Union[
            Flamingos2MosAcquisitionGraphQLField,
            "ExposureTimeModeFields",
            "OffsetFields",
        ],
    ) -> "Flamingos2MosAcquisitionFields":
        """Subfields should come from the Flamingos2MosAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2MosAcquisitionFields":
        self._alias = alias
        return self


class Flamingos2StaticFields(GraphQLField):
    """Unchanging (over the course of the sequence) configuration values"""

    mos_pre_imaging: "Flamingos2StaticGraphQLField" = Flamingos2StaticGraphQLField(
        "mosPreImaging"
    )
    "Is MOS Pre-Imaging Observation"
    use_electronic_offsetting: "Flamingos2StaticGraphQLField" = (
        Flamingos2StaticGraphQLField("useElectronicOffsetting")
    )
    "Whether to use electronic offsetting"

    def fields(
        self, *subfields: Flamingos2StaticGraphQLField
    ) -> "Flamingos2StaticFields":
        """Subfields should come from the Flamingos2StaticFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2StaticFields":
        self._alias = alias
        return self


class Flamingos2StepFields(GraphQLField):
    """Flmaingos 2 step with potential breakpoint"""

    @classmethod
    def instrument_config(cls) -> "Flamingos2DynamicFields":
        """Instrument configuration for this step"""
        return Flamingos2DynamicFields("instrumentConfig")

    id: "Flamingos2StepGraphQLField" = Flamingos2StepGraphQLField("id")
    "Step id"
    breakpoint: "Flamingos2StepGraphQLField" = Flamingos2StepGraphQLField("breakpoint")
    "Whether to pause before the execution of this step"

    @classmethod
    def step_config(cls) -> "StepConfigInterface":
        """The sequence step itself"""
        return StepConfigInterface("stepConfig")

    @classmethod
    def telescope_config(cls) -> "TelescopeConfigFields":
        """The telescope configuration at this step."""
        return TelescopeConfigFields("telescopeConfig")

    @classmethod
    def estimate(cls) -> "StepEstimateFields":
        """Time estimate for this step's execution"""
        return StepEstimateFields("estimate")

    observe_class: "Flamingos2StepGraphQLField" = Flamingos2StepGraphQLField(
        "observeClass"
    )
    "Observe class for this step"

    def fields(
        self,
        *subfields: Union[
            Flamingos2StepGraphQLField,
            "Flamingos2DynamicFields",
            "StepConfigInterface",
            "StepEstimateFields",
            "TelescopeConfigFields",
        ],
    ) -> "Flamingos2StepFields":
        """Subfields should come from the Flamingos2StepFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Flamingos2StepFields":
        self._alias = alias
        return self


class FluxDensityContinuumIntegratedFields(GraphQLField):
    value: "FluxDensityContinuumIntegratedGraphQLField" = (
        FluxDensityContinuumIntegratedGraphQLField("value")
    )
    units: "FluxDensityContinuumIntegratedGraphQLField" = (
        FluxDensityContinuumIntegratedGraphQLField("units")
    )
    error: "FluxDensityContinuumIntegratedGraphQLField" = (
        FluxDensityContinuumIntegratedGraphQLField("error")
    )

    def fields(
        self, *subfields: FluxDensityContinuumIntegratedGraphQLField
    ) -> "FluxDensityContinuumIntegratedFields":
        """Subfields should come from the FluxDensityContinuumIntegratedFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "FluxDensityContinuumIntegratedFields":
        self._alias = alias
        return self


class FluxDensityContinuumSurfaceFields(GraphQLField):
    value: "FluxDensityContinuumSurfaceGraphQLField" = (
        FluxDensityContinuumSurfaceGraphQLField("value")
    )
    units: "FluxDensityContinuumSurfaceGraphQLField" = (
        FluxDensityContinuumSurfaceGraphQLField("units")
    )
    error: "FluxDensityContinuumSurfaceGraphQLField" = (
        FluxDensityContinuumSurfaceGraphQLField("error")
    )

    def fields(
        self, *subfields: FluxDensityContinuumSurfaceGraphQLField
    ) -> "FluxDensityContinuumSurfaceFields":
        """Subfields should come from the FluxDensityContinuumSurfaceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "FluxDensityContinuumSurfaceFields":
        self._alias = alias
        return self


class FluxDensityEntryFields(GraphQLField):
    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        return WavelengthFields("wavelength")

    density: "FluxDensityEntryGraphQLField" = FluxDensityEntryGraphQLField("density")

    def fields(
        self, *subfields: Union[FluxDensityEntryGraphQLField, "WavelengthFields"]
    ) -> "FluxDensityEntryFields":
        """Subfields should come from the FluxDensityEntryFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "FluxDensityEntryFields":
        self._alias = alias
        return self


class GaussianSourceFields(GraphQLField):
    """Gaussian source, one of bandNormalized and emissionLines will be defined."""

    @classmethod
    def fwhm(cls) -> "AngleFields":
        """full width at half maximum"""
        return AngleFields("fwhm")

    @classmethod
    def band_normalized(cls) -> "BandNormalizedIntegratedFields":
        """Band normalized spectral definition"""
        return BandNormalizedIntegratedFields("bandNormalized")

    @classmethod
    def emission_lines(cls) -> "EmissionLinesIntegratedFields":
        """Emission lines spectral definition"""
        return EmissionLinesIntegratedFields("emissionLines")

    def fields(
        self,
        *subfields: Union[
            GaussianSourceGraphQLField,
            "AngleFields",
            "BandNormalizedIntegratedFields",
            "EmissionLinesIntegratedFields",
        ],
    ) -> "GaussianSourceFields":
        """Subfields should come from the GaussianSourceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GaussianSourceFields":
        self._alias = alias
        return self


class GcalFields(GraphQLField):
    """GCAL calibration step (flat / arc)"""

    continuum: "GcalGraphQLField" = GcalGraphQLField("continuum")
    "GCAL continuum, present if no arcs are used"
    arcs: "GcalGraphQLField" = GcalGraphQLField("arcs")
    "GCAL arcs, one or more present if no continuum is used"
    filter_: "GcalGraphQLField" = GcalGraphQLField("filter")
    "GCAL filter"
    diffuser: "GcalGraphQLField" = GcalGraphQLField("diffuser")
    "GCAL diffuser"
    shutter: "GcalGraphQLField" = GcalGraphQLField("shutter")
    "GCAL shutter"
    step_type: "GcalGraphQLField" = GcalGraphQLField("stepType")
    "Step type"

    def fields(self, *subfields: GcalGraphQLField) -> "GcalFields":
        """Subfields should come from the GcalFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GcalFields":
        self._alias = alias
        return self


class GeminiCallPropertiesFields(GraphQLField):
    """Gemini-specific CfP properties.  Note, properties shared across all observatories
    are found in the `CallForProposals` type."""

    type_: "GeminiCallPropertiesGraphQLField" = GeminiCallPropertiesGraphQLField("type")
    "Describes which type of Gemini proposals are being accepted."

    @classmethod
    def coordinate_limits(cls) -> "SiteCoordinateLimitsFields":
        """Coordinate limits, associated with each site, for targets that may be
        observed in this Call for Proposals."""
        return SiteCoordinateLimitsFields("coordinateLimits")

    instruments: "GeminiCallPropertiesGraphQLField" = GeminiCallPropertiesGraphQLField(
        "instruments"
    )
    "When specified, the observations executed in this Call will only use these\ninstruments.  When not specified, all otherwise available instruments may be\nused."
    proprietary_months: "GeminiCallPropertiesGraphQLField" = (
        GeminiCallPropertiesGraphQLField("proprietaryMonths")
    )
    "Default proprietary period to use for propograms linked to this Call."
    allows_non_partner_pi: "GeminiCallPropertiesGraphQLField" = (
        GeminiCallPropertiesGraphQLField("allowsNonPartnerPi")
    )
    "Whether this Call allows PIs without a partner to participate."
    non_partner_deadline: "GeminiCallPropertiesGraphQLField" = (
        GeminiCallPropertiesGraphQLField("nonPartnerDeadline")
    )
    "The submission deadline for non-partner PIs, when allowed to participate."

    @classmethod
    def exchange_partners(cls) -> "CallForProposalsExchangePartnerFields":
        """Exchange partners that may apply for Gemini time on this call, if any, each
        with an optional submission deadline override."""
        return CallForProposalsExchangePartnerFields("exchangePartners")

    def fields(
        self,
        *subfields: Union[
            GeminiCallPropertiesGraphQLField,
            "CallForProposalsExchangePartnerFields",
            "SiteCoordinateLimitsFields",
        ],
    ) -> "GeminiCallPropertiesFields":
        """Subfields should come from the GeminiCallPropertiesFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GeminiCallPropertiesFields":
        self._alias = alias
        return self


class GeminiProposalTypeInterface(GraphQLField):
    """Proposal properties that depend on the particular call for proposals associated
    with this proposal."""

    science_subtype: "GeminiProposalTypeGraphQLField" = GeminiProposalTypeGraphQLField(
        "scienceSubtype"
    )
    "The science type of this Call for Proposals."

    def fields(
        self, *subfields: GeminiProposalTypeGraphQLField
    ) -> "GeminiProposalTypeInterface":
        """Subfields should come from the GeminiProposalTypeInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GeminiProposalTypeInterface":
        self._alias = alias
        return self

    def on(
        self, type_name: str, *subfields: GraphQLField
    ) -> "GeminiProposalTypeInterface":
        self._inline_fragments[type_name] = subfields
        return self


class GhostAtomFields(GraphQLField):
    """GHOST atom, a collection of steps that should be executed in their entirety"""

    id: "GhostAtomGraphQLField" = GhostAtomGraphQLField("id")
    "Atom id"
    description: "GhostAtomGraphQLField" = GhostAtomGraphQLField("description")
    "Optional description of the atom."
    observe_class: "GhostAtomGraphQLField" = GhostAtomGraphQLField("observeClass")
    "Observe class for this atom as a whole (combined observe class for each of\nits steps)."

    @classmethod
    def steps(cls) -> "GhostStepFields":
        """Individual steps that comprise the atom"""
        return GhostStepFields("steps")

    def fields(
        self, *subfields: Union[GhostAtomGraphQLField, "GhostStepFields"]
    ) -> "GhostAtomFields":
        """Subfields should come from the GhostAtomFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostAtomFields":
        self._alias = alias
        return self


class GhostDetectorFields(GraphQLField):
    """GHOST detector configuration for a single step."""

    @classmethod
    def exposure_time(cls) -> "TimeSpanFields":
        return TimeSpanFields("exposureTime")

    exposure_count: "GhostDetectorGraphQLField" = GhostDetectorGraphQLField(
        "exposureCount"
    )
    binning: "GhostDetectorGraphQLField" = GhostDetectorGraphQLField("binning")
    read_mode: "GhostDetectorGraphQLField" = GhostDetectorGraphQLField("readMode")

    def fields(
        self, *subfields: Union[GhostDetectorGraphQLField, "TimeSpanFields"]
    ) -> "GhostDetectorFields":
        """Subfields should come from the GhostDetectorFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostDetectorFields":
        self._alias = alias
        return self


class GhostDetectorConfigFields(GraphQLField):
    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """Exposure time mode for the detector."""
        return ExposureTimeModeFields("exposureTimeMode")

    binning: "GhostDetectorConfigGraphQLField" = GhostDetectorConfigGraphQLField(
        "binning"
    )
    "Binning that will be used, either explicitly specified or default."
    default_binning: "GhostDetectorConfigGraphQLField" = (
        GhostDetectorConfigGraphQLField("defaultBinning")
    )
    "Default binning that will be used for the detector, if not explicitly\nspecified."
    explicit_binning: "GhostDetectorConfigGraphQLField" = (
        GhostDetectorConfigGraphQLField("explicitBinning")
    )
    "Explicit binning to use for the detector, if specified."
    read_mode: "GhostDetectorConfigGraphQLField" = GhostDetectorConfigGraphQLField(
        "readMode"
    )
    "Read mode for the detector, either explicitly specified or default."
    default_read_mode: "GhostDetectorConfigGraphQLField" = (
        GhostDetectorConfigGraphQLField("defaultReadMode")
    )
    "Default read mode that will be used for the detector, if not explicitly\nspecified."
    explicit_read_mode: "GhostDetectorConfigGraphQLField" = (
        GhostDetectorConfigGraphQLField("explicitReadMode")
    )
    "Explicit read mode for the detector, if specified."

    def fields(
        self,
        *subfields: Union[GhostDetectorConfigGraphQLField, "ExposureTimeModeFields"],
    ) -> "GhostDetectorConfigFields":
        """Subfields should come from the GhostDetectorConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostDetectorConfigFields":
        self._alias = alias
        return self


class GhostDualTargetFields(GraphQLField):
    """In the GhostDualTarget mapping, IFU1 is assigned target1 and IFU2 target2."""

    ifu_1: "GhostDualTargetGraphQLField" = GhostDualTargetGraphQLField("ifu1")
    ifu_2: "GhostDualTargetGraphQLField" = GhostDualTargetGraphQLField("ifu2")

    def fields(
        self, *subfields: GhostDualTargetGraphQLField
    ) -> "GhostDualTargetFields":
        """Subfields should come from the GhostDualTargetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostDualTargetFields":
        self._alias = alias
        return self


class GhostDynamicFields(GraphQLField):
    """GHOST instrument configuration for a single step."""

    @classmethod
    def red(cls) -> "GhostDetectorFields":
        return GhostDetectorFields("red")

    @classmethod
    def blue(cls) -> "GhostDetectorFields":
        return GhostDetectorFields("blue")

    ifu_1_fiber_agitator: "GhostDynamicGraphQLField" = GhostDynamicGraphQLField(
        "ifu1FiberAgitator"
    )
    ifu_2_fiber_agitator: "GhostDynamicGraphQLField" = GhostDynamicGraphQLField(
        "ifu2FiberAgitator"
    )

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """Central wavelength, which is fixed at 655 nm."""
        return WavelengthFields("centralWavelength")

    def fields(
        self,
        *subfields: Union[
            GhostDynamicGraphQLField, "GhostDetectorFields", "WavelengthFields"
        ],
    ) -> "GhostDynamicFields":
        """Subfields should come from the GhostDynamicFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostDynamicFields":
        self._alias = alias
        return self


class GhostExecutionConfigFields(GraphQLField):
    """GHOST Execution Config"""

    @classmethod
    def static(cls) -> "GhostStaticFields":
        """GHOST static configuration"""
        return GhostStaticFields("static")

    @classmethod
    def science(cls) -> "GhostExecutionSequenceFields":
        """GHOST science execution"""
        return GhostExecutionSequenceFields("science")

    def fields(
        self,
        *subfields: Union[
            GhostExecutionConfigGraphQLField,
            "GhostExecutionSequenceFields",
            "GhostStaticFields",
        ],
    ) -> "GhostExecutionConfigFields":
        """Subfields should come from the GhostExecutionConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostExecutionConfigFields":
        self._alias = alias
        return self


class GhostExecutionSequenceFields(GraphQLField):
    """Next atom to execute and potential future atoms."""

    @classmethod
    def next_atom(cls) -> "GhostAtomFields":
        """Next atom to execute."""
        return GhostAtomFields("nextAtom")

    @classmethod
    def possible_future(cls) -> "GhostAtomFields":
        """(Prefix of the) remaining atoms to execute, if any."""
        return GhostAtomFields("possibleFuture")

    has_more: "GhostExecutionSequenceGraphQLField" = GhostExecutionSequenceGraphQLField(
        "hasMore"
    )
    "Whether there are more anticipated atoms than those that appear in\n'possibleFuture'."

    def fields(
        self, *subfields: Union[GhostExecutionSequenceGraphQLField, "GhostAtomFields"]
    ) -> "GhostExecutionSequenceFields":
        """Subfields should come from the GhostExecutionSequenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostExecutionSequenceFields":
        self._alias = alias
        return self


class GhostIfuFields(GraphQLField):
    """GHOST IFU observing mode."""

    step_count: "GhostIfuGraphQLField" = GhostIfuGraphQLField("stepCount")
    "Number of steps requested."
    resolution_mode: "GhostIfuGraphQLField" = GhostIfuGraphQLField("resolutionMode")
    "Resolution mode."

    @classmethod
    def red(cls) -> "GhostDetectorConfigFields":
        """Red detector config."""
        return GhostDetectorConfigFields("red")

    @classmethod
    def blue(cls) -> "GhostDetectorConfigFields":
        """Blue detector config."""
        return GhostDetectorConfigFields("blue")

    @classmethod
    def sky_position(cls) -> "CoordinatesFields":
        """Sky position, if any."""
        return CoordinatesFields("skyPosition")

    @classmethod
    def slit_viewing_camera_exposure_time(cls) -> "TimeSpanFields":
        """Slit viewing camera exposure time (if specified)."""
        return TimeSpanFields("slitViewingCameraExposureTime")

    ifu_1_agitator: "GhostIfuGraphQLField" = GhostIfuGraphQLField("ifu1Agitator")
    "IFU 1 fiber agitator setting, either explicitly specified or else default."
    default_ifu_1_agitator: "GhostIfuGraphQLField" = GhostIfuGraphQLField(
        "defaultIfu1Agitator"
    )
    "Default IFU 1 fiber agitator setting, used if not explicitly specified."
    explicit_ifu_1_agitator: "GhostIfuGraphQLField" = GhostIfuGraphQLField(
        "explicitIfu1Agitator"
    )
    "IFU 1 fiber agitator setting, if explicitly specified."
    ifu_2_agitator: "GhostIfuGraphQLField" = GhostIfuGraphQLField("ifu2Agitator")
    "IFU 2 fiber agitator setting, either explicitly specified or else default."
    default_ifu_2_agitator: "GhostIfuGraphQLField" = GhostIfuGraphQLField(
        "defaultIfu2Agitator"
    )
    "Default IFU 2 fiber agitator setting, used if not explicitly specified."
    explicit_ifu_2_agitator: "GhostIfuGraphQLField" = GhostIfuGraphQLField(
        "explicitIfu2Agitator"
    )
    "IFU 2 fiber agitator setting, if explicitly specified."

    def fields(
        self,
        *subfields: Union[
            GhostIfuGraphQLField,
            "CoordinatesFields",
            "GhostDetectorConfigFields",
            "TimeSpanFields",
        ],
    ) -> "GhostIfuFields":
        """Subfields should come from the GhostIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostIfuFields":
        self._alias = alias
        return self


class GhostIfuMappingFields(GraphQLField):
    """Describes how the target(s) and sky position (if any) are mapped to the GHOST
    IFUs.  If the `mappingType` is `NO_TARGET` then all other fields will be
    `null`.  Otherwise, there will be a single non-null field that corresponds to
    the `mappingType`."""

    mapping_type: "GhostIfuMappingGraphQLField" = GhostIfuMappingGraphQLField(
        "mappingType"
    )

    @classmethod
    def single_target(cls) -> "GhostSingleTargetFields":
        return GhostSingleTargetFields("singleTarget")

    @classmethod
    def target_plus_sky(cls) -> "GhostTargetPlusSkyFields":
        return GhostTargetPlusSkyFields("targetPlusSky")

    @classmethod
    def sky_plus_target(cls) -> "GhostSkyPlusTargetFields":
        return GhostSkyPlusTargetFields("skyPlusTarget")

    @classmethod
    def dual_target(cls) -> "GhostDualTargetFields":
        return GhostDualTargetFields("dualTarget")

    def fields(
        self,
        *subfields: Union[
            GhostIfuMappingGraphQLField,
            "GhostDualTargetFields",
            "GhostSingleTargetFields",
            "GhostSkyPlusTargetFields",
            "GhostTargetPlusSkyFields",
        ],
    ) -> "GhostIfuMappingFields":
        """Subfields should come from the GhostIfuMappingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostIfuMappingFields":
        self._alias = alias
        return self


class GhostSingleTargetFields(GraphQLField):
    """In the GhostSingleTarget mapping, IFU1 is assigned the target."""

    ifu_1: "GhostSingleTargetGraphQLField" = GhostSingleTargetGraphQLField("ifu1")

    def fields(
        self, *subfields: GhostSingleTargetGraphQLField
    ) -> "GhostSingleTargetFields":
        """Subfields should come from the GhostSingleTargetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostSingleTargetFields":
        self._alias = alias
        return self


class GhostSkyPlusTargetFields(GraphQLField):
    """In the GhostSkyPlusTarget mapping, IFU1 is assigned the sky position and IFU2
    the target."""

    @classmethod
    def ifu_1(cls) -> "CoordinatesFields":
        return CoordinatesFields("ifu1")

    ifu_2: "GhostSkyPlusTargetGraphQLField" = GhostSkyPlusTargetGraphQLField("ifu2")

    def fields(
        self, *subfields: Union[GhostSkyPlusTargetGraphQLField, "CoordinatesFields"]
    ) -> "GhostSkyPlusTargetFields":
        """Subfields should come from the GhostSkyPlusTargetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostSkyPlusTargetFields":
        self._alias = alias
        return self


class GhostStaticFields(GraphQLField):
    """GHOST configuration that applies across all steps."""

    resolution_mode: "GhostStaticGraphQLField" = GhostStaticGraphQLField(
        "resolutionMode"
    )

    @classmethod
    def ifu_mapping(cls) -> "GhostIfuMappingFields":
        return GhostIfuMappingFields("ifuMapping")

    @classmethod
    def slit_viewing_camera_exposure_time(cls) -> "TimeSpanFields":
        return TimeSpanFields("slitViewingCameraExposureTime")

    def fields(
        self,
        *subfields: Union[
            GhostStaticGraphQLField, "GhostIfuMappingFields", "TimeSpanFields"
        ],
    ) -> "GhostStaticFields":
        """Subfields should come from the GhostStaticFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostStaticFields":
        self._alias = alias
        return self


class GhostStepFields(GraphQLField):
    """GHOST step with potential breakpoint."""

    @classmethod
    def instrument_config(cls) -> "GhostDynamicFields":
        """Instrument configuration for this step"""
        return GhostDynamicFields("instrumentConfig")

    id: "GhostStepGraphQLField" = GhostStepGraphQLField("id")
    "Step id"
    breakpoint: "GhostStepGraphQLField" = GhostStepGraphQLField("breakpoint")
    "Whether to pause before the execution of this step"

    @classmethod
    def step_config(cls) -> "StepConfigInterface":
        """The sequence step itself"""
        return StepConfigInterface("stepConfig")

    @classmethod
    def telescope_config(cls) -> "TelescopeConfigFields":
        """The telescope configuration at this step."""
        return TelescopeConfigFields("telescopeConfig")

    @classmethod
    def estimate(cls) -> "StepEstimateFields":
        """Time estimate for this step's execution"""
        return StepEstimateFields("estimate")

    observe_class: "GhostStepGraphQLField" = GhostStepGraphQLField("observeClass")
    "Observe class for this step"

    def fields(
        self,
        *subfields: Union[
            GhostStepGraphQLField,
            "GhostDynamicFields",
            "StepConfigInterface",
            "StepEstimateFields",
            "TelescopeConfigFields",
        ],
    ) -> "GhostStepFields":
        """Subfields should come from the GhostStepFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostStepFields":
        self._alias = alias
        return self


class GhostTargetPlusSkyFields(GraphQLField):
    """In the GhostTargetPlusSky mapping, IFU1 is assigned the target and IFU2 the sky
    position."""

    ifu_1: "GhostTargetPlusSkyGraphQLField" = GhostTargetPlusSkyGraphQLField("ifu1")

    @classmethod
    def ifu_2(cls) -> "CoordinatesFields":
        return CoordinatesFields("ifu2")

    def fields(
        self, *subfields: Union[GhostTargetPlusSkyGraphQLField, "CoordinatesFields"]
    ) -> "GhostTargetPlusSkyFields":
        """Subfields should come from the GhostTargetPlusSkyFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GhostTargetPlusSkyFields":
        self._alias = alias
        return self


class GmosCcdModeFields(GraphQLField):
    """CCD Readout Configuration"""

    x_bin: "GmosCcdModeGraphQLField" = GmosCcdModeGraphQLField("xBin")
    "GMOS X-binning"
    y_bin: "GmosCcdModeGraphQLField" = GmosCcdModeGraphQLField("yBin")
    "GMOS Y-binning"
    amp_count: "GmosCcdModeGraphQLField" = GmosCcdModeGraphQLField("ampCount")
    "GMOS Amp Count"
    amp_gain: "GmosCcdModeGraphQLField" = GmosCcdModeGraphQLField("ampGain")
    "GMOS Amp Gain"
    amp_read_mode: "GmosCcdModeGraphQLField" = GmosCcdModeGraphQLField("ampReadMode")
    "GMOS Amp Read Mode"

    def fields(self, *subfields: GmosCcdModeGraphQLField) -> "GmosCcdModeFields":
        """Subfields should come from the GmosCcdModeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosCcdModeFields":
        self._alias = alias
        return self


class GmosCustomMaskFields(GraphQLField):
    """GMOS Custom Mask"""

    attachment_id: "GmosCustomMaskGraphQLField" = GmosCustomMaskGraphQLField(
        "attachmentId"
    )
    "The MOS mask attachment id, or null if the mask has not yet been defined."
    slit_width: "GmosCustomMaskGraphQLField" = GmosCustomMaskGraphQLField("slitWidth")
    "Custom Slit Width"

    def fields(self, *subfields: GmosCustomMaskGraphQLField) -> "GmosCustomMaskFields":
        """Subfields should come from the GmosCustomMaskFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosCustomMaskFields":
        self._alias = alias
        return self


class GmosIfuAnalysisFields(GraphQLField):
    """How the ITC samples the IFU field.  Exactly one of the two is set."""

    @classmethod
    def sum_radius(cls) -> "AngleFields":
        """Sum every IFU element whose centre falls within this radius of the field
        centre.  Null when a single element is measured instead."""
        return AngleFields("sumRadius")

    @classmethod
    def single_offset(cls) -> "AngleFields":
        """Measure the single IFU element sitting this far from the field centre.  Null when
        elements are summed instead."""
        return AngleFields("singleOffset")

    def fields(
        self, *subfields: Union[GmosIfuAnalysisGraphQLField, "AngleFields"]
    ) -> "GmosIfuAnalysisFields":
        """Subfields should come from the GmosIfuAnalysisFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosIfuAnalysisFields":
        self._alias = alias
        return self


class GmosNodAndShuffleFields(GraphQLField):
    """GMOS nod & shuffle configuration.  In each cycle the telescope nods between
    positions A and B while the detector shuffles the charge."""

    @classmethod
    def telescope_config_a(cls) -> "TelescopeConfigFields":
        """Nod position A: its offset, whether to guide there and whether it is on the
        object or on sky."""
        return TelescopeConfigFields("telescopeConfigA")

    @classmethod
    def telescope_config_b(cls) -> "TelescopeConfigFields":
        """Nod position B, as for `telescopeConfigA`."""
        return TelescopeConfigFields("telescopeConfigB")

    use_electronic_offsetting: "GmosNodAndShuffleGraphQLField" = (
        GmosNodAndShuffleGraphQLField("useElectronicOffsetting")
    )
    "Whether to nod with electronic offsets (moving the guide point of the OIWFS)\nrather than by moving its probe."
    shuffle_offset: "GmosNodAndShuffleGraphQLField" = GmosNodAndShuffleGraphQLField(
        "shuffleOffset"
    )
    "Shuffle distance, in unbinned detector rows"
    shuffle_cycles: "GmosNodAndShuffleGraphQLField" = GmosNodAndShuffleGraphQLField(
        "shuffleCycles"
    )
    "Number of nod cycles in an exposure"

    def fields(
        self, *subfields: Union[GmosNodAndShuffleGraphQLField, "TelescopeConfigFields"]
    ) -> "GmosNodAndShuffleFields":
        """Subfields should come from the GmosNodAndShuffleFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNodAndShuffleFields":
        self._alias = alias
        return self


class GmosNodAndShuffleConfigFields(GraphQLField):
    """GMOS nod & shuffle as an option of an observing mode.  In each cycle the
    telescope nods between positions A and B while the detector shuffles the charge.

    Each value is the explicit one, where set, or else a default.  The defaults are
    those of the preset the observing mode starts with (for long slit, nodding along
    the slit for a compact object) and the rest of the observation.

    In MOS the defaults follow the design of the mask: micro shuffle before a mask
    is attached and for a micro shuffle mask, nod to sky for a band shuffle mask.
    A mask that was not designed for nod & shuffle, which is an error, has the
    defaults of an observation without a mask."""

    @classmethod
    def telescope_config_a(cls) -> "TelescopeConfigSpecFields":
        """Nod position A: its offset, whether to guide there and its purpose, if
        specified explicitly."""
        return TelescopeConfigSpecFields("telescopeConfigA")

    @classmethod
    def explicit_telescope_config_a(cls) -> "TelescopeConfigSpecFields":
        """Nod position A as set explicitly, if it is."""
        return TelescopeConfigSpecFields("explicitTelescopeConfigA")

    @classmethod
    def default_telescope_config_a(cls) -> "TelescopeConfigSpecFields":
        """Default nod position A."""
        return TelescopeConfigSpecFields("defaultTelescopeConfigA")

    @classmethod
    def telescope_config_b(cls) -> "TelescopeConfigSpecFields":
        """Nod position B, as for `telescopeConfigA`."""
        return TelescopeConfigSpecFields("telescopeConfigB")

    @classmethod
    def explicit_telescope_config_b(cls) -> "TelescopeConfigSpecFields":
        """Nod position B as set explicitly, if it is."""
        return TelescopeConfigSpecFields("explicitTelescopeConfigB")

    @classmethod
    def default_telescope_config_b(cls) -> "TelescopeConfigSpecFields":
        """Default nod position B."""
        return TelescopeConfigSpecFields("defaultTelescopeConfigB")

    use_electronic_offsetting: "GmosNodAndShuffleConfigGraphQLField" = (
        GmosNodAndShuffleConfigGraphQLField("useElectronicOffsetting")
    )
    "Whether to nod with electronic offsets (moving the guide point of the OIWFS)\nrather than by moving its probe."
    explicit_use_electronic_offsetting: "GmosNodAndShuffleConfigGraphQLField" = (
        GmosNodAndShuffleConfigGraphQLField("explicitUseElectronicOffsetting")
    )
    "Whether to nod with electronic offsets as set explicitly, if it is."
    default_use_electronic_offsetting: "GmosNodAndShuffleConfigGraphQLField" = (
        GmosNodAndShuffleConfigGraphQLField("defaultUseElectronicOffsetting")
    )
    "Default electronic offsetting: on when both nod positions are on the object\nand close enough to each other."
    shuffle_offset: "GmosNodAndShuffleConfigGraphQLField" = (
        GmosNodAndShuffleConfigGraphQLField("shuffleOffset")
    )
    "Shuffle distance, in unbinned detector rows."
    explicit_shuffle_offset: "GmosNodAndShuffleConfigGraphQLField" = (
        GmosNodAndShuffleConfigGraphQLField("explicitShuffleOffset")
    )
    "Shuffle distance as set explicitly, if it is."
    default_shuffle_offset: "GmosNodAndShuffleConfigGraphQLField" = (
        GmosNodAndShuffleConfigGraphQLField("defaultShuffleOffset")
    )
    "Default shuffle distance: the detector's own."

    @classmethod
    def time_per_position(cls) -> "TimeSpanFields":
        """Exposure at each nod position of each cycle.  A time and count exposure time
        mode sets the time of a whole step, which is then divided among the cycles
        and the two positions and rounded to an even number of seconds, since each
        nod exposes for half of it.  So this is the explicit or default value only
        when the cycles come to a whole number of it, and a step runs for the
        closest time to the one set that the rounding allows."""
        return TimeSpanFields("timePerPosition")

    @classmethod
    def explicit_time_per_position(cls) -> "TimeSpanFields":
        """Time per position as set explicitly, if it is."""
        return TimeSpanFields("explicitTimePerPosition")

    @classmethod
    def default_time_per_position(cls) -> "TimeSpanFields":
        """Default time per position."""
        return TimeSpanFields("defaultTimePerPosition")

    shuffle_cycles: "GmosNodAndShuffleConfigGraphQLField" = (
        GmosNodAndShuffleConfigGraphQLField("shuffleCycles")
    )
    "Number of nod cycles in a step."
    explicit_shuffle_cycles: "GmosNodAndShuffleConfigGraphQLField" = (
        GmosNodAndShuffleConfigGraphQLField("explicitShuffleCycles")
    )
    "Number of nod cycles as set explicitly, if it is."
    default_shuffle_cycles: "GmosNodAndShuffleConfigGraphQLField" = (
        GmosNodAndShuffleConfigGraphQLField("defaultShuffleCycles")
    )
    "Default number of nod cycles.  With a time and count exposure time mode,\nwhich sets the time of a whole step, as many as that time holds at the time\nper position.  Otherwise the most that keep a step, cycle overheads\nincluded, within the cosmic ray limit."

    def fields(
        self,
        *subfields: Union[
            GmosNodAndShuffleConfigGraphQLField,
            "TelescopeConfigSpecFields",
            "TimeSpanFields",
        ],
    ) -> "GmosNodAndShuffleConfigFields":
        """Subfields should come from the GmosNodAndShuffleConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNodAndShuffleConfigFields":
        self._alias = alias
        return self


class GmosNorthAtomFields(GraphQLField):
    """GmosNorth atom, a collection of steps that should be executed in their entirety"""

    id: "GmosNorthAtomGraphQLField" = GmosNorthAtomGraphQLField("id")
    "Atom id"
    description: "GmosNorthAtomGraphQLField" = GmosNorthAtomGraphQLField("description")
    "Optional description of the atom."
    observe_class: "GmosNorthAtomGraphQLField" = GmosNorthAtomGraphQLField(
        "observeClass"
    )
    "Observe class for this atom as a whole (combined observe class for each of\nits steps)."

    @classmethod
    def steps(cls) -> "GmosNorthStepFields":
        """Individual steps that comprise the atom"""
        return GmosNorthStepFields("steps")

    def fields(
        self, *subfields: Union[GmosNorthAtomGraphQLField, "GmosNorthStepFields"]
    ) -> "GmosNorthAtomFields":
        """Subfields should come from the GmosNorthAtomFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthAtomFields":
        self._alias = alias
        return self


class GmosNorthDynamicFields(GraphQLField):
    """GMOS North dynamic step configuration"""

    @classmethod
    def exposure(cls) -> "TimeSpanFields":
        """GMOS exposure time"""
        return TimeSpanFields("exposure")

    @classmethod
    def readout(cls) -> "GmosCcdModeFields":
        """GMOS CCD Readout"""
        return GmosCcdModeFields("readout")

    dtax: "GmosNorthDynamicGraphQLField" = GmosNorthDynamicGraphQLField("dtax")
    "GMOS detector x offset"
    roi: "GmosNorthDynamicGraphQLField" = GmosNorthDynamicGraphQLField("roi")
    "GMOS region of interest"

    @classmethod
    def grating_config(cls) -> "GmosNorthGratingConfigFields":
        """GMOS North grating"""
        return GmosNorthGratingConfigFields("gratingConfig")

    filter_: "GmosNorthDynamicGraphQLField" = GmosNorthDynamicGraphQLField("filter")
    "GMOS North filter"

    @classmethod
    def fpu(cls) -> "GmosNorthFpuFields":
        """GMOS North FPU"""
        return GmosNorthFpuFields("fpu")

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """Central wavelength, which is taken from the grating (if defined) or else
        from the filter (if defined)."""
        return WavelengthFields("centralWavelength")

    def fields(
        self,
        *subfields: Union[
            GmosNorthDynamicGraphQLField,
            "GmosCcdModeFields",
            "GmosNorthFpuFields",
            "GmosNorthGratingConfigFields",
            "TimeSpanFields",
            "WavelengthFields",
        ],
    ) -> "GmosNorthDynamicFields":
        """Subfields should come from the GmosNorthDynamicFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthDynamicFields":
        self._alias = alias
        return self


class GmosNorthExecutionConfigFields(GraphQLField):
    """GMOS North Execution Config"""

    @classmethod
    def static(cls) -> "GmosNorthStaticFields":
        """GMOS North static configuration"""
        return GmosNorthStaticFields("static")

    @classmethod
    def acquisition(cls) -> "GmosNorthExecutionSequenceFields":
        """GMOS North acquisition execution sequence"""
        return GmosNorthExecutionSequenceFields("acquisition")

    @classmethod
    def science(cls) -> "GmosNorthExecutionSequenceFields":
        """GMOS North science execution"""
        return GmosNorthExecutionSequenceFields("science")

    def fields(
        self,
        *subfields: Union[
            GmosNorthExecutionConfigGraphQLField,
            "GmosNorthExecutionSequenceFields",
            "GmosNorthStaticFields",
        ],
    ) -> "GmosNorthExecutionConfigFields":
        """Subfields should come from the GmosNorthExecutionConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthExecutionConfigFields":
        self._alias = alias
        return self


class GmosNorthExecutionSequenceFields(GraphQLField):
    """Next atom to execute and potential future atoms."""

    @classmethod
    def next_atom(cls) -> "GmosNorthAtomFields":
        """Next atom to execute."""
        return GmosNorthAtomFields("nextAtom")

    @classmethod
    def possible_future(cls) -> "GmosNorthAtomFields":
        """(Prefix of the) remaining atoms to execute, if any."""
        return GmosNorthAtomFields("possibleFuture")

    has_more: "GmosNorthExecutionSequenceGraphQLField" = (
        GmosNorthExecutionSequenceGraphQLField("hasMore")
    )
    "Whether there are more anticipated atoms than those that appear in\n'possibleFuture'."

    def fields(
        self,
        *subfields: Union[
            GmosNorthExecutionSequenceGraphQLField, "GmosNorthAtomFields"
        ],
    ) -> "GmosNorthExecutionSequenceFields":
        """Subfields should come from the GmosNorthExecutionSequenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthExecutionSequenceFields":
        self._alias = alias
        return self


class GmosNorthFpuFields(GraphQLField):
    """GMOS North FPU option, either builtin or custom mask"""

    @classmethod
    def custom_mask(cls) -> "GmosCustomMaskFields":
        """The custom mask, if in use"""
        return GmosCustomMaskFields("customMask")

    builtin: "GmosNorthFpuGraphQLField" = GmosNorthFpuGraphQLField("builtin")
    "GMOS North builtin FPU, if in use"

    def fields(
        self, *subfields: Union[GmosNorthFpuGraphQLField, "GmosCustomMaskFields"]
    ) -> "GmosNorthFpuFields":
        """Subfields should come from the GmosNorthFpuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthFpuFields":
        self._alias = alias
        return self


class GmosNorthGratingConfigFields(GraphQLField):
    """GMOS North Grating Configuration"""

    grating: "GmosNorthGratingConfigGraphQLField" = GmosNorthGratingConfigGraphQLField(
        "grating"
    )
    "GMOS North Grating"
    order: "GmosNorthGratingConfigGraphQLField" = GmosNorthGratingConfigGraphQLField(
        "order"
    )
    "GMOS grating order"

    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        """Grating wavelength"""
        return WavelengthFields("wavelength")

    def fields(
        self, *subfields: Union[GmosNorthGratingConfigGraphQLField, "WavelengthFields"]
    ) -> "GmosNorthGratingConfigFields":
        """Subfields should come from the GmosNorthGratingConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthGratingConfigFields":
        self._alias = alias
        return self


class GmosNorthIfuFields(GraphQLField):
    """GMOS North IFU mode.  This is GMOS long slit with the slit replaced by one of the
    IFU apertures, so the science sequence is generated the same way.  What differs
    is that the IFU samples a field rather than a slit: it reads out unbinned, it
    dithers within its field instead of nodding along a slit, and it carries the
    sampling geometry the ITC integrates over."""

    grating: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("grating")
    "GMOS North Grating"
    filter_: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("filter")
    "GMOS North Filter"
    fpu: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("fpu")
    "The IFU aperture through which the observation is taken."

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength."""
        return WavelengthFields("centralWavelength")

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the science sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    @classmethod
    def ifu_analysis(cls) -> "GmosIfuAnalysisFields":
        """How the ITC samples the IFU field, either explicitly specified in
        explicitIfuAnalysis or else taken from defaultIfuAnalysis."""
        return GmosIfuAnalysisFields("ifuAnalysis")

    @classmethod
    def default_ifu_analysis(cls) -> "GmosIfuAnalysisFields":
        """Default IFU sampling: the single element on the field centre, which is where a
        centred target sits."""
        return GmosIfuAnalysisFields("defaultIfuAnalysis")

    @classmethod
    def explicit_ifu_analysis(cls) -> "GmosIfuAnalysisFields":
        """Optional explicitly specified IFU sampling.  If set it overrides the default."""
        return GmosIfuAnalysisFields("explicitIfuAnalysis")

    x_bin: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("xBin")
    "GMOS X-Binning, either explicitly specified in explicitXBin or else taken\nfrom the defaultXBin."
    default_x_bin: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("defaultXBin")
    "Default GMOS X-Binning (ONE).  The IFU fibre traces blend together on the\ndetector if it is binned, so the default is unbinned."
    explicit_x_bin: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField(
        "explicitXBin"
    )
    "Optional explicitly specified GMOS X-Binning. If set it overrides the\ndefault."
    y_bin: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("yBin")
    "GMOS Y-Binning, either explicitly specified in explicitYBin or else taken\nfrom the defaultYBin."
    default_y_bin: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("defaultYBin")
    "Default GMOS Y-Binning (ONE).  See `defaultXBin`."
    explicit_y_bin: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField(
        "explicitYBin"
    )
    "Optional explicitly specified GMOS Y-Binning. If set it overrides the\ndefault."
    amp_read_mode: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("ampReadMode")
    "GMOS amp read mode, either explicitly specified in explicitAmpReadMode or\nelse taken from the defaultAmpReadMode."
    default_amp_read_mode: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField(
        "defaultAmpReadMode"
    )
    "Default GmosAmpReadMode (SLOW)."
    explicit_amp_read_mode: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField(
        "explicitAmpReadMode"
    )
    "Optional explicitly specified GMOS amp read mode. If set it overrides the\ndefault."
    amp_gain: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("ampGain")
    "GMOS amp read gain, either explicitly specified in explicitAmpGain or else\ntaken from the defaultAmpGain."
    default_amp_gain: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField(
        "defaultAmpGain"
    )
    "Default GMOS amp gain (LOW)."
    explicit_amp_gain: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField(
        "explicitAmpGain"
    )
    "Optional explicitly specified GMOS amp gain.  If set it overrides the default."
    roi: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("roi")
    "GMOS ROI, either explicitly specified in explicitRoi or else taken from the\ndefaultRoi."
    default_roi: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("defaultRoi")
    "Default GMOS ROI (FULL_FRAME)."
    explicit_roi: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("explicitRoi")
    "Optional explicitly specified GMOS ROI. If set it overrides the default."

    @classmethod
    def wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Wavelength dithers required to fill in the chip gaps. This value is either
        explicitly specified in explicitWavelengthDithers or else taken from
        defaultWavelengthDithers"""
        return WavelengthDitherFields("wavelengthDithers")

    @classmethod
    def default_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Default wavelength dithers, calculated based on the grating dispersion."""
        return WavelengthDitherFields("defaultWavelengthDithers")

    @classmethod
    def explicit_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Optional explicitly specified wavelength dithers.  If set it overrides the
        default."""
        return WavelengthDitherFields("explicitWavelengthDithers")

    @classmethod
    def telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """The telescope configuration at each spatial position the science steps cycle
        through, either explicitly specified in explicitTelescopeConfigs or else
        taken from defaultTelescopeConfigs.  The IFU has no slit to nod along, so
        these are plain offsets rather than slit telescope configurations."""
        return TelescopeConfigSpecFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Default telescope configurations: a single guided position on target.  The
        IFU has a dedicated sky field, so it does not nod for background."""
        return TelescopeConfigSpecFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Optional explicitly specified telescope configurations. If set it overrides
        the default."""
        return TelescopeConfigSpecFields("explicitTelescopeConfigs")

    initial_grating: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField(
        "initialGrating"
    )
    "The grating as it was initially selected.  See the `grating` field for the\ngrating that will be used in the observation."
    initial_filter: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField(
        "initialFilter"
    )
    "The filter as it was initially selected (if any).  See the `filter` field\nfor the filter that will be used in the observation."
    initial_fpu: "GmosNorthIfuGraphQLField" = GmosNorthIfuGraphQLField("initialFpu")
    "The IFU aperture as it was initially selected.  See the `fpu` field for the\naperture that will be used in the observation."

    @classmethod
    def initial_central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength as initially selected.  See the `centralWavelength`
        field for the wavelength that will be used in the observation."""
        return WavelengthFields("initialCentralWavelength")

    @classmethod
    def acquisition(cls) -> "GmosNorthIfuAcquisitionFields":
        """Parameters that override acquisition defaults."""
        return GmosNorthIfuAcquisitionFields("acquisition")

    def fields(
        self,
        *subfields: Union[
            GmosNorthIfuGraphQLField,
            "ExposureTimeModeFields",
            "GmosIfuAnalysisFields",
            "GmosNorthIfuAcquisitionFields",
            "TelescopeConfigSpecFields",
            "WavelengthDitherFields",
            "WavelengthFields",
        ],
    ) -> "GmosNorthIfuFields":
        """Subfields should come from the GmosNorthIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthIfuFields":
        self._alias = alias
        return self


class GmosNorthIfuAcquisitionFields(GraphQLField):
    """GMOS North IFU acquisition parameters.  The IFU acquires through the mirror with
    the field imaged full frame, so there is no ROI to configure."""

    filter_: "GmosNorthIfuAcquisitionGraphQLField" = (
        GmosNorthIfuAcquisitionGraphQLField("filter")
    )
    "The GMOS North filter that will be used in the acquisition sequence.  This will\nbe the `explicitFilter` if specified, but otherwise the `defaultFilter`."
    default_filter: "GmosNorthIfuAcquisitionGraphQLField" = (
        GmosNorthIfuAcquisitionGraphQLField("defaultFilter")
    )
    "The GMOS North filter that will be used by default, if an explicit acquisition\nfilter was not specified.  The default is calculated as the broadband filter\nclosest in wavelength to the observation's `centralWavelength`."
    explicit_filter: "GmosNorthIfuAcquisitionGraphQLField" = (
        GmosNorthIfuAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified GMOS North filter to use in acquisition (if any)."
    roi: "GmosNorthIfuAcquisitionGraphQLField" = GmosNorthIfuAcquisitionGraphQLField(
        "roi"
    )
    "The ROIs that will be used for the acquisition sequence.  The first is used for the imaging\nstep and the second for the steps taken through the IFU.  This will be the `explicitRoi` if\nspecified, but otherwise the `defaultRoi`."
    default_roi: "GmosNorthIfuAcquisitionGraphQLField" = (
        GmosNorthIfuAcquisitionGraphQLField("defaultRoi")
    )
    "The acquisition ROIs that will be used by default, if an explicit ROI was not specified."
    explicit_roi: "GmosNorthIfuAcquisitionGraphQLField" = (
        GmosNorthIfuAcquisitionGraphQLField("explicitRoi")
    )
    "An explicitly specified acquisition ROI (if any)."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode for the acquisition sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    def fields(
        self,
        *subfields: Union[
            GmosNorthIfuAcquisitionGraphQLField, "ExposureTimeModeFields"
        ],
    ) -> "GmosNorthIfuAcquisitionFields":
        """Subfields should come from the GmosNorthIfuAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthIfuAcquisitionFields":
        self._alias = alias
        return self


class GmosNorthImagingFields(GraphQLField):
    """GMOS North Imaging mode"""

    @classmethod
    def variant(cls) -> "ImagingVariantFields":
        """Details specific to the type of imaging being performed."""
        return ImagingVariantFields("variant")

    @classmethod
    def filters(cls) -> "GmosNorthImagingFilterFields":
        """The filters (at least one is required) to be used for data collection. How
        they are used depends on the imaging variant configuration."""
        return GmosNorthImagingFilterFields("filters")

    @classmethod
    def initial_filters(cls) -> "GmosNorthImagingFilterFields":
        """Initial GMOS North Filters that were used when creating the imaging mode."""
        return GmosNorthImagingFilterFields("initialFilters")

    bin: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField("bin")
    "GMOS Binning, either explicitly specified in explicitBin or else taken\nfrom the defaultBin. XBinning == YBinning = Binning"
    default_bin: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField(
        "defaultBin"
    )
    "Default GMOS Binning (TWO)."
    explicit_bin: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField(
        "explicitBin"
    )
    "Optional explicitly specified GMOS Binning. If set it overrides the\ndefault."
    amp_read_mode: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField(
        "ampReadMode"
    )
    "GMOS amp read mode, either explicitly specified in explicitAmpReadMode or\nelse taken from the defaultAmpReadMode."
    default_amp_read_mode: "GmosNorthImagingGraphQLField" = (
        GmosNorthImagingGraphQLField("defaultAmpReadMode")
    )
    "Default GmosAmpReadMode (SLOW)."
    explicit_amp_read_mode: "GmosNorthImagingGraphQLField" = (
        GmosNorthImagingGraphQLField("explicitAmpReadMode")
    )
    "Optional explicitly specified GMOS amp read mode. If set it overrides the\ndefault."
    amp_gain: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField("ampGain")
    "GMOS amp read gain, either explicitly specified in explicitAmpGain or else\ntaken from the defaultAmpGain."
    default_amp_gain: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField(
        "defaultAmpGain"
    )
    "Default GMOS amp gain (LOW)."
    explicit_amp_gain: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField(
        "explicitAmpGain"
    )
    "Optional explicitly specified GMOS amp gain.  If set it override the default."
    roi: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField("roi")
    "GMOS ROI, either explicitly specified in explicitRoi or else taken from the\ndefaultRoi."
    default_roi: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField(
        "defaultRoi"
    )
    "Default GMOS ROI (FULL_FRAME)."
    explicit_roi: "GmosNorthImagingGraphQLField" = GmosNorthImagingGraphQLField(
        "explicitRoi"
    )
    "Optional explicitly specified GMOS ROI.  If set it overrides the default."

    def fields(
        self,
        *subfields: Union[
            GmosNorthImagingGraphQLField,
            "GmosNorthImagingFilterFields",
            "ImagingVariantFields",
        ],
    ) -> "GmosNorthImagingFields":
        """Subfields should come from the GmosNorthImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthImagingFields":
        self._alias = alias
        return self


class GmosNorthImagingFilterFields(GraphQLField):
    """Imaging filters combine an actual filter with an exposure time mode."""

    filter_: "GmosNorthImagingFilterGraphQLField" = GmosNorthImagingFilterGraphQLField(
        "filter"
    )

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        return ExposureTimeModeFields("exposureTimeMode")

    def fields(
        self,
        *subfields: Union[GmosNorthImagingFilterGraphQLField, "ExposureTimeModeFields"],
    ) -> "GmosNorthImagingFilterFields":
        """Subfields should come from the GmosNorthImagingFilterFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthImagingFilterFields":
        self._alias = alias
        return self


class GmosNorthLongSlitFields(GraphQLField):
    """GMOS North Long Slit mode"""

    grating: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField("grating")
    "GMOS North Grating"
    filter_: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField("filter")
    "GMOS North Filter"
    fpu: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField("fpu")
    "GMOS North FPU"

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength, either explicitly specified in `explicitCentralWavelength`
        or else taken from the `defaultCentralWavelength`."""
        return WavelengthFields("centralWavelength")

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the science sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    x_bin: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField("xBin")
    "GMOS X-Binning, either explicitly specified in explicitXBin or else taken\nfrom the defaultXBin."
    default_x_bin: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "defaultXBin"
    )
    "Default GMOS X-Binning, calculated from the effective slit size which in\nturn is based on the selected FPU, target source profile and image quality."
    explicit_x_bin: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "explicitXBin"
    )
    "Optional explicitly specified GMOS X-Binning. If set it overrides the\ndefault."
    y_bin: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField("yBin")
    "GMOS Y-Binning, either explicitly specified in explicitYBin or else taken\nfrom the defaultYBin."
    default_y_bin: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "defaultYBin"
    )
    "Default GMOS Y-Binning (TWO)."
    explicit_y_bin: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "explicitYBin"
    )
    "Optional explicitly specified GMOS Y-Binning. If set it overrides the\ndefault."
    amp_read_mode: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "ampReadMode"
    )
    "GMOS amp read mode, either explicitly specified in explicitAmpReadMode or\nelse taken from the defaultAmpReadMode."
    default_amp_read_mode: "GmosNorthLongSlitGraphQLField" = (
        GmosNorthLongSlitGraphQLField("defaultAmpReadMode")
    )
    "Default GmosAmpReadMode (SLOW)."
    explicit_amp_read_mode: "GmosNorthLongSlitGraphQLField" = (
        GmosNorthLongSlitGraphQLField("explicitAmpReadMode")
    )
    "Optional explicitly specified GMOS amp read mode. If set it overrides the\ndefault."
    amp_gain: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField("ampGain")
    "GMOS amp read gain, either explicitly specified in explicitAmpGain or else\ntaken from the defaultAmpGain."
    default_amp_gain: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "defaultAmpGain"
    )
    "Default GMOS amp gain (LOW)."
    explicit_amp_gain: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "explicitAmpGain"
    )
    "Optional explicitly specified GMOS amp gain.  If set it override the default."
    roi: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField("roi")
    "GMOS ROI, either explicitly specified in explicitRoi or else taken from the\ndefaultRoi."
    default_roi: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "defaultRoi"
    )
    "Default GMOS ROI (FULL_FRAME)."
    explicit_roi: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "explicitRoi"
    )
    "Optional explicitly specified GMOS ROI. If set it overrides the default."

    @classmethod
    def wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Wavelength dithers required to fill in the chip gaps. This value is either
        explicitly specified in explicitWavelengthDithers or else taken from
        defaultWavelengthDithers"""
        return WavelengthDitherFields("wavelengthDithers")

    @classmethod
    def default_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Default wavelength dithers, calculated based on the grating dispersion."""
        return WavelengthDitherFields("defaultWavelengthDithers")

    @classmethod
    def explicit_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Optional explicitly specified wavelength dithers.  If set it overrides the
        default."""
        return WavelengthDitherFields("explicitWavelengthDithers")

    @classmethod
    def telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """The telescope configuration at each spatial position the science steps cycle
        through, either explicitly specified in explicitTelescopeConfigs or else
        taken from defaultTelescopeConfigs."""
        return SlitTelescopeConfigsFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Default telescope configurations: three guided positions along the slit."""
        return SlitTelescopeConfigsFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Optional explicitly specified telescope configurations. If set it overrides
        the default."""
        return SlitTelescopeConfigsFields("explicitTelescopeConfigs")

    @classmethod
    def nod_and_shuffle(cls) -> "GmosNodAndShuffleConfigFields":
        """The nod & shuffle option, null when the mode does not nod and shuffle."""
        return GmosNodAndShuffleConfigFields("nodAndShuffle")

    @classmethod
    def acquisition(cls) -> "GmosNorthLongSlitAcquisitionFields":
        """Settings that apply to the acquisition sequence."""
        return GmosNorthLongSlitAcquisitionFields("acquisition")

    initial_grating: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "initialGrating"
    )
    "The grating as it was initially selected.  See the `grating` field for the\ngrating that will be used in the observation."
    initial_filter: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "initialFilter"
    )
    "The filter as it was initially selected (if any).  See the `filter` field\nfor the filter that will be used in the observation."
    initial_fpu: "GmosNorthLongSlitGraphQLField" = GmosNorthLongSlitGraphQLField(
        "initialFpu"
    )
    "The FPU as it was initially selected.  See the `fpu` field for the FPU that\nwill be used in the observation."

    @classmethod
    def initial_central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength as initially selected.  See the `centralWavelength`
        field for the wavelength that will be used in the observation."""
        return WavelengthFields("initialCentralWavelength")

    def fields(
        self,
        *subfields: Union[
            GmosNorthLongSlitGraphQLField,
            "ExposureTimeModeFields",
            "GmosNodAndShuffleConfigFields",
            "GmosNorthLongSlitAcquisitionFields",
            "SlitTelescopeConfigsFields",
            "WavelengthDitherFields",
            "WavelengthFields",
        ],
    ) -> "GmosNorthLongSlitFields":
        """Subfields should come from the GmosNorthLongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthLongSlitFields":
        self._alias = alias
        return self


class GmosNorthLongSlitAcquisitionFields(GraphQLField):
    """Acquisition settings for GMOS North long slit acquisition."""

    filter_: "GmosNorthLongSlitAcquisitionGraphQLField" = (
        GmosNorthLongSlitAcquisitionGraphQLField("filter")
    )
    "The GMOS North filter that will be used in the acquisition sequence.  This will\nbe the `explicitFilter` if specified, but otherwise the `defaultFilter`."
    default_filter: "GmosNorthLongSlitAcquisitionGraphQLField" = (
        GmosNorthLongSlitAcquisitionGraphQLField("defaultFilter")
    )
    "The GMOS Nouth filter that will be used by default, if an explicit acquisition\nfilter was not specified.  The default is calculated as the broadband filter\nclosest in wavelength to the observation's `centralWavelength`."
    explicit_filter: "GmosNorthLongSlitAcquisitionGraphQLField" = (
        GmosNorthLongSlitAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified GMOS North filter to use in acquisition (if any)."
    roi: "GmosNorthLongSlitAcquisitionGraphQLField" = (
        GmosNorthLongSlitAcquisitionGraphQLField("roi")
    )
    "The ROI(s) that will be used for the acquisition sequence.  In the case of a\ncompound ROI such as `CCD2_STAMP`, the first will be used for the imaging step\nand the second for the remainder of the steps."
    default_roi: "GmosNorthLongSlitAcquisitionGraphQLField" = (
        GmosNorthLongSlitAcquisitionGraphQLField("defaultRoi")
    )
    "The acquisition ROI(s) that will be used by default, if an explicit ROI was\nnot specified."
    explicit_roi: "GmosNorthLongSlitAcquisitionGraphQLField" = (
        GmosNorthLongSlitAcquisitionGraphQLField("explicitRoi")
    )
    "An explicitly specified ROI to use in acquisition (if any)."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the acquisition sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    def fields(
        self,
        *subfields: Union[
            GmosNorthLongSlitAcquisitionGraphQLField, "ExposureTimeModeFields"
        ],
    ) -> "GmosNorthLongSlitAcquisitionFields":
        """Subfields should come from the GmosNorthLongSlitAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthLongSlitAcquisitionFields":
        self._alias = alias
        return self


class GmosNorthMosFields(GraphQLField):
    """GMOS North MOS mode"""

    grating: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("grating")
    "GMOS North Grating"
    filter_: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("filter")
    "GMOS North Filter"

    @classmethod
    def custom_mask(cls) -> "GmosCustomMaskFields":
        """The custom mask through which the observation is taken.  Its `attachmentId`
        is null until the mask has been designed, which normally happens in Phase 2."""
        return GmosCustomMaskFields("customMask")

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength."""
        return WavelengthFields("centralWavelength")

    acquisition_type: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "acquisitionType"
    )
    "Whether the acquisition image is taken with the mask in or out the light path."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the science sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    x_bin: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("xBin")
    "GMOS X-Binning, either explicitly specified in explicitXBin or else taken\nfrom the defaultXBin."
    default_x_bin: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("defaultXBin")
    "Default GMOS X-Binning, calculated from the custom mask's slit width, the\ntarget source profile and the image quality."
    explicit_x_bin: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "explicitXBin"
    )
    "Optional explicitly specified GMOS X-Binning. If set it overrides the\ndefault."
    y_bin: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("yBin")
    "GMOS Y-Binning, either explicitly specified in explicitYBin or else taken\nfrom the defaultYBin."
    default_y_bin: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("defaultYBin")
    "Default GMOS Y-Binning, capped at TWO to keep adequate spatial sampling for\nobject identification along the mask."
    explicit_y_bin: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "explicitYBin"
    )
    "Optional explicitly specified GMOS Y-Binning. If set it overrides the\ndefault."
    amp_read_mode: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("ampReadMode")
    "GMOS amp read mode, either explicitly specified in explicitAmpReadMode or\nelse taken from the defaultAmpReadMode."
    default_amp_read_mode: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "defaultAmpReadMode"
    )
    "Default GmosAmpReadMode (SLOW)."
    explicit_amp_read_mode: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "explicitAmpReadMode"
    )
    "Optional explicitly specified GMOS amp read mode. If set it overrides the\ndefault."
    amp_gain: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("ampGain")
    "GMOS amp read gain, either explicitly specified in explicitAmpGain or else\ntaken from the defaultAmpGain."
    default_amp_gain: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "defaultAmpGain"
    )
    "Default GMOS amp gain (LOW)."
    explicit_amp_gain: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "explicitAmpGain"
    )
    "Optional explicitly specified GMOS amp gain.  If set it overrides the default."
    roi: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("roi")
    "GMOS ROI, either explicitly specified in explicitRoi or else taken from the\ndefaultRoi."
    default_roi: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("defaultRoi")
    "Default GMOS ROI (FULL_FRAME)."
    explicit_roi: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField("explicitRoi")
    "Optional explicitly specified GMOS ROI. If set it overrides the default."

    @classmethod
    def wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Wavelength dithers required to fill in the chip gaps. This value is either
        explicitly specified in explicitWavelengthDithers or else taken from
        defaultWavelengthDithers"""
        return WavelengthDitherFields("wavelengthDithers")

    @classmethod
    def default_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Default wavelength dithers, calculated based on the grating dispersion."""
        return WavelengthDitherFields("defaultWavelengthDithers")

    @classmethod
    def explicit_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Optional explicitly specified wavelength dithers.  If set it overrides the
        default."""
        return WavelengthDitherFields("explicitWavelengthDithers")

    @classmethod
    def telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """The telescope configuration at each spatial position the science steps cycle
        through, either explicitly specified in explicitTelescopeConfigs or else
        taken from defaultTelescopeConfigs.  A MOS mask has no single slit to nod
        along, so these are plain offsets rather than slit telescope configurations."""
        return TelescopeConfigSpecFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Default telescope configurations: a single guided position on target."""
        return TelescopeConfigSpecFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Optional explicitly specified telescope configurations. If set it overrides
        the default."""
        return TelescopeConfigSpecFields("explicitTelescopeConfigs")

    initial_grating: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "initialGrating"
    )
    "The grating as it was initially selected.  See the `grating` field for the\ngrating that will be used in the observation."
    initial_filter: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "initialFilter"
    )
    "The filter as it was initially selected (if any).  See the `filter` field\nfor the filter that will be used in the observation."
    initial_slit_width: "GmosNorthMosGraphQLField" = GmosNorthMosGraphQLField(
        "initialSlitWidth"
    )
    "The custom mask slit width as it was initially selected.  See\n`customMask.slitWidth` for the width that will be used in the observation.\nThe mask attachment has no initial counterpart; it is expected to arrive\nafter the mode is created."

    @classmethod
    def initial_central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength as initially selected.  See the `centralWavelength`
        field for the wavelength that will be used in the observation."""
        return WavelengthFields("initialCentralWavelength")

    @classmethod
    def nod_and_shuffle(cls) -> "GmosNodAndShuffleConfigFields":
        """The nod & shuffle option, null when the mode does not nod and shuffle."""
        return GmosNodAndShuffleConfigFields("nodAndShuffle")

    @classmethod
    def acquisition(cls) -> "GmosNorthMosAcquisitionFields":
        """Parameters that override acquisition defaults."""
        return GmosNorthMosAcquisitionFields("acquisition")

    def fields(
        self,
        *subfields: Union[
            GmosNorthMosGraphQLField,
            "ExposureTimeModeFields",
            "GmosCustomMaskFields",
            "GmosNodAndShuffleConfigFields",
            "GmosNorthMosAcquisitionFields",
            "TelescopeConfigSpecFields",
            "WavelengthDitherFields",
            "WavelengthFields",
        ],
    ) -> "GmosNorthMosFields":
        """Subfields should come from the GmosNorthMosFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthMosFields":
        self._alias = alias
        return self


class GmosNorthMosAcquisitionFields(GraphQLField):
    """GMOS North MOS acquisition parameters.  MOS acquisition is always Full Frame"""

    filter_: "GmosNorthMosAcquisitionGraphQLField" = (
        GmosNorthMosAcquisitionGraphQLField("filter")
    )
    "The GMOS North filter that will be used in the acquisition sequence.  This will\nbe the `explicitFilter` if specified, but otherwise the `defaultFilter`."
    default_filter: "GmosNorthMosAcquisitionGraphQLField" = (
        GmosNorthMosAcquisitionGraphQLField("defaultFilter")
    )
    "The GMOS North filter that will be used by default, if an explicit acquisition\nfilter was not specified.  The default is calculated as the broadband filter\nclosest in wavelength to the observation's `centralWavelength`."
    explicit_filter: "GmosNorthMosAcquisitionGraphQLField" = (
        GmosNorthMosAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified GMOS North filter to use in acquisition (if any)."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode for the acquisition sequence.  MOS acquisition must be
        Time & Count."""
        return ExposureTimeModeFields("exposureTimeMode")

    def fields(
        self,
        *subfields: Union[
            GmosNorthMosAcquisitionGraphQLField, "ExposureTimeModeFields"
        ],
    ) -> "GmosNorthMosAcquisitionFields":
        """Subfields should come from the GmosNorthMosAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthMosAcquisitionFields":
        self._alias = alias
        return self


class GmosNorthStaticFields(GraphQLField):
    """Unchanging (over the course of the sequence) configuration values"""

    stage_mode: "GmosNorthStaticGraphQLField" = GmosNorthStaticGraphQLField("stageMode")
    "Stage mode"
    detector: "GmosNorthStaticGraphQLField" = GmosNorthStaticGraphQLField("detector")
    "Detector in use (always HAMAMATSU for recent and new observations)"
    mos_pre_imaging: "GmosNorthStaticGraphQLField" = GmosNorthStaticGraphQLField(
        "mosPreImaging"
    )
    "Is MOS Pre-Imaging Observation"

    @classmethod
    def nod_and_shuffle(cls) -> "GmosNodAndShuffleFields":
        """Nod & shuffle configuration, null when the observation does not nod and
        shuffle."""
        return GmosNodAndShuffleFields("nodAndShuffle")

    def fields(
        self, *subfields: Union[GmosNorthStaticGraphQLField, "GmosNodAndShuffleFields"]
    ) -> "GmosNorthStaticFields":
        """Subfields should come from the GmosNorthStaticFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthStaticFields":
        self._alias = alias
        return self


class GmosNorthStepFields(GraphQLField):
    """GmosNorth step with potential breakpoint"""

    @classmethod
    def instrument_config(cls) -> "GmosNorthDynamicFields":
        """Instrument configuration for this step"""
        return GmosNorthDynamicFields("instrumentConfig")

    id: "GmosNorthStepGraphQLField" = GmosNorthStepGraphQLField("id")
    "Step id"
    breakpoint: "GmosNorthStepGraphQLField" = GmosNorthStepGraphQLField("breakpoint")
    "Whether to pause before the execution of this step"

    @classmethod
    def step_config(cls) -> "StepConfigInterface":
        """The sequence step itself"""
        return StepConfigInterface("stepConfig")

    @classmethod
    def telescope_config(cls) -> "TelescopeConfigFields":
        """The telescope configuration at this step."""
        return TelescopeConfigFields("telescopeConfig")

    @classmethod
    def estimate(cls) -> "StepEstimateFields":
        """Time estimate for this step's execution"""
        return StepEstimateFields("estimate")

    observe_class: "GmosNorthStepGraphQLField" = GmosNorthStepGraphQLField(
        "observeClass"
    )
    "Observe class for this step"

    def fields(
        self,
        *subfields: Union[
            GmosNorthStepGraphQLField,
            "GmosNorthDynamicFields",
            "StepConfigInterface",
            "StepEstimateFields",
            "TelescopeConfigFields",
        ],
    ) -> "GmosNorthStepFields":
        """Subfields should come from the GmosNorthStepFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosNorthStepFields":
        self._alias = alias
        return self


class GmosSouthAtomFields(GraphQLField):
    """GmosSouth atom, a collection of steps that should be executed in their entirety"""

    id: "GmosSouthAtomGraphQLField" = GmosSouthAtomGraphQLField("id")
    "Atom id"
    description: "GmosSouthAtomGraphQLField" = GmosSouthAtomGraphQLField("description")
    "Optional description of the atom."
    observe_class: "GmosSouthAtomGraphQLField" = GmosSouthAtomGraphQLField(
        "observeClass"
    )
    "Observe class for this atom as a whole (combined observe class for each of\nits steps)."

    @classmethod
    def steps(cls) -> "GmosSouthStepFields":
        """Individual steps that comprise the atom"""
        return GmosSouthStepFields("steps")

    def fields(
        self, *subfields: Union[GmosSouthAtomGraphQLField, "GmosSouthStepFields"]
    ) -> "GmosSouthAtomFields":
        """Subfields should come from the GmosSouthAtomFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthAtomFields":
        self._alias = alias
        return self


class GmosSouthDynamicFields(GraphQLField):
    """GMOS South dynamic step configuration"""

    @classmethod
    def exposure(cls) -> "TimeSpanFields":
        """GMOS exposure time"""
        return TimeSpanFields("exposure")

    @classmethod
    def readout(cls) -> "GmosCcdModeFields":
        """GMOS CCD Readout"""
        return GmosCcdModeFields("readout")

    dtax: "GmosSouthDynamicGraphQLField" = GmosSouthDynamicGraphQLField("dtax")
    "GMOS detector x offset"
    roi: "GmosSouthDynamicGraphQLField" = GmosSouthDynamicGraphQLField("roi")
    "GMOS region of interest"

    @classmethod
    def grating_config(cls) -> "GmosSouthGratingConfigFields":
        """GMOS South grating"""
        return GmosSouthGratingConfigFields("gratingConfig")

    filter_: "GmosSouthDynamicGraphQLField" = GmosSouthDynamicGraphQLField("filter")
    "GMOS South filter"

    @classmethod
    def fpu(cls) -> "GmosSouthFpuFields":
        """GMOS South FPU"""
        return GmosSouthFpuFields("fpu")

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """Central wavelength, which is taken from the grating (if defined) or else
        from the filter (if defined)."""
        return WavelengthFields("centralWavelength")

    def fields(
        self,
        *subfields: Union[
            GmosSouthDynamicGraphQLField,
            "GmosCcdModeFields",
            "GmosSouthFpuFields",
            "GmosSouthGratingConfigFields",
            "TimeSpanFields",
            "WavelengthFields",
        ],
    ) -> "GmosSouthDynamicFields":
        """Subfields should come from the GmosSouthDynamicFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthDynamicFields":
        self._alias = alias
        return self


class GmosSouthExecutionConfigFields(GraphQLField):
    """GMOS South Execution Config"""

    @classmethod
    def static(cls) -> "GmosSouthStaticFields":
        """GMOS South static configuration"""
        return GmosSouthStaticFields("static")

    @classmethod
    def acquisition(cls) -> "GmosSouthExecutionSequenceFields":
        """GMOS South acquisition execution sequence."""
        return GmosSouthExecutionSequenceFields("acquisition")

    @classmethod
    def science(cls) -> "GmosSouthExecutionSequenceFields":
        """GMOS South science execution"""
        return GmosSouthExecutionSequenceFields("science")

    def fields(
        self,
        *subfields: Union[
            GmosSouthExecutionConfigGraphQLField,
            "GmosSouthExecutionSequenceFields",
            "GmosSouthStaticFields",
        ],
    ) -> "GmosSouthExecutionConfigFields":
        """Subfields should come from the GmosSouthExecutionConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthExecutionConfigFields":
        self._alias = alias
        return self


class GmosSouthExecutionSequenceFields(GraphQLField):
    """Next atom to execute and potential future atoms."""

    @classmethod
    def next_atom(cls) -> "GmosSouthAtomFields":
        """Next atom to execute."""
        return GmosSouthAtomFields("nextAtom")

    @classmethod
    def possible_future(cls) -> "GmosSouthAtomFields":
        """(Prefix of the) remaining atoms to execute, if any."""
        return GmosSouthAtomFields("possibleFuture")

    has_more: "GmosSouthExecutionSequenceGraphQLField" = (
        GmosSouthExecutionSequenceGraphQLField("hasMore")
    )
    "Whether there are more anticipated atoms than those that appear in\n'possibleFuture'."

    def fields(
        self,
        *subfields: Union[
            GmosSouthExecutionSequenceGraphQLField, "GmosSouthAtomFields"
        ],
    ) -> "GmosSouthExecutionSequenceFields":
        """Subfields should come from the GmosSouthExecutionSequenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthExecutionSequenceFields":
        self._alias = alias
        return self


class GmosSouthFpuFields(GraphQLField):
    """GMOS South FPU option, either builtin or custom mask"""

    @classmethod
    def custom_mask(cls) -> "GmosCustomMaskFields":
        """The custom mask, if in use"""
        return GmosCustomMaskFields("customMask")

    builtin: "GmosSouthFpuGraphQLField" = GmosSouthFpuGraphQLField("builtin")
    "GMOS South builtin FPU, if in use"

    def fields(
        self, *subfields: Union[GmosSouthFpuGraphQLField, "GmosCustomMaskFields"]
    ) -> "GmosSouthFpuFields":
        """Subfields should come from the GmosSouthFpuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthFpuFields":
        self._alias = alias
        return self


class GmosSouthGratingConfigFields(GraphQLField):
    """GMOS South Grating Configuration"""

    grating: "GmosSouthGratingConfigGraphQLField" = GmosSouthGratingConfigGraphQLField(
        "grating"
    )
    "GMOS South Grating"
    order: "GmosSouthGratingConfigGraphQLField" = GmosSouthGratingConfigGraphQLField(
        "order"
    )
    "GMOS grating order"

    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        """Grating wavelength"""
        return WavelengthFields("wavelength")

    def fields(
        self, *subfields: Union[GmosSouthGratingConfigGraphQLField, "WavelengthFields"]
    ) -> "GmosSouthGratingConfigFields":
        """Subfields should come from the GmosSouthGratingConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthGratingConfigFields":
        self._alias = alias
        return self


class GmosSouthIfuFields(GraphQLField):
    """GMOS South IFU mode.  This is GMOS long slit with the slit replaced by one of the
    IFU apertures, so the science sequence is generated the same way.  What differs
    is that the IFU samples a field rather than a slit: it reads out unbinned, it
    dithers within its field instead of nodding along a slit, and it carries the
    sampling geometry the ITC integrates over."""

    grating: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("grating")
    "GMOS South Grating"
    filter_: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("filter")
    "GMOS South Filter"
    fpu: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("fpu")
    "The IFU aperture through which the observation is taken."

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength."""
        return WavelengthFields("centralWavelength")

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the science sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    @classmethod
    def ifu_analysis(cls) -> "GmosIfuAnalysisFields":
        """How the ITC samples the IFU field, either explicitly specified in
        explicitIfuAnalysis or else taken from defaultIfuAnalysis."""
        return GmosIfuAnalysisFields("ifuAnalysis")

    @classmethod
    def default_ifu_analysis(cls) -> "GmosIfuAnalysisFields":
        """Default IFU sampling: the single element on the field centre, which is where a
        centred target sits."""
        return GmosIfuAnalysisFields("defaultIfuAnalysis")

    @classmethod
    def explicit_ifu_analysis(cls) -> "GmosIfuAnalysisFields":
        """Optional explicitly specified IFU sampling.  If set it overrides the default."""
        return GmosIfuAnalysisFields("explicitIfuAnalysis")

    x_bin: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("xBin")
    "GMOS X-Binning, either explicitly specified in explicitXBin or else taken\nfrom the defaultXBin."
    default_x_bin: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("defaultXBin")
    "Default GMOS X-Binning (ONE).  The IFU fibre traces blend together on the\ndetector if it is binned, so the default is unbinned."
    explicit_x_bin: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField(
        "explicitXBin"
    )
    "Optional explicitly specified GMOS X-Binning. If set it overrides the\ndefault."
    y_bin: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("yBin")
    "GMOS Y-Binning, either explicitly specified in explicitYBin or else taken\nfrom the defaultYBin."
    default_y_bin: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("defaultYBin")
    "Default GMOS Y-Binning (ONE).  See `defaultXBin`."
    explicit_y_bin: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField(
        "explicitYBin"
    )
    "Optional explicitly specified GMOS Y-Binning. If set it overrides the\ndefault."
    amp_read_mode: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("ampReadMode")
    "GMOS amp read mode, either explicitly specified in explicitAmpReadMode or\nelse taken from the defaultAmpReadMode."
    default_amp_read_mode: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField(
        "defaultAmpReadMode"
    )
    "Default GmosAmpReadMode (SLOW)."
    explicit_amp_read_mode: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField(
        "explicitAmpReadMode"
    )
    "Optional explicitly specified GMOS amp read mode. If set it overrides the\ndefault."
    amp_gain: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("ampGain")
    "GMOS amp read gain, either explicitly specified in explicitAmpGain or else\ntaken from the defaultAmpGain."
    default_amp_gain: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField(
        "defaultAmpGain"
    )
    "Default GMOS amp gain (LOW)."
    explicit_amp_gain: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField(
        "explicitAmpGain"
    )
    "Optional explicitly specified GMOS amp gain.  If set it overrides the default."
    roi: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("roi")
    "GMOS ROI, either explicitly specified in explicitRoi or else taken from the\ndefaultRoi."
    default_roi: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("defaultRoi")
    "Default GMOS ROI (FULL_FRAME)."
    explicit_roi: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("explicitRoi")
    "Optional explicitly specified GMOS ROI. If set it overrides the default."

    @classmethod
    def wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Wavelength dithers required to fill in the chip gaps. This value is either
        explicitly specified in explicitWavelengthDithers or else taken from
        defaultWavelengthDithers"""
        return WavelengthDitherFields("wavelengthDithers")

    @classmethod
    def default_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Default wavelength dithers, calculated based on the grating dispersion."""
        return WavelengthDitherFields("defaultWavelengthDithers")

    @classmethod
    def explicit_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Optional explicitly specified wavelength dithers.  If set it overrides the
        default."""
        return WavelengthDitherFields("explicitWavelengthDithers")

    @classmethod
    def telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """The telescope configuration at each spatial position the science steps cycle
        through, either explicitly specified in explicitTelescopeConfigs or else
        taken from defaultTelescopeConfigs.  The IFU has no slit to nod along, so
        these are plain offsets rather than slit telescope configurations."""
        return TelescopeConfigSpecFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Default telescope configurations: a single guided position on target.  The
        IFU has a dedicated sky field, so it does not nod for background."""
        return TelescopeConfigSpecFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Optional explicitly specified telescope configurations. If set it overrides
        the default."""
        return TelescopeConfigSpecFields("explicitTelescopeConfigs")

    initial_grating: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField(
        "initialGrating"
    )
    "The grating as it was initially selected.  See the `grating` field for the\ngrating that will be used in the observation."
    initial_filter: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField(
        "initialFilter"
    )
    "The filter as it was initially selected (if any).  See the `filter` field\nfor the filter that will be used in the observation."
    initial_fpu: "GmosSouthIfuGraphQLField" = GmosSouthIfuGraphQLField("initialFpu")
    "The IFU aperture as it was initially selected.  See the `fpu` field for the\naperture that will be used in the observation."

    @classmethod
    def initial_central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength as initially selected.  See the `centralWavelength`
        field for the wavelength that will be used in the observation."""
        return WavelengthFields("initialCentralWavelength")

    @classmethod
    def nod_and_shuffle(cls) -> "GmosNodAndShuffleConfigFields":
        """The nod & shuffle option, null when the mode does not nod and shuffle."""
        return GmosNodAndShuffleConfigFields("nodAndShuffle")

    @classmethod
    def acquisition(cls) -> "GmosSouthIfuAcquisitionFields":
        """Parameters that override acquisition defaults."""
        return GmosSouthIfuAcquisitionFields("acquisition")

    def fields(
        self,
        *subfields: Union[
            GmosSouthIfuGraphQLField,
            "ExposureTimeModeFields",
            "GmosIfuAnalysisFields",
            "GmosNodAndShuffleConfigFields",
            "GmosSouthIfuAcquisitionFields",
            "TelescopeConfigSpecFields",
            "WavelengthDitherFields",
            "WavelengthFields",
        ],
    ) -> "GmosSouthIfuFields":
        """Subfields should come from the GmosSouthIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthIfuFields":
        self._alias = alias
        return self


class GmosSouthIfuAcquisitionFields(GraphQLField):
    """GMOS South IFU acquisition parameters.  The IFU acquires through the mirror with
    the field imaged full frame, so there is no ROI to configure."""

    filter_: "GmosSouthIfuAcquisitionGraphQLField" = (
        GmosSouthIfuAcquisitionGraphQLField("filter")
    )
    "The GMOS South filter that will be used in the acquisition sequence.  This will\nbe the `explicitFilter` if specified, but otherwise the `defaultFilter`."
    default_filter: "GmosSouthIfuAcquisitionGraphQLField" = (
        GmosSouthIfuAcquisitionGraphQLField("defaultFilter")
    )
    "The GMOS South filter that will be used by default, if an explicit acquisition\nfilter was not specified.  The default is calculated as the broadband filter\nclosest in wavelength to the observation's `centralWavelength`."
    explicit_filter: "GmosSouthIfuAcquisitionGraphQLField" = (
        GmosSouthIfuAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified GMOS South filter to use in acquisition (if any)."
    roi: "GmosSouthIfuAcquisitionGraphQLField" = GmosSouthIfuAcquisitionGraphQLField(
        "roi"
    )
    "The ROIs that will be used for the acquisition sequence.  The first is used for the imaging\nstep and the second for the steps taken through the IFU.  This will be the `explicitRoi` if\nspecified, but otherwise the `defaultRoi`."
    default_roi: "GmosSouthIfuAcquisitionGraphQLField" = (
        GmosSouthIfuAcquisitionGraphQLField("defaultRoi")
    )
    "The acquisition ROIs that will be used by default, if an explicit ROI was not specified."
    explicit_roi: "GmosSouthIfuAcquisitionGraphQLField" = (
        GmosSouthIfuAcquisitionGraphQLField("explicitRoi")
    )
    "An explicitly specified acquisition ROI (if any)."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode for the acquisition sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    def fields(
        self,
        *subfields: Union[
            GmosSouthIfuAcquisitionGraphQLField, "ExposureTimeModeFields"
        ],
    ) -> "GmosSouthIfuAcquisitionFields":
        """Subfields should come from the GmosSouthIfuAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthIfuAcquisitionFields":
        self._alias = alias
        return self


class GmosSouthImagingFields(GraphQLField):
    """GMOS South Imaging mode"""

    @classmethod
    def variant(cls) -> "ImagingVariantFields":
        """Details specific to the type of imaging being performed."""
        return ImagingVariantFields("variant")

    @classmethod
    def filters(cls) -> "GmosSouthImagingFilterFields":
        """The filters (at least one is required) to be used for data collection. How
        they are used depends on the imaging variant configuration."""
        return GmosSouthImagingFilterFields("filters")

    @classmethod
    def initial_filters(cls) -> "GmosSouthImagingFilterFields":
        """Initial GMOS North Filters that were used when creating the imaging mode."""
        return GmosSouthImagingFilterFields("initialFilters")

    bin: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField("bin")
    "GMOS Binning, either explicitly specified in explicitBin or else taken\nfrom the defaultBin. XBinning == YBinning = Binning"
    default_bin: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField(
        "defaultBin"
    )
    "Default GMOS Binning (TWO)."
    explicit_bin: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField(
        "explicitBin"
    )
    "Optional explicitly specified GMOS Binning. If set it overrides the\ndefault."
    amp_read_mode: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField(
        "ampReadMode"
    )
    "GMOS amp read mode, either explicitly specified in explicitAmpReadMode or\nelse taken from the defaultAmpReadMode."
    default_amp_read_mode: "GmosSouthImagingGraphQLField" = (
        GmosSouthImagingGraphQLField("defaultAmpReadMode")
    )
    "Default GmosAmpReadMode (SLOW)."
    explicit_amp_read_mode: "GmosSouthImagingGraphQLField" = (
        GmosSouthImagingGraphQLField("explicitAmpReadMode")
    )
    "Optional explicitly specified GMOS amp read mode. If set it overrides the\ndefault."
    amp_gain: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField("ampGain")
    "GMOS amp read gain, either explicitly specified in explicitAmpGain or else\ntaken from the defaultAmpGain."
    default_amp_gain: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField(
        "defaultAmpGain"
    )
    "Default GMOS amp gain (LOW)."
    explicit_amp_gain: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField(
        "explicitAmpGain"
    )
    "Optional explicitly specified GMOS amp gain.  If set it override the default."
    roi: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField("roi")
    "GMOS ROI, either explicitly specified in explicitRoi or else taken from the\ndefaultRoi."
    default_roi: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField(
        "defaultRoi"
    )
    "Default GMOS ROI (FULL_FRAME)."
    explicit_roi: "GmosSouthImagingGraphQLField" = GmosSouthImagingGraphQLField(
        "explicitRoi"
    )
    "Optional explicitly specified GMOS ROI.  If set it overrides the default."

    def fields(
        self,
        *subfields: Union[
            GmosSouthImagingGraphQLField,
            "GmosSouthImagingFilterFields",
            "ImagingVariantFields",
        ],
    ) -> "GmosSouthImagingFields":
        """Subfields should come from the GmosSouthImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthImagingFields":
        self._alias = alias
        return self


class GmosSouthImagingFilterFields(GraphQLField):
    """Imaging filters combine an actual filter with an exposure time mode."""

    filter_: "GmosSouthImagingFilterGraphQLField" = GmosSouthImagingFilterGraphQLField(
        "filter"
    )

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        return ExposureTimeModeFields("exposureTimeMode")

    def fields(
        self,
        *subfields: Union[GmosSouthImagingFilterGraphQLField, "ExposureTimeModeFields"],
    ) -> "GmosSouthImagingFilterFields":
        """Subfields should come from the GmosSouthImagingFilterFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthImagingFilterFields":
        self._alias = alias
        return self


class GmosSouthLongSlitFields(GraphQLField):
    """GMOS South Long Slit mode"""

    grating: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField("grating")
    "GMOS South Grating"
    filter_: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField("filter")
    "GMOS South Filter"
    fpu: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField("fpu")
    "GMOS South FPU"

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength, either explicitly specified in `explicitCentralWavelength`
        or else taken from the `defaultCentralWavelength`."""
        return WavelengthFields("centralWavelength")

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the science sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    x_bin: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField("xBin")
    "GMOS X-Binning, either explicitly specified in explicitXBin or else taken\nfrom the defaultXBin."
    default_x_bin: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "defaultXBin"
    )
    "Default GMOS X-Binning, calculated from the effective slit size which in\nturn is based on the selected FPU, target source profile and image quality."
    explicit_x_bin: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "explicitXBin"
    )
    "Optional explicitly specified GMOS X-Binning. If set it overrides the\ndefault."
    y_bin: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField("yBin")
    "GMOS Y-Binning, either explicitly specified in explicitYBin or else taken\nfrom the defaultYBin."
    default_y_bin: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "defaultYBin"
    )
    "Default GMOS Y-Binning (TWO)."
    explicit_y_bin: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "explicitYBin"
    )
    "Optional explicitly specified GMOS Y-Binning. If set it overrides the\ndefault."
    amp_read_mode: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "ampReadMode"
    )
    "GMOS amp read mode, either explicitly specified in explicitAmpReadMode or\nelse taken from the defaultAmpReadMode."
    default_amp_read_mode: "GmosSouthLongSlitGraphQLField" = (
        GmosSouthLongSlitGraphQLField("defaultAmpReadMode")
    )
    "Default GmosAmpReadMode (SLOW)."
    explicit_amp_read_mode: "GmosSouthLongSlitGraphQLField" = (
        GmosSouthLongSlitGraphQLField("explicitAmpReadMode")
    )
    "Optional explicitly specified GMOS amp read mode. If set it overrides the\ndefault."
    amp_gain: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField("ampGain")
    "GMOS amp read gain, either explicitly specified in explicitAmpGain or else\ntaken from the defaultAmpGain."
    default_amp_gain: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "defaultAmpGain"
    )
    "Default GMOS amp gain (LOW)."
    explicit_amp_gain: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "explicitAmpGain"
    )
    "Optional explicitly specified GMOS amp gain.  If set it override the default."
    roi: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField("roi")
    "GMOS ROI, either explicitly specified in explicitRoi or else taken from the\ndefaultRoi."
    default_roi: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "defaultRoi"
    )
    "Default GMOS ROI (FULL_FRAME)."
    explicit_roi: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "explicitRoi"
    )
    "Optional explicitly specified GMOS ROI. If set it overrides the default."

    @classmethod
    def wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Wavelength dithers required to fill in the chip gaps. This value is either
        explicitly specified in explicitWavelengthDithers or else taken from
        defaultWavelengthDithers"""
        return WavelengthDitherFields("wavelengthDithers")

    @classmethod
    def default_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Default wavelength dithers, calculated based on the grating dispersion."""
        return WavelengthDitherFields("defaultWavelengthDithers")

    @classmethod
    def explicit_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Optional explicitly specified wavelength dithers.  If set it overrides the
        default."""
        return WavelengthDitherFields("explicitWavelengthDithers")

    @classmethod
    def telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """The telescope configuration at each spatial position the science steps cycle
        through, either explicitly specified in explicitTelescopeConfigs or else
        taken from defaultTelescopeConfigs."""
        return SlitTelescopeConfigsFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Default telescope configurations: three guided positions along the slit."""
        return SlitTelescopeConfigsFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Optional explicitly specified telescope configurations. If set it overrides
        the default."""
        return SlitTelescopeConfigsFields("explicitTelescopeConfigs")

    @classmethod
    def nod_and_shuffle(cls) -> "GmosNodAndShuffleConfigFields":
        """The nod & shuffle option, null when the mode does not nod and shuffle."""
        return GmosNodAndShuffleConfigFields("nodAndShuffle")

    @classmethod
    def acquisition(cls) -> "GmosSouthLongSlitAcquisitionFields":
        """Settings that apply to the acquisition sequence."""
        return GmosSouthLongSlitAcquisitionFields("acquisition")

    initial_grating: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "initialGrating"
    )
    "The grating as it was initially selected.  See the `grating` field for the\ngrating that will be used in the observation."
    initial_filter: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "initialFilter"
    )
    "The filter as it was initially selected (if any).  See the `filter` field\nfor the filter that will be used in the observation."
    initial_fpu: "GmosSouthLongSlitGraphQLField" = GmosSouthLongSlitGraphQLField(
        "initialFpu"
    )
    "The FPU as it was initially selected.  See the `fpu` field for the FPU that\nwill be used in the observation."

    @classmethod
    def initial_central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength as initially selected.  See the `centralWavelength`
        field for the wavelength that will be used in the observation."""
        return WavelengthFields("initialCentralWavelength")

    def fields(
        self,
        *subfields: Union[
            GmosSouthLongSlitGraphQLField,
            "ExposureTimeModeFields",
            "GmosNodAndShuffleConfigFields",
            "GmosSouthLongSlitAcquisitionFields",
            "SlitTelescopeConfigsFields",
            "WavelengthDitherFields",
            "WavelengthFields",
        ],
    ) -> "GmosSouthLongSlitFields":
        """Subfields should come from the GmosSouthLongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthLongSlitFields":
        self._alias = alias
        return self


class GmosSouthLongSlitAcquisitionFields(GraphQLField):
    """Acquisition settings for GMOS South long slit acquisition."""

    filter_: "GmosSouthLongSlitAcquisitionGraphQLField" = (
        GmosSouthLongSlitAcquisitionGraphQLField("filter")
    )
    "The GMOS South filter that will be used in the acquisition sequence.  This will\nbe the `explicitFilter` if specified, but otherwise the `defaultFilter`."
    default_filter: "GmosSouthLongSlitAcquisitionGraphQLField" = (
        GmosSouthLongSlitAcquisitionGraphQLField("defaultFilter")
    )
    "The GMOS South filter that will be used by default, if an explicit acquisition\nfilter was not specified.  The default is calculated as the broadband filter\nclosest in wavelength to the observation's `centralWavelength`."
    explicit_filter: "GmosSouthLongSlitAcquisitionGraphQLField" = (
        GmosSouthLongSlitAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified GMOS South filter to use in acquisition (if any)."
    roi: "GmosSouthLongSlitAcquisitionGraphQLField" = (
        GmosSouthLongSlitAcquisitionGraphQLField("roi")
    )
    "The ROI(s) that will be used for the acquisition sequence.  In the case of a\ncompound ROI such as `CCD2_STAMP`, the first will be used for the imaging step\nand the second for the remainder of the steps."
    default_roi: "GmosSouthLongSlitAcquisitionGraphQLField" = (
        GmosSouthLongSlitAcquisitionGraphQLField("defaultRoi")
    )
    "The acquisition ROI(s) that will be used by default, if an explicit ROI was\nnot specified."
    explicit_roi: "GmosSouthLongSlitAcquisitionGraphQLField" = (
        GmosSouthLongSlitAcquisitionGraphQLField("explicitRoi")
    )
    "An explicitly specified ROI to use in acquisition (if any)."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the acquisition sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    def fields(
        self,
        *subfields: Union[
            GmosSouthLongSlitAcquisitionGraphQLField, "ExposureTimeModeFields"
        ],
    ) -> "GmosSouthLongSlitAcquisitionFields":
        """Subfields should come from the GmosSouthLongSlitAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthLongSlitAcquisitionFields":
        self._alias = alias
        return self


class GmosSouthMosFields(GraphQLField):
    """GMOS South MOS mode"""

    grating: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("grating")
    "GMOS South Grating"
    filter_: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("filter")
    "GMOS South Filter"

    @classmethod
    def custom_mask(cls) -> "GmosCustomMaskFields":
        """The custom mask through which the observation is taken.  Its `attachmentId`
        is null until the mask has been designed, which normally happens in Phase 2."""
        return GmosCustomMaskFields("customMask")

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength."""
        return WavelengthFields("centralWavelength")

    acquisition_type: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "acquisitionType"
    )
    "Whether the acquisition image is taken with the mask in or out the light path."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the science sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    x_bin: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("xBin")
    "GMOS X-Binning, either explicitly specified in explicitXBin or else taken\nfrom the defaultXBin."
    default_x_bin: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("defaultXBin")
    "Default GMOS X-Binning, calculated from the custom mask's slit width, the\ntarget source profile and the image quality."
    explicit_x_bin: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "explicitXBin"
    )
    "Optional explicitly specified GMOS X-Binning. If set it overrides the\ndefault."
    y_bin: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("yBin")
    "GMOS Y-Binning, either explicitly specified in explicitYBin or else taken\nfrom the defaultYBin."
    default_y_bin: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("defaultYBin")
    "Default GMOS Y-Binning, capped at TWO to keep adequate spatial sampling for\nobject identification along the mask."
    explicit_y_bin: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "explicitYBin"
    )
    "Optional explicitly specified GMOS Y-Binning. If set it overrides the\ndefault."
    amp_read_mode: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("ampReadMode")
    "GMOS amp read mode, either explicitly specified in explicitAmpReadMode or\nelse taken from the defaultAmpReadMode."
    default_amp_read_mode: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "defaultAmpReadMode"
    )
    "Default GmosAmpReadMode (SLOW)."
    explicit_amp_read_mode: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "explicitAmpReadMode"
    )
    "Optional explicitly specified GMOS amp read mode. If set it overrides the\ndefault."
    amp_gain: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("ampGain")
    "GMOS amp read gain, either explicitly specified in explicitAmpGain or else\ntaken from the defaultAmpGain."
    default_amp_gain: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "defaultAmpGain"
    )
    "Default GMOS amp gain (LOW)."
    explicit_amp_gain: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "explicitAmpGain"
    )
    "Optional explicitly specified GMOS amp gain.  If set it overrides the default."
    roi: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("roi")
    "GMOS ROI, either explicitly specified in explicitRoi or else taken from the\ndefaultRoi."
    default_roi: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("defaultRoi")
    "Default GMOS ROI (FULL_FRAME)."
    explicit_roi: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField("explicitRoi")
    "Optional explicitly specified GMOS ROI. If set it overrides the default."

    @classmethod
    def wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Wavelength dithers required to fill in the chip gaps. This value is either
        explicitly specified in explicitWavelengthDithers or else taken from
        defaultWavelengthDithers"""
        return WavelengthDitherFields("wavelengthDithers")

    @classmethod
    def default_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Default wavelength dithers, calculated based on the grating dispersion."""
        return WavelengthDitherFields("defaultWavelengthDithers")

    @classmethod
    def explicit_wavelength_dithers(cls) -> "WavelengthDitherFields":
        """Optional explicitly specified wavelength dithers.  If set it overrides the
        default."""
        return WavelengthDitherFields("explicitWavelengthDithers")

    @classmethod
    def telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """The telescope configuration at each spatial position the science steps cycle
        through, either explicitly specified in explicitTelescopeConfigs or else
        taken from defaultTelescopeConfigs.  A MOS mask has no single slit to nod
        along, so these are plain offsets rather than slit telescope configurations."""
        return TelescopeConfigSpecFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Default telescope configurations: a single guided position on target."""
        return TelescopeConfigSpecFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Optional explicitly specified telescope configurations. If set it overrides
        the default."""
        return TelescopeConfigSpecFields("explicitTelescopeConfigs")

    initial_grating: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "initialGrating"
    )
    "The grating as it was initially selected.  See the `grating` field for the\ngrating that will be used in the observation."
    initial_filter: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "initialFilter"
    )
    "The filter as it was initially selected (if any).  See the `filter` field\nfor the filter that will be used in the observation."
    initial_slit_width: "GmosSouthMosGraphQLField" = GmosSouthMosGraphQLField(
        "initialSlitWidth"
    )
    "The custom mask slit width as it was initially selected.  See\n`customMask.slitWidth` for the width that will be used in the observation.\nThe mask attachment has no initial counterpart; it is expected to arrive\nafter the mode is created."

    @classmethod
    def initial_central_wavelength(cls) -> "WavelengthFields":
        """The central wavelength as initially selected.  See the `centralWavelength`
        field for the wavelength that will be used in the observation."""
        return WavelengthFields("initialCentralWavelength")

    @classmethod
    def nod_and_shuffle(cls) -> "GmosNodAndShuffleConfigFields":
        """The nod & shuffle option, null when the mode does not nod and shuffle."""
        return GmosNodAndShuffleConfigFields("nodAndShuffle")

    @classmethod
    def acquisition(cls) -> "GmosSouthMosAcquisitionFields":
        """Parameters that override acquisition defaults."""
        return GmosSouthMosAcquisitionFields("acquisition")

    def fields(
        self,
        *subfields: Union[
            GmosSouthMosGraphQLField,
            "ExposureTimeModeFields",
            "GmosCustomMaskFields",
            "GmosNodAndShuffleConfigFields",
            "GmosSouthMosAcquisitionFields",
            "TelescopeConfigSpecFields",
            "WavelengthDitherFields",
            "WavelengthFields",
        ],
    ) -> "GmosSouthMosFields":
        """Subfields should come from the GmosSouthMosFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthMosFields":
        self._alias = alias
        return self


class GmosSouthMosAcquisitionFields(GraphQLField):
    """GMOS South MOS acquisition parameters.  MOS acquisition is always Full Frame,
    so there is no ROI to configure (unlike long slit)."""

    filter_: "GmosSouthMosAcquisitionGraphQLField" = (
        GmosSouthMosAcquisitionGraphQLField("filter")
    )
    "The GMOS South filter that will be used in the acquisition sequence.  This will\nbe the `explicitFilter` if specified, but otherwise the `defaultFilter`."
    default_filter: "GmosSouthMosAcquisitionGraphQLField" = (
        GmosSouthMosAcquisitionGraphQLField("defaultFilter")
    )
    "The GMOS South filter that will be used by default, if an explicit acquisition\nfilter was not specified.  The default is calculated as the broadband filter\nclosest in wavelength to the observation's `centralWavelength`."
    explicit_filter: "GmosSouthMosAcquisitionGraphQLField" = (
        GmosSouthMosAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified GMOS South filter to use in acquisition (if any)."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode for the acquisition sequence.  MOS acquisition must be
        Time & Count; there is no acquisition ITC pass to solve a signal-to-noise one."""
        return ExposureTimeModeFields("exposureTimeMode")

    def fields(
        self,
        *subfields: Union[
            GmosSouthMosAcquisitionGraphQLField, "ExposureTimeModeFields"
        ],
    ) -> "GmosSouthMosAcquisitionFields":
        """Subfields should come from the GmosSouthMosAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthMosAcquisitionFields":
        self._alias = alias
        return self


class GmosSouthStaticFields(GraphQLField):
    """Unchanging (over the course of the sequence) configuration values"""

    stage_mode: "GmosSouthStaticGraphQLField" = GmosSouthStaticGraphQLField("stageMode")
    "Stage mode"
    detector: "GmosSouthStaticGraphQLField" = GmosSouthStaticGraphQLField("detector")
    "Detector in use (always HAMAMATSU for recent and new observations)"
    mos_pre_imaging: "GmosSouthStaticGraphQLField" = GmosSouthStaticGraphQLField(
        "mosPreImaging"
    )
    "Is MOS Pre-Imaging Observation"

    @classmethod
    def nod_and_shuffle(cls) -> "GmosNodAndShuffleFields":
        """Nod & shuffle configuration, null when the observation does not nod and
        shuffle."""
        return GmosNodAndShuffleFields("nodAndShuffle")

    def fields(
        self, *subfields: Union[GmosSouthStaticGraphQLField, "GmosNodAndShuffleFields"]
    ) -> "GmosSouthStaticFields":
        """Subfields should come from the GmosSouthStaticFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthStaticFields":
        self._alias = alias
        return self


class GmosSouthStepFields(GraphQLField):
    """GmosSouth step with potential breakpoint"""

    @classmethod
    def instrument_config(cls) -> "GmosSouthDynamicFields":
        """Instrument configuration for this step"""
        return GmosSouthDynamicFields("instrumentConfig")

    id: "GmosSouthStepGraphQLField" = GmosSouthStepGraphQLField("id")
    "Step id"
    breakpoint: "GmosSouthStepGraphQLField" = GmosSouthStepGraphQLField("breakpoint")
    "Whether to pause before the execution of this step"

    @classmethod
    def step_config(cls) -> "StepConfigInterface":
        """The sequence step itself"""
        return StepConfigInterface("stepConfig")

    @classmethod
    def telescope_config(cls) -> "TelescopeConfigFields":
        """The telescope configuration at this step."""
        return TelescopeConfigFields("telescopeConfig")

    @classmethod
    def estimate(cls) -> "StepEstimateFields":
        """Time estimate for this step's execution"""
        return StepEstimateFields("estimate")

    observe_class: "GmosSouthStepGraphQLField" = GmosSouthStepGraphQLField(
        "observeClass"
    )
    "Observe class for this step"

    def fields(
        self,
        *subfields: Union[
            GmosSouthStepGraphQLField,
            "GmosSouthDynamicFields",
            "StepConfigInterface",
            "StepEstimateFields",
            "TelescopeConfigFields",
        ],
    ) -> "GmosSouthStepFields":
        """Subfields should come from the GmosSouthStepFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GmosSouthStepFields":
        self._alias = alias
        return self


class GnirsAcquisitionMirrorOutFields(GraphQLField):
    """Spectroscopy configuration that travels with a GNIRS step when the acquisition
    mirror is out of the beam."""

    prism: "GnirsAcquisitionMirrorOutGraphQLField" = (
        GnirsAcquisitionMirrorOutGraphQLField("prism")
    )
    "Prism in use."
    grating: "GnirsAcquisitionMirrorOutGraphQLField" = (
        GnirsAcquisitionMirrorOutGraphQLField("grating")
    )
    "Grating in use."

    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        """Effective grating wavelength."""
        return WavelengthFields("wavelength")

    def fields(
        self,
        *subfields: Union[GnirsAcquisitionMirrorOutGraphQLField, "WavelengthFields"],
    ) -> "GnirsAcquisitionMirrorOutFields":
        """Subfields should come from the GnirsAcquisitionMirrorOutFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsAcquisitionMirrorOutFields":
        self._alias = alias
        return self


class GnirsAtomFields(GraphQLField):
    """GNIRS atom, a collection of steps that should be executed in their entirety."""

    id: "GnirsAtomGraphQLField" = GnirsAtomGraphQLField("id")
    "Atom id"
    description: "GnirsAtomGraphQLField" = GnirsAtomGraphQLField("description")
    "Atom description, if any"
    observe_class: "GnirsAtomGraphQLField" = GnirsAtomGraphQLField("observeClass")
    "Observe class for this atom"

    @classmethod
    def steps(cls) -> "GnirsStepFields":
        """Individual steps that comprise the atom"""
        return GnirsStepFields("steps")

    def fields(
        self, *subfields: Union[GnirsAtomGraphQLField, "GnirsStepFields"]
    ) -> "GnirsAtomFields":
        """Subfields should come from the GnirsAtomFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsAtomFields":
        self._alias = alias
        return self


class GnirsCentralWavelengthConfigFields(GraphQLField):
    """A GNIRS spectroscopy science configuration: a central wavelength together with
    the exposure time mode and coadds that apply at that wavelength."""

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        return WavelengthFields("centralWavelength")

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """Exposure time mode for this central wavelength.
        If not specified, it is taken from the observation's requirements."""
        return ExposureTimeModeFields("exposureTimeMode")

    coadds: "GnirsCentralWavelengthConfigGraphQLField" = (
        GnirsCentralWavelengthConfigGraphQLField("coadds")
    )
    "Coadds per frame in time-and-count mode.  Always 1 in signal-to-noise mode,\nwhere the ITC chooses the coadds instead."
    explicit_read_mode: "GnirsCentralWavelengthConfigGraphQLField" = (
        GnirsCentralWavelengthConfigGraphQLField("explicitReadMode")
    )
    "Explicitly specified read mode for this central wavelength in time-and-count\nmode.  When null (Auto), the read mode is derived from the exposure time.\nAlways null in signal-to-noise mode, where the ITC selects the read mode\ninstead, and on a telluric calibration."

    def fields(
        self,
        *subfields: Union[
            GnirsCentralWavelengthConfigGraphQLField,
            "ExposureTimeModeFields",
            "WavelengthFields",
        ],
    ) -> "GnirsCentralWavelengthConfigFields":
        """Subfields should come from the GnirsCentralWavelengthConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsCentralWavelengthConfigFields":
        self._alias = alias
        return self


class GnirsDynamicFields(GraphQLField):
    """GNIRS dynamic step configuration.

    Exposes every field needed to reconstruct a
    `lucuma.core.model.sequence.gnirs.GnirsDynamicConfig` on the client side.

    Exactly one of `fpuSlit` / `fpuOther` is non-null per step. The
    `acquisitionMirrorOut` field is non-null when the acquisition mirror is "out"
    (spectroscopy mode) — its absence indicates the mirror is "in" (imaging /
    acquisition mode). The `focusMotorSteps` field is null when focus is "Best" (instrument-
    chosen); otherwise it carries the motor-step value."""

    @classmethod
    def exposure(cls) -> "TimeSpanFields":
        """Exposure time for this step."""
        return TimeSpanFields("exposure")

    coadds: "GnirsDynamicGraphQLField" = GnirsDynamicGraphQLField("coadds")
    "Coadds per step."

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """Central wavelength for this step."""
        return WavelengthFields("centralWavelength")

    filter_: "GnirsDynamicGraphQLField" = GnirsDynamicGraphQLField("filter")
    "Filter."
    decker: "GnirsDynamicGraphQLField" = GnirsDynamicGraphQLField("decker")
    "Decker."
    fpu_slit: "GnirsDynamicGraphQLField" = GnirsDynamicGraphQLField("fpuSlit")
    "FPU slit value, when the FPU is a long-slit FPU."
    fpu_other: "GnirsDynamicGraphQLField" = GnirsDynamicGraphQLField("fpuOther")
    "Non-slit FPU value (acquisition mirror, pupil viewer, pinholes), when not\na long-slit FPU."
    fpu_ifu: "GnirsDynamicGraphQLField" = GnirsDynamicGraphQLField("fpuIfu")
    "IFU FPU value, when the FPU is an integral field unit."

    @classmethod
    def acquisition_mirror_out(cls) -> "GnirsAcquisitionMirrorOutFields":
        """Spectroscopy configuration carried when the acquisition mirror is "out" of
        the beam. `null` means the mirror is "in"."""
        return GnirsAcquisitionMirrorOutFields("acquisitionMirrorOut")

    camera: "GnirsDynamicGraphQLField" = GnirsDynamicGraphQLField("camera")
    "Camera."
    focus_motor_steps: "GnirsDynamicGraphQLField" = GnirsDynamicGraphQLField(
        "focusMotorSteps"
    )
    'Focus motor steps. `null` indicates "Best" (instrument-chosen) focus.'
    read_mode: "GnirsDynamicGraphQLField" = GnirsDynamicGraphQLField("readMode")
    "Read mode for this step."

    def fields(
        self,
        *subfields: Union[
            GnirsDynamicGraphQLField,
            "GnirsAcquisitionMirrorOutFields",
            "TimeSpanFields",
            "WavelengthFields",
        ],
    ) -> "GnirsDynamicFields":
        """Subfields should come from the GnirsDynamicFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsDynamicFields":
        self._alias = alias
        return self


class GnirsExecutionConfigFields(GraphQLField):
    """GNIRS Execution Config"""

    @classmethod
    def static(cls) -> "GnirsStaticFields":
        """GNIRS static configuration"""
        return GnirsStaticFields("static")

    @classmethod
    def acquisition(cls) -> "GnirsExecutionSequenceFields":
        """GNIRS acquisition execution (not yet implemented; always null)"""
        return GnirsExecutionSequenceFields("acquisition")

    @classmethod
    def science(cls) -> "GnirsExecutionSequenceFields":
        """GNIRS science execution"""
        return GnirsExecutionSequenceFields("science")

    def fields(
        self,
        *subfields: Union[
            GnirsExecutionConfigGraphQLField,
            "GnirsExecutionSequenceFields",
            "GnirsStaticFields",
        ],
    ) -> "GnirsExecutionConfigFields":
        """Subfields should come from the GnirsExecutionConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsExecutionConfigFields":
        self._alias = alias
        return self


class GnirsExecutionSequenceFields(GraphQLField):
    """GNIRS execution sequence: next atom and (a prefix of) future atoms."""

    @classmethod
    def next_atom(cls) -> "GnirsAtomFields":
        """Next atom to execute."""
        return GnirsAtomFields("nextAtom")

    @classmethod
    def possible_future(cls) -> "GnirsAtomFields":
        """(Prefix of the) remaining atoms to execute, if any."""
        return GnirsAtomFields("possibleFuture")

    has_more: "GnirsExecutionSequenceGraphQLField" = GnirsExecutionSequenceGraphQLField(
        "hasMore"
    )
    "Whether there are additional atoms beyond those listed in possibleFuture."

    def fields(
        self, *subfields: Union[GnirsExecutionSequenceGraphQLField, "GnirsAtomFields"]
    ) -> "GnirsExecutionSequenceFields":
        """Subfields should come from the GnirsExecutionSequenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsExecutionSequenceFields":
        self._alias = alias
        return self


class GnirsIfuFields(GraphQLField):
    """GNIRS IFU (integral field unit) mode."""

    grating: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("grating")
    explicit_grating: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("explicitGrating")
    initial_grating: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("initialGrating")
    prism: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("prism")
    explicit_prism: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("explicitPrism")
    initial_prism: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("initialPrism")

    @classmethod
    def central_wavelengths(cls) -> "GnirsCentralWavelengthConfigFields":
        """The central wavelengths at which spectra are taken, in the order they were
        specified and in which the sequence executes them.  Each entry is a separate
        configuration with its own exposure time mode, coadds, ITC calculation and
        calibrations; a wavelength may appear more than once, each occurrence being
        independent."""
        return GnirsCentralWavelengthConfigFields("centralWavelengths")

    @classmethod
    def initial_central_wavelengths(cls) -> "GnirsCentralWavelengthConfigFields":
        """The central wavelengths as they were configured when the observing mode was
        created."""
        return GnirsCentralWavelengthConfigFields("initialCentralWavelengths")

    camera: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("camera")
    initial_camera: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("initialCamera")
    fpu: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("fpu")
    initial_fpu: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("initialFpu")

    @classmethod
    def telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Telescope configs (full p/q offsets). Unlike the long slit these have no derived
        default: they are seeded from the FPU at creation and then edited in place."""
        return TelescopeConfigSpecFields("telescopeConfigs")

    filter_: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("filter")
    initial_filter: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("initialFilter")
    decker: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("decker")
    explicit_decker: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("explicitDecker")
    default_decker: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("defaultDecker")
    well_depth: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField("wellDepth")
    explicit_well_depth: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField(
        "explicitWellDepth"
    )
    default_well_depth: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField(
        "defaultWellDepth"
    )
    explicit_focus_motor_steps: "GnirsIfuGraphQLField" = GnirsIfuGraphQLField(
        "explicitFocusMotorSteps"
    )

    @classmethod
    def acquisition(cls) -> "GnirsSpectroscopyAcquisitionFields":
        return GnirsSpectroscopyAcquisitionFields("acquisition")

    @classmethod
    def telluric_type(cls) -> "TelluricTypeFields":
        """Telluric type configuration for this observation."""
        return TelluricTypeFields("telluricType")

    def fields(
        self,
        *subfields: Union[
            GnirsIfuGraphQLField,
            "GnirsCentralWavelengthConfigFields",
            "GnirsSpectroscopyAcquisitionFields",
            "TelescopeConfigSpecFields",
            "TelluricTypeFields",
        ],
    ) -> "GnirsIfuFields":
        """Subfields should come from the GnirsIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsIfuFields":
        self._alias = alias
        return self


class GnirsImagingFields(GraphQLField):
    """GNIRS Imaging mode.  Keyhole imaging fixes the FPU (acquisition keyhole), the
    decker (acquisition) and the acquisition mirror (in), so none of them appears
    here."""

    @classmethod
    def variant(cls) -> "ImagingVariantFields":
        """Details specific to the type of imaging being performed."""
        return ImagingVariantFields("variant")

    @classmethod
    def filters(cls) -> "GnirsImagingFilterFields":
        """The filters (at least one is required) to be used for data collection."""
        return GnirsImagingFilterFields("filters")

    @classmethod
    def initial_filters(cls) -> "GnirsImagingFilterFields":
        """Filters as initially selected when creating the imaging mode."""
        return GnirsImagingFilterFields("initialFilters")

    camera: "GnirsImagingGraphQLField" = GnirsImagingGraphQLField("camera")
    "The camera (determines the pixel scale)."
    well_depth: "GnirsImagingGraphQLField" = GnirsImagingGraphQLField("wellDepth")
    "The wellDepth field is either explicitly specified in explicitWellDepth or\nelse taken from defaultWellDepth."
    explicit_well_depth: "GnirsImagingGraphQLField" = GnirsImagingGraphQLField(
        "explicitWellDepth"
    )
    "Optional explicitly specified well depth. If set it overrides the default."
    default_well_depth: "GnirsImagingGraphQLField" = GnirsImagingGraphQLField(
        "defaultWellDepth"
    )
    "Default well depth (determined by the camera)."

    @classmethod
    def acquisition(cls) -> "GnirsImagingAcquisitionFields":
        """Acquisition customization."""
        return GnirsImagingAcquisitionFields("acquisition")

    def fields(
        self,
        *subfields: Union[
            GnirsImagingGraphQLField,
            "GnirsImagingAcquisitionFields",
            "GnirsImagingFilterFields",
            "ImagingVariantFields",
        ],
    ) -> "GnirsImagingFields":
        """Subfields should come from the GnirsImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsImagingFields":
        self._alias = alias
        return self


class GnirsImagingAcquisitionFields(GraphQLField):
    """GNIRS Imaging acquisition customization.  Every field overrides an otherwise
    automatic choice."""

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The effective acquisition exposure time mode.  When `explicitExposureTimeMode` is
        null this is a signal-to-noise mode whose value follows the ITC brightness
        classification -- VERY_BRIGHT 30, BRIGHT 20, FAINT 10 -- and is maintained
        automatically."""
        return ExposureTimeModeFields("exposureTimeMode")

    @classmethod
    def explicit_exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """An explicitly specified acquisition exposure time mode.  When null the mode is derived from the acquisition type (see `exposureTimeMode`)."""
        return ExposureTimeModeFields("explicitExposureTimeMode")

    coadds: "GnirsImagingAcquisitionGraphQLField" = GnirsImagingAcquisitionGraphQLField(
        "coadds"
    )
    explicit_acquisition_type: "GnirsImagingAcquisitionGraphQLField" = (
        GnirsImagingAcquisitionGraphQLField("explicitAcquisitionType")
    )
    "An explicitly specified acquisition type.  When null, the type is determined by the ITC brightness classification at sequence-generation time."
    explicit_filter: "GnirsImagingAcquisitionGraphQLField" = (
        GnirsImagingAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified acquisition filter. When null, the filter is determined automatically from the acquisition mode and the first science filter (K, if that is PAH) at sequence-generation time."

    @classmethod
    def sky_offset(cls) -> "OffsetFields":
        """The sky offset of the field image, which doubles as the sky frame.  Set only when the acquisition type is FAINT."""
        return OffsetFields("skyOffset")

    def fields(
        self,
        *subfields: Union[
            GnirsImagingAcquisitionGraphQLField,
            "ExposureTimeModeFields",
            "OffsetFields",
        ],
    ) -> "GnirsImagingAcquisitionFields":
        """Subfields should come from the GnirsImagingAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsImagingAcquisitionFields":
        self._alias = alias
        return self


class GnirsImagingFilterFields(GraphQLField):
    filter_: "GnirsImagingFilterGraphQLField" = GnirsImagingFilterGraphQLField("filter")
    "The filter to use for this imaging configuration."

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """Exposure time mode for this filter.
        If not specified, it is taken from the observation's requirements."""
        return ExposureTimeModeFields("exposureTimeMode")

    coadds: "GnirsImagingFilterGraphQLField" = GnirsImagingFilterGraphQLField("coadds")
    "Coadds per frame for this filter in time-and-count mode.  Always 1 in\nsignal-to-noise mode, where the ITC chooses the coadds instead."
    explicit_read_mode: "GnirsImagingFilterGraphQLField" = (
        GnirsImagingFilterGraphQLField("explicitReadMode")
    )
    "Explicitly specified read mode for this filter in time-and-count mode.  When\nnull (Auto), the read mode is derived from the filter's exposure time.  Always\nnull in signal-to-noise mode, where the ITC selects the read mode instead."

    def fields(
        self,
        *subfields: Union[GnirsImagingFilterGraphQLField, "ExposureTimeModeFields"],
    ) -> "GnirsImagingFilterFields":
        """Subfields should come from the GnirsImagingFilterFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsImagingFilterFields":
        self._alias = alias
        return self


class GnirsLongSlitFields(GraphQLField):
    """GNIRS Long Slit mode."""

    grating: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField("grating")
    explicit_grating: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "explicitGrating"
    )
    initial_grating: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "initialGrating"
    )
    prism: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField("prism")
    explicit_prism: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "explicitPrism"
    )
    initial_prism: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "initialPrism"
    )

    @classmethod
    def central_wavelengths(cls) -> "GnirsCentralWavelengthConfigFields":
        """The central wavelengths at which spectra are taken, in the order they were
        specified and in which the sequence executes them.  Each entry is a separate
        configuration with its own exposure time mode, coadds, ITC calculation and
        calibrations; a wavelength may appear more than once, each occurrence being
        independent."""
        return GnirsCentralWavelengthConfigFields("centralWavelengths")

    @classmethod
    def initial_central_wavelengths(cls) -> "GnirsCentralWavelengthConfigFields":
        """The central wavelengths as they were configured when the observing mode was
        created."""
        return GnirsCentralWavelengthConfigFields("initialCentralWavelengths")

    camera: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField("camera")
    initial_camera: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "initialCamera"
    )
    fpu: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField("fpu")
    initial_fpu: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField("initialFpu")

    @classmethod
    def telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Effective telescope configs (explicit override coalesced with the default)."""
        return SlitTelescopeConfigsFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Default telescope configs for the configuration. For a telluric calibration
        these are the telluric offsets, so a telluric normally has no explicit
        override."""
        return SlitTelescopeConfigsFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        return SlitTelescopeConfigsFields("explicitTelescopeConfigs")

    filter_: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField("filter")
    initial_filter: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "initialFilter"
    )
    decker: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField("decker")
    explicit_decker: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "explicitDecker"
    )
    default_decker: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "defaultDecker"
    )
    well_depth: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField("wellDepth")
    explicit_well_depth: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "explicitWellDepth"
    )
    default_well_depth: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "defaultWellDepth"
    )
    explicit_focus_motor_steps: "GnirsLongSlitGraphQLField" = GnirsLongSlitGraphQLField(
        "explicitFocusMotorSteps"
    )

    @classmethod
    def acquisition(cls) -> "GnirsSpectroscopyAcquisitionFields":
        return GnirsSpectroscopyAcquisitionFields("acquisition")

    @classmethod
    def telluric_type(cls) -> "TelluricTypeFields":
        """Telluric type configuration for this observation."""
        return TelluricTypeFields("telluricType")

    def fields(
        self,
        *subfields: Union[
            GnirsLongSlitGraphQLField,
            "GnirsCentralWavelengthConfigFields",
            "GnirsSpectroscopyAcquisitionFields",
            "SlitTelescopeConfigsFields",
            "TelluricTypeFields",
        ],
    ) -> "GnirsLongSlitFields":
        """Subfields should come from the GnirsLongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsLongSlitFields":
        self._alias = alias
        return self


class GnirsSpectroscopyFields(GraphQLField):
    """GNIRS Spectroscopy mode (long slit or IFU, distinguished by the FPU)."""

    grating: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField("grating")
    explicit_grating: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "explicitGrating"
    )
    initial_grating: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "initialGrating"
    )
    prism: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField("prism")
    explicit_prism: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "explicitPrism"
    )
    initial_prism: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "initialPrism"
    )

    @classmethod
    def central_wavelengths(cls) -> "GnirsCentralWavelengthConfigFields":
        """The central wavelengths at which spectra are taken, in the order they were
        specified and in which the sequence executes them.  Each entry is a separate
        configuration with its own exposure time mode, coadds, ITC calculation and
        calibrations; a wavelength may appear more than once, each occurrence being
        independent."""
        return GnirsCentralWavelengthConfigFields("centralWavelengths")

    @classmethod
    def initial_central_wavelengths(cls) -> "GnirsCentralWavelengthConfigFields":
        """The central wavelengths as they were configured when the observing mode was
        created."""
        return GnirsCentralWavelengthConfigFields("initialCentralWavelengths")

    camera: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField("camera")
    initial_camera: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "initialCamera"
    )

    @classmethod
    def slit(cls) -> "GnirsSpectroscopyLongSlitFields":
        """Long-slit configuration (FPU + along-slit telescope configs), when this is a
        long-slit observation. Exactly one of `slit` / `ifu` is present."""
        return GnirsSpectroscopyLongSlitFields("slit")

    @classmethod
    def ifu(cls) -> "GnirsSpectroscopyIfuFields":
        """IFU configuration (FPU + p/q telescope configs), when this is an integral field
        unit observation. Exactly one of `slit` / `ifu` is present."""
        return GnirsSpectroscopyIfuFields("ifu")

    filter_: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField("filter")
    initial_filter: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "initialFilter"
    )
    decker: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField("decker")
    explicit_decker: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "explicitDecker"
    )
    default_decker: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "defaultDecker"
    )
    well_depth: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "wellDepth"
    )
    explicit_well_depth: "GnirsSpectroscopyGraphQLField" = (
        GnirsSpectroscopyGraphQLField("explicitWellDepth")
    )
    default_well_depth: "GnirsSpectroscopyGraphQLField" = GnirsSpectroscopyGraphQLField(
        "defaultWellDepth"
    )
    explicit_focus_motor_steps: "GnirsSpectroscopyGraphQLField" = (
        GnirsSpectroscopyGraphQLField("explicitFocusMotorSteps")
    )

    @classmethod
    def acquisition(cls) -> "GnirsSpectroscopyAcquisitionFields":
        return GnirsSpectroscopyAcquisitionFields("acquisition")

    @classmethod
    def telluric_type(cls) -> "TelluricTypeFields":
        """Telluric type configuration for this observation."""
        return TelluricTypeFields("telluricType")

    def fields(
        self,
        *subfields: Union[
            GnirsSpectroscopyGraphQLField,
            "GnirsCentralWavelengthConfigFields",
            "GnirsSpectroscopyAcquisitionFields",
            "GnirsSpectroscopyIfuFields",
            "GnirsSpectroscopyLongSlitFields",
            "TelluricTypeFields",
        ],
    ) -> "GnirsSpectroscopyFields":
        """Subfields should come from the GnirsSpectroscopyFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsSpectroscopyFields":
        self._alias = alias
        return self


class GnirsSpectroscopyAcquisitionFields(GraphQLField):
    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The effective acquisition exposure time mode.  When `explicitExposureTimeMode` is
        null this is a signal-to-noise mode whose value follows the ITC brightness
        classification -- VERY_BRIGHT 30, BRIGHT 20, FAINT 10 -- and is maintained
        automatically."""
        return ExposureTimeModeFields("exposureTimeMode")

    @classmethod
    def explicit_exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """An explicitly specified acquisition exposure time mode.  When null the mode is derived from the acquisition type (see `exposureTimeMode`)."""
        return ExposureTimeModeFields("explicitExposureTimeMode")

    coadds: "GnirsSpectroscopyAcquisitionGraphQLField" = (
        GnirsSpectroscopyAcquisitionGraphQLField("coadds")
    )
    explicit_acquisition_type: "GnirsSpectroscopyAcquisitionGraphQLField" = (
        GnirsSpectroscopyAcquisitionGraphQLField("explicitAcquisitionType")
    )
    explicit_filter: "GnirsSpectroscopyAcquisitionGraphQLField" = (
        GnirsSpectroscopyAcquisitionGraphQLField("explicitFilter")
    )
    "An explicitly specified acquisition filter. When null, the filter is determined automatically from the acquisition mode at sequence-generation time."

    @classmethod
    def sky_offset(cls) -> "OffsetFields":
        return OffsetFields("skyOffset")

    def fields(
        self,
        *subfields: Union[
            GnirsSpectroscopyAcquisitionGraphQLField,
            "ExposureTimeModeFields",
            "OffsetFields",
        ],
    ) -> "GnirsSpectroscopyAcquisitionFields":
        """Subfields should come from the GnirsSpectroscopyAcquisitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsSpectroscopyAcquisitionFields":
        self._alias = alias
        return self


class GnirsSpectroscopyIfuFields(GraphQLField):
    """GNIRS IFU-specific configuration: the IFU FPU plus the telescope configs as full
    p/q offsets. Present on `GnirsSpectroscopy.ifu` iff the observation is an IFU; null
    for long slit."""

    fpu: "GnirsSpectroscopyIfuGraphQLField" = GnirsSpectroscopyIfuGraphQLField("fpu")
    initial_fpu: "GnirsSpectroscopyIfuGraphQLField" = GnirsSpectroscopyIfuGraphQLField(
        "initialFpu"
    )

    @classmethod
    def telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Telescope configs (full p/q offsets). Unlike the long slit these have no derived
        default: they are seeded from the FPU at creation and then edited in place."""
        return TelescopeConfigSpecFields("telescopeConfigs")

    def fields(
        self,
        *subfields: Union[
            GnirsSpectroscopyIfuGraphQLField, "TelescopeConfigSpecFields"
        ],
    ) -> "GnirsSpectroscopyIfuFields":
        """Subfields should come from the GnirsSpectroscopyIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsSpectroscopyIfuFields":
        self._alias = alias
        return self


class GnirsSpectroscopyLongSlitFields(GraphQLField):
    """GNIRS long-slit-specific configuration: the slit FPU plus the telescope configs
    taken along the slit. Present on `GnirsSpectroscopy.slit` iff the observation is a
    long slit; null for IFU."""

    fpu: "GnirsSpectroscopyLongSlitGraphQLField" = (
        GnirsSpectroscopyLongSlitGraphQLField("fpu")
    )
    initial_fpu: "GnirsSpectroscopyLongSlitGraphQLField" = (
        GnirsSpectroscopyLongSlitGraphQLField("initialFpu")
    )

    @classmethod
    def telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Effective telescope configs (explicit override coalesced with the default)."""
        return SlitTelescopeConfigsFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Default telescope configs for the configuration. For a telluric calibration
        these are the telluric offsets, so a telluric normally has no explicit
        override."""
        return SlitTelescopeConfigsFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        return SlitTelescopeConfigsFields("explicitTelescopeConfigs")

    def fields(
        self,
        *subfields: Union[
            GnirsSpectroscopyLongSlitGraphQLField, "SlitTelescopeConfigsFields"
        ],
    ) -> "GnirsSpectroscopyLongSlitFields":
        """Subfields should come from the GnirsSpectroscopyLongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsSpectroscopyLongSlitFields":
        self._alias = alias
        return self


class GnirsStaticFields(GraphQLField):
    """GNIRS static configuration: per-observation values that do not change
    between steps."""

    well_depth: "GnirsStaticGraphQLField" = GnirsStaticGraphQLField("wellDepth")
    "Well depth (low / deep)."

    def fields(self, *subfields: GnirsStaticGraphQLField) -> "GnirsStaticFields":
        """Subfields should come from the GnirsStaticFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsStaticFields":
        self._alias = alias
        return self


class GnirsStepFields(GraphQLField):
    """GNIRS step with potential breakpoint."""

    @classmethod
    def instrument_config(cls) -> "GnirsDynamicFields":
        """Instrument configuration for this step"""
        return GnirsDynamicFields("instrumentConfig")

    id: "GnirsStepGraphQLField" = GnirsStepGraphQLField("id")
    "Step id"
    breakpoint: "GnirsStepGraphQLField" = GnirsStepGraphQLField("breakpoint")
    "Whether to pause before the execution of this step"

    @classmethod
    def step_config(cls) -> "StepConfigInterface":
        """The sequence step itself"""
        return StepConfigInterface("stepConfig")

    @classmethod
    def telescope_config(cls) -> "TelescopeConfigFields":
        """The telescope configuration at this step."""
        return TelescopeConfigFields("telescopeConfig")

    @classmethod
    def estimate(cls) -> "StepEstimateFields":
        """Time estimate for this step's execution"""
        return StepEstimateFields("estimate")

    observe_class: "GnirsStepGraphQLField" = GnirsStepGraphQLField("observeClass")
    "Observe class for this step"

    def fields(
        self,
        *subfields: Union[
            GnirsStepGraphQLField,
            "GnirsDynamicFields",
            "StepConfigInterface",
            "StepEstimateFields",
            "TelescopeConfigFields",
        ],
    ) -> "GnirsStepFields":
        """Subfields should come from the GnirsStepFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GnirsStepFields":
        self._alias = alias
        return self


class GoaPropertiesFields(GraphQLField):
    """Gemini Observatory Archive properties for a particular program."""

    proprietary_months: "GoaPropertiesGraphQLField" = GoaPropertiesGraphQLField(
        "proprietaryMonths"
    )
    "How many months to withhold public access to the data.  This property is\napplicable to science programs, defaults to the proprietary period associated\nwith the Call for Proposals if any; 0 months otherwise."
    should_notify: "GoaPropertiesGraphQLField" = GoaPropertiesGraphQLField(
        "shouldNotify"
    )
    "Whether the PI wishes to be notified when new data are received. This property\nis applicable to science programs and defaults to true."
    private_header: "GoaPropertiesGraphQLField" = GoaPropertiesGraphQLField(
        "privateHeader"
    )
    "Whether the header (as well as the data itself) should remain private.  This\nproperty is applicable to science programs and defaults to false."

    def fields(self, *subfields: GoaPropertiesGraphQLField) -> "GoaPropertiesFields":
        """Subfields should come from the GoaPropertiesFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GoaPropertiesFields":
        self._alias = alias
        return self


class GroupFields(GraphQLField):
    """A group of observations and other groups."""

    id: "GroupGraphQLField" = GroupGraphQLField("id")
    parent_id: "GroupGraphQLField" = GroupGraphQLField("parentId")
    "Id of this group's parent, or null if this group is at the top level."
    parent_index: "GroupGraphQLField" = GroupGraphQLField("parentIndex")
    "Position of this group in its parent group (or at the top level)."

    @classmethod
    def program(cls) -> "ProgramFields":
        """The program in which this group is found."""
        return ProgramFields("program")

    name: "GroupGraphQLField" = GroupGraphQLField("name")
    "Optionally, a name"
    description: "GroupGraphQLField" = GroupGraphQLField("description")
    "Optionally, a description."

    @classmethod
    def constraints(cls) -> "GroupConstraintsInterface":
        """What the group requires of its elements: all of them, possibly with
        constraints on their timing, in an AND group (`AndGroupConstraints`), or
        some number of them in an OR group (`OrGroupConstraints`)."""
        return GroupConstraintsInterface("constraints")

    @classmethod
    def elements(cls, include_deleted: bool) -> "GroupElementFields":
        """Contained elements"""
        arguments: dict[str, dict[str, Any]] = {
            "includeDeleted": {"type": "Boolean!", "value": include_deleted}
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return GroupElementFields("elements", arguments=cleared_arguments)

    @classmethod
    def all_elements(cls, include_deleted: bool) -> "GroupElementFields":
        """All elements under this group at any depth, as a flat list in which each
        element carries its direct parent.  This group itself is not included."""
        arguments: dict[str, dict[str, Any]] = {
            "includeDeleted": {"type": "Boolean!", "value": include_deleted}
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return GroupElementFields("allElements", arguments=cleared_arguments)

    @classmethod
    def time_estimate_range(cls) -> "CalculatedCategorizedTimeRangeFields":
        """Remaining execution time estimate range, assuming it can be calculated.  In
        order for an observation to have an estimate, it must be fully defined such
        that a sequence can be generated for it.  If a group has observations that
        are required and which are not fully defined, the remaining time estimate
        cannot be calculated."""
        return CalculatedCategorizedTimeRangeFields("timeEstimateRange")

    @classmethod
    def time_estimate_banded(cls) -> "CalculatedBandedTimeFields":
        """Prepared time by band ignoring OR groups' `minimumRequired`, for observations that can be
        calculated.  In order for an observation to have an estimate, it must be
        fully defined such that a sequence can be generated for it.  All defined
        observations in every band present in the group are included."""
        return CalculatedBandedTimeFields("timeEstimateBanded")

    @classmethod
    def progress(cls) -> "CalculatedGroupProgressFields":
        """The group's progress toward satisfying its constraints: how many elements
        are complete, whether the group is complete or can no longer be completed,
        and when and what may be observed next.  Calculated in the background with
        the group's `standing`, whose calculation state it shares: see
        `CalculatedGroupProgress`.  Null for a deleted group."""
        return CalculatedGroupProgressFields("progress")

    @classmethod
    def standing(cls) -> "CalculatedGroupStandingFields":
        """Whether the groups around this one, itself included, still want work in it.
        Calculated in the background when something relevant changes (or when time
        passing may change it), together with `progress`: see
        `CalculatedGroupStanding`.  Null for a deleted group."""
        return CalculatedGroupStandingFields("standing")

    @classmethod
    def waivers(cls, include_revoked: bool) -> "GroupConstraintWaiverFields":
        """The waivers granted for violations of the group's constraints, by
        `waiveGroupConstraint`, in the order granted.  Revoked waivers are left out
        unless `includeRevoked` is set.  A waiver applies only while its violation is
        found, when it is listed in the progress's `waived`."""
        arguments: dict[str, dict[str, Any]] = {
            "includeRevoked": {"type": "Boolean!", "value": include_revoked}
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return GroupConstraintWaiverFields("waivers", arguments=cleared_arguments)

    existence: "GroupGraphQLField" = GroupGraphQLField("existence")
    system: "GroupGraphQLField" = GroupGraphQLField("system")
    "This group is managed by the system and not user-editable"
    calibration_roles: "GroupGraphQLField" = GroupGraphQLField("calibrationRoles")
    "Calibration roles supported by this group (system groups only).\nThis field is system-managed and not user-editable."

    def fields(
        self,
        *subfields: Union[
            GroupGraphQLField,
            "CalculatedBandedTimeFields",
            "CalculatedCategorizedTimeRangeFields",
            "CalculatedGroupProgressFields",
            "CalculatedGroupStandingFields",
            "GroupConstraintWaiverFields",
            "GroupConstraintsInterface",
            "GroupElementFields",
            "ProgramFields",
        ],
    ) -> "GroupFields":
        """Subfields should come from the GroupFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupFields":
        self._alias = alias
        return self


class GroupConstraintViolationFields(GraphQLField):
    """One particular violation of a group's constraints: its kind and where in the
    group it happened.  Which of `element`, `night` and `subgroupId` is set depends
    on the `code`; the others are null."""

    code: "GroupConstraintViolationGraphQLField" = GroupConstraintViolationGraphQLField(
        "code"
    )
    "The kind of violation."

    @classmethod
    def element(cls) -> "GroupElementIdFields":
        """For `ORDER`, the element that completed before an earlier one.  For
        `MINIMUM_INTERVAL` and `MAXIMUM_INTERVAL`, the element whose completion the
        interval is measured from.  For `REJECTED_ELEMENT`, the rejected element."""
        return GroupElementIdFields("element")

    @classmethod
    def night(cls) -> "ObservingNightFields":
        """For `SAME_NIGHT`, the night whose completions didn't finish the group.  For
        `OBSERVATIONS_PER_NIGHT_MINIMUM` and `OBSERVATIONS_PER_NIGHT_MAXIMUM`, the
        night with too few or too many."""
        return ObservingNightFields("night")

    subgroup_id: "GroupConstraintViolationGraphQLField" = (
        GroupConstraintViolationGraphQLField("subgroupId")
    )
    "For `SUBGROUP_UNSCHEDULABLE`, the subgroup."

    def fields(
        self,
        *subfields: Union[
            GroupConstraintViolationGraphQLField,
            "GroupElementIdFields",
            "ObservingNightFields",
        ],
    ) -> "GroupConstraintViolationFields":
        """Subfields should come from the GroupConstraintViolationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupConstraintViolationFields":
        self._alias = alias
        return self


class GroupConstraintWaiverFields(GraphQLField):
    """The acceptance of one violation of a group's constraints, say because the PI
    judged data taken at the wrong time usable, or no longer needs an element
    rejected for its QA state.  A waived violation no longer
    counts against the group, while the constraint itself stays as written, so
    that any other violation is still caught.  A waiver is granted only for a
    violation that has happened.  A revoked waiver is kept, but no longer applies.

    A waiver outlives edits of the group's constraints, a change to an OR group
    included: it stays active, applying whenever its violation is found again,
    until it is revoked."""

    id: "GroupConstraintWaiverGraphQLField" = GroupConstraintWaiverGraphQLField("id")
    group_id: "GroupConstraintWaiverGraphQLField" = GroupConstraintWaiverGraphQLField(
        "groupId"
    )
    "The group whose violation is accepted."

    @classmethod
    def violation(cls) -> "GroupConstraintViolationFields":
        """The violation accepted."""
        return GroupConstraintViolationFields("violation")

    @classmethod
    def granted(cls) -> "AttributionFields":
        """Who granted the waiver, when, and why the violation was accepted, if they said."""
        return AttributionFields("granted")

    @classmethod
    def revoked(cls) -> "AttributionFields":
        """Who revoked the waiver, when and why, if it has been revoked."""
        return AttributionFields("revoked")

    def fields(
        self,
        *subfields: Union[
            GroupConstraintWaiverGraphQLField,
            "AttributionFields",
            "GroupConstraintViolationFields",
        ],
    ) -> "GroupConstraintWaiverFields":
        """Subfields should come from the GroupConstraintWaiverFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupConstraintWaiverFields":
        self._alias = alias
        return self


class GroupConstraintsInterface(GraphQLField):
    """What a group requires of its elements.  An AND group (`AndGroupConstraints`)
    requires all of them and may constrain their timing.  An OR group
    (`OrGroupConstraints`) requires `minimumRequired` of them and nothing more."""

    type_: "GroupConstraintsGraphQLField" = GroupConstraintsGraphQLField("type")
    "Which kind of constraints these are."

    def fields(
        self, *subfields: GroupConstraintsGraphQLField
    ) -> "GroupConstraintsInterface":
        """Subfields should come from the GroupConstraintsInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupConstraintsInterface":
        self._alias = alias
        return self

    def on(
        self, type_name: str, *subfields: GraphQLField
    ) -> "GroupConstraintsInterface":
        self._inline_fragments[type_name] = subfields
        return self


class GroupElementFields(GraphQLField):
    """Groups contain observations and other groups. Exactly one will be defined."""

    parent_group_id: "GroupElementGraphQLField" = GroupElementGraphQLField(
        "parentGroupId"
    )
    parent_index: "GroupElementGraphQLField" = GroupElementGraphQLField("parentIndex")

    @classmethod
    def group(cls) -> "GroupFields":
        return GroupFields("group")

    @classmethod
    def observation(cls) -> "ObservationFields":
        return ObservationFields("observation")

    existence: "GroupElementGraphQLField" = GroupElementGraphQLField("existence")

    def fields(
        self,
        *subfields: Union[GroupElementGraphQLField, "GroupFields", "ObservationFields"],
    ) -> "GroupElementFields":
        """Subfields should come from the GroupElementFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupElementFields":
        self._alias = alias
        return self


class GroupElementIdFields(GraphQLField):
    """An element of a group: a subgroup or an observation.  Exactly one is set."""

    group_id: "GroupElementIdGraphQLField" = GroupElementIdGraphQLField("groupId")
    observation_id: "GroupElementIdGraphQLField" = GroupElementIdGraphQLField(
        "observationId"
    )

    def fields(self, *subfields: GroupElementIdGraphQLField) -> "GroupElementIdFields":
        """Subfields should come from the GroupElementIdFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupElementIdFields":
        self._alias = alias
        return self


class GroupProgressFields(GraphQLField):
    """A group's progress toward satisfying its constraints.

    An observation's timing is taken from its execution: it starts with its first
    execution event other than a slew, and completes with its last event, as in
    `ExecutionTimestamps`.  A visitor instrument observation, which records only
    slews, is instead timed by its time charge: it starts with its first slew and
    completes where its charge ends, as in its visits'
    `timeChargeInvoice.interval`.  The charge end is recorded some time after the
    fact (the charge runs until the next chargeable visit at the site starts or the
    night ends), and until then the observation completes at its slew.

    A complete observation whose QA state (see `ObservationQa.state`) is `USABLE`
    or `FAIL` is rejected: it never counts as complete, and it isn't checked
    against the group's constraints.  One not yet assessed counts, including one
    with some datasets still unassessed: until a person settles its QA state, an
    observation is assumed to be good, so that group progress never sends the
    scheduler back into a group without a QA decision.  The calibrations in a
    per-observation calibration group go with their science observation: they are
    left out when it is, and rejected when it is.  A subgroup with only rejected
    elements is itself rejected, unless it is an AND group whose rejections are
    all waived (see below).

    An AND group requires all of its elements, so each rejected one is a
    `REJECTED_ELEMENT` violation that makes it `UNSCHEDULABLE` until waived.  A
    waived rejection is taken out of the group's requirement, and the group carries
    on with its other elements: add a new one to replace it.

    An AND group whose elements are all rejected can recover in two ways.  While
    any of its rejections is unwaived, it is `UNSCHEDULABLE`, and its parent sees
    it as a rejected element, which the parent may waive instead.  Once every
    rejection is waived, it has nothing left to observe: it is `EMPTY`, listing the
    waivers in `waived`, and its parent leaves it out.

    A rejection can also break an AND group's time constraints (its intervals,
    same night, or observations per night), or the order of an ordered group whose
    later elements are already complete, since the completions left are checked
    without it.  An OR group leaves rejected elements out, and a
    replacement (a new observation) may take a rejected one's place."""

    status: "GroupProgressGraphQLField" = GroupProgressGraphQLField("status")
    completed: "GroupProgressGraphQLField" = GroupProgressGraphQLField("completed")
    "The number of the group's complete elements that count toward it, a subgroup\ncounting as one element.  An OR group's completions after it is complete\ndon't count.  Always zero while empty or pending, and fewer than `required`\nwhile ongoing."
    required: "GroupProgressGraphQLField" = GroupProgressGraphQLField("required")
    "The number of elements the group requires: an OR group's `minimumRequired`,\nor, for an AND group, every element that isn't left out (see\n`GroupStatus.EMPTY`), rejected ones included unless their rejection is\nwaived.  Zero only when empty."

    @classmethod
    def next_window(cls) -> "GroupWindowFields":
        """When the next element may be observed.  Set only while the group is ongoing
        and its constraints restrict the timing."""
        return GroupWindowFields("nextWindow")

    @classmethod
    def violations(cls) -> "GroupConstraintViolationFields":
        """Why the group can no longer be completed: the violations of its constraints
        that are neither waived nor permitted.  Empty unless unschedulable.  A
        subgroup's own violations are on its own `progress`."""
        return GroupConstraintViolationFields("violations")

    @classmethod
    def waived(cls) -> "GroupConstraintWaiverFields":
        """The waivers that accept violations of the group's constraints which would
        otherwise make it unschedulable.  An ongoing, complete or unschedulable group
        may have them, and so may an empty one: the waivers of its rejected elements,
        when waiving them all is why nothing is left."""
        return GroupConstraintWaiverFields("waived")

    @classmethod
    def permitted(cls) -> "GroupConstraintViolationFields":
        """The violations of the group's constraints that its own settings permit, so
        that they don't make it unschedulable and need no waiver: for now, the
        `MINIMUM_INTERVAL` and `MAXIMUM_INTERVAL` violations of a group whose
        intervals aren't strict (see `AndGroupConstraints.strictIntervals`).  A violation that a
        waiver accepts is listed by its waiver in `waived` instead.  An ongoing,
        complete or unschedulable group may have them."""
        return GroupConstraintViolationFields("permitted")

    def fields(
        self,
        *subfields: Union[
            GroupProgressGraphQLField,
            "GroupConstraintViolationFields",
            "GroupConstraintWaiverFields",
            "GroupWindowFields",
        ],
    ) -> "GroupProgressFields":
        """Subfields should come from the GroupProgressFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupProgressFields":
        self._alias = alias
        return self


class GroupSelectResultFields(GraphQLField):
    """The matching groups, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "GroupFields":
        """Matching groups up to the return size limit of 1000."""
        return GroupFields("matches")

    has_more: "GroupSelectResultGraphQLField" = GroupSelectResultGraphQLField("hasMore")
    "`true` when there were additional matches that were not returned."

    def fields(
        self, *subfields: Union[GroupSelectResultGraphQLField, "GroupFields"]
    ) -> "GroupSelectResultFields":
        """Subfields should come from the GroupSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupSelectResultFields":
        self._alias = alias
        return self


class GroupStandingFields(GraphQLField):
    """Every group and observation has a group standing.  It says whether the group
    or observation is still worth doing, given the groups it belongs to.  It is
    stored for each group, and an observation has its group's.
    For example, a `READY` observation in a group that can no longer be completed
    is `UNSCHEDULABLE`: completing it couldn't help complete the group.  Similarly,
    the observations left over in a group that already has the observations it
    requires are `COMPLETE`: they're no longer needed.

    The standing comes from the progress (`Group.progress`) of the groups
    containing the observation, or, for a group, the groups containing it and the
    group itself.  The outermost of these that is complete or unschedulable decides
    the standing and is named in it.  If none is, the standing is `VIABLE`.  An
    observation outside any group is always `VIABLE`.

    Together with the observation workflow state, the standing can filter the
    observations to consider for scheduling: only `VIABLE` ones need further
    consideration.  The standing is calculated in the background, so it may be out
    of date while the `calculationState` of the `CalculatedGroupStanding` holding
    it is `PENDING`.  A strict filter also matches `READY` (see
    `WhereCalculatedGroupStanding`)."""

    status: "GroupStandingGraphQLField" = GroupStandingGraphQLField("status")
    group_id: "GroupStandingGraphQLField" = GroupStandingGraphQLField("groupId")
    "The group that decided the status, unless viable."

    def fields(self, *subfields: GroupStandingGraphQLField) -> "GroupStandingFields":
        """Subfields should come from the GroupStandingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupStandingFields":
        self._alias = alias
        return self


class GroupWindowFields(GraphQLField):
    """When the next element of a group may be observed, given the completions so far.

    The window distinguishes a preferred interval from an allowed one.  `allowed`
    is when the element may be observed without making the group unschedulable.
    `preferred` is `allowed` trimmed to fit the group's `minimumInterval` and
    `maximumInterval` (see `AndGroupConstraints`), and so always lies within it.
    When `strictIntervals` is true, the intervals limit `allowed` too, and the two are the same.  Otherwise
    `allowed` ignores them.  A waiver that accepts an interval's violation lifts
    that interval from `allowed` alone, as if it weren't strict.

    The window reflects only the group's own constraints.  The program's active
    period and each observation's timing windows also apply, and are left to the
    scheduler to combine with it."""

    @classmethod
    def preferred(cls) -> "GroupWindowIntervalFields":
        """`allowed`, trimmed to start no earlier than `minimumInterval` after the last
        completion, and to end no later than `maximumInterval` after it.  The element
        is late once this has ended, by the time since.  Null when trimming leaves
        nothing, as when the night ends before the minimum interval has passed, or
        the next night starts after the maximum."""
        return GroupWindowIntervalFields("preferred")

    @classmethod
    def allowed(cls) -> "GroupWindowIntervalFields":
        """When the next element may be observed without making the group
        unschedulable.  It starts at the last completion, or later: after a strict
        minimum interval, or at the end of the night in progress once it holds the
        group's maximum observations per night.  It ends at the earliest of: after a
        strict maximum interval, the end of the night for a same-night group, and the
        end of the night in progress while it is short of the group's minimum
        observations per night."""
        return GroupWindowIntervalFields("allowed")

    def fields(
        self, *subfields: Union[GroupWindowGraphQLField, "GroupWindowIntervalFields"]
    ) -> "GroupWindowFields":
        """Subfields should come from the GroupWindowFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupWindowFields":
        self._alias = alias
        return self


class GroupWindowIntervalFields(GraphQLField):
    """One of a `GroupWindow`'s intervals.  Fitting an observation into it (say, by
    its time estimate) is left to the scheduler."""

    start: "GroupWindowIntervalGraphQLField" = GroupWindowIntervalGraphQLField("start")
    "The earliest time the next element may start."
    end: "GroupWindowIntervalGraphQLField" = GroupWindowIntervalGraphQLField("end")
    "The latest time the next element may finish.  Null if nothing limits it."

    def fields(
        self, *subfields: GroupWindowIntervalGraphQLField
    ) -> "GroupWindowIntervalFields":
        """Subfields should come from the GroupWindowIntervalFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupWindowIntervalFields":
        self._alias = alias
        return self


class GroupedImagingVariantFields(GraphQLField):
    """When doing "grouped" filter imaging, datasets associated with a particular
    filter are collected consecutively before moving on to other filters (if any).
    Sky datasets may be collected before and after each group of object datasets."""

    order: "GroupedImagingVariantGraphQLField" = GroupedImagingVariantGraphQLField(
        "order"
    )
    "Whether the filters should appear in the sequence in increasing or decreasing\norder by their wavelength."

    @classmethod
    def pattern(cls) -> "ImagingPatternFields":
        """Where the telescope is positioned for each exposure, and in which order
        object and sky positions are taken."""
        return ImagingPatternFields("pattern")

    round_up: "GroupedImagingVariantGraphQLField" = GroupedImagingVariantGraphQLField(
        "roundUp"
    )
    "When true every repetition of the pattern is completed, so more object\nexposures than requested may be collected.  When false the object exposures\nstop at the requested number, and the sky positions of the repetition that is\nunder way are still taken."
    exposures_per_offset: "GroupedImagingVariantGraphQLField" = (
        GroupedImagingVariantGraphQLField("exposuresPerOffset")
    )
    "Number of consecutive science exposures to collect at each object offset\nposition before moving to the next position.  The overall exposure count still\ncaps the total, so the final position may receive fewer exposures."

    def fields(
        self,
        *subfields: Union[GroupedImagingVariantGraphQLField, "ImagingPatternFields"],
    ) -> "GroupedImagingVariantFields":
        """Subfields should come from the GroupedImagingVariantFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GroupedImagingVariantFields":
        self._alias = alias
        return self


class GuideAvailabilityPeriodFields(GraphQLField):
    """A period of time showing which position angles have guide stars available during the period.
    The position angles are tested every 10 degrees."""

    start: "GuideAvailabilityPeriodGraphQLField" = GuideAvailabilityPeriodGraphQLField(
        "start"
    )
    "The start time of the availability period."
    end: "GuideAvailabilityPeriodGraphQLField" = GuideAvailabilityPeriodGraphQLField(
        "end"
    )
    "Then end time of the availability period."

    @classmethod
    def pos_angles(cls) -> "AngleFields":
        """The position angles available during this period."""
        return AngleFields("posAngles")

    def fields(
        self, *subfields: Union[GuideAvailabilityPeriodGraphQLField, "AngleFields"]
    ) -> "GuideAvailabilityPeriodFields":
        """Subfields should come from the GuideAvailabilityPeriodFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GuideAvailabilityPeriodFields":
        self._alias = alias
        return self


class GuideEnvironmentFields(GraphQLField):
    """The guide star(s) and related information"""

    @classmethod
    def pos_angle(cls) -> "AngleFields":
        """The position angle"""
        return AngleFields("posAngle")

    @classmethod
    def guide_targets(cls) -> "GuideTargetFields":
        """A list of GuideProbeTargets, which essentially provides a mapping from guide probes to targets."""
        return GuideTargetFields("guideTargets")

    def fields(
        self,
        *subfields: Union[
            GuideEnvironmentGraphQLField, "AngleFields", "GuideTargetFields"
        ],
    ) -> "GuideEnvironmentFields":
        """Subfields should come from the GuideEnvironmentFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GuideEnvironmentFields":
        self._alias = alias
        return self


class GuideTargetFields(GraphQLField):
    """Type that contains a guide probe and guide target information for use in the GuideEnvironment"""

    probe: "GuideTargetGraphQLField" = GuideTargetGraphQLField("probe")
    "The guide probe"
    name: "GuideTargetGraphQLField" = GuideTargetGraphQLField("name")
    "Target name."

    @classmethod
    def source_profile(cls) -> "SourceProfileFields":
        """source profile"""
        return SourceProfileFields("sourceProfile")

    @classmethod
    def sidereal(cls) -> "SiderealFields":
        """Sidereal tracking information, if this is a sidereal target"""
        return SiderealFields("sidereal")

    @classmethod
    def nonsidereal(cls) -> "NonsiderealFields":
        """Nonsidereal tracking information, if this is a nonsidereal target"""
        return NonsiderealFields("nonsidereal")

    def fields(
        self,
        *subfields: Union[
            GuideTargetGraphQLField,
            "NonsiderealFields",
            "SiderealFields",
            "SourceProfileFields",
        ],
    ) -> "GuideTargetFields":
        """Subfields should come from the GuideTargetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GuideTargetFields":
        self._alias = alias
        return self


class GuideTargetSelectionFields(GraphQLField):
    """The guide target selected by hand for an observation. Exactly one field is set."""

    catalog_name: "GuideTargetSelectionGraphQLField" = GuideTargetSelectionGraphQLField(
        "catalogName"
    )
    'The catalog name of the selected star, for example "Gaia DR3 123". The name\ncarries the catalog and its release.'

    @classmethod
    def observation_target(cls) -> "ObservationGuideTargetSelectionFields":
        """Set when the observation guides on one of its own targets. Today these are its
        science targets, sidereal or non-sidereal, usable behind Altair, where the
        AOWFS guides on axis."""
        return ObservationGuideTargetSelectionFields("observationTarget")

    def fields(
        self,
        *subfields: Union[
            GuideTargetSelectionGraphQLField, "ObservationGuideTargetSelectionFields"
        ],
    ) -> "GuideTargetSelectionFields":
        """Subfields should come from the GuideTargetSelectionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "GuideTargetSelectionFields":
        self._alias = alias
        return self


class HasExchangePartnerFields(GraphQLField):
    """A `PartnerLink` employed when a user is associated with a specific
    `ExchangePartner`."""

    link_type: "HasExchangePartnerGraphQLField" = HasExchangePartnerGraphQLField(
        "linkType"
    )
    "Partner link discriminator."
    exchange_partner: "HasExchangePartnerGraphQLField" = HasExchangePartnerGraphQLField(
        "exchangePartner"
    )
    "The associated partner."

    def fields(
        self, *subfields: HasExchangePartnerGraphQLField
    ) -> "HasExchangePartnerFields":
        """Subfields should come from the HasExchangePartnerFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "HasExchangePartnerFields":
        self._alias = alias
        return self


class HasGeminiPartnerFields(GraphQLField):
    """A `PartnerLink` employed when a user is associated with a specific `Partner`."""

    link_type: "HasGeminiPartnerGraphQLField" = HasGeminiPartnerGraphQLField("linkType")
    "Partner link discriminator."
    gemini_partner: "HasGeminiPartnerGraphQLField" = HasGeminiPartnerGraphQLField(
        "geminiPartner"
    )
    "The associated partner."

    def fields(
        self, *subfields: HasGeminiPartnerGraphQLField
    ) -> "HasGeminiPartnerFields":
        """Subfields should come from the HasGeminiPartnerFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "HasGeminiPartnerFields":
        self._alias = alias
        return self


class HasNonPartnerFields(GraphQLField):
    """A `PartnerLink` employed when a user is explicitly associated with no `Partner`."""

    link_type: "HasNonPartnerGraphQLField" = HasNonPartnerGraphQLField("linkType")
    "Partner link discriminator."

    def fields(self, *subfields: HasNonPartnerGraphQLField) -> "HasNonPartnerFields":
        """Subfields should come from the HasNonPartnerFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "HasNonPartnerFields":
        self._alias = alias
        return self


class HasUnspecifiedPartnerFields(GraphQLField):
    """A `PartnerLink` employed when a user's `PartnerLink` has not (yet) been made."""

    link_type: "HasUnspecifiedPartnerGraphQLField" = HasUnspecifiedPartnerGraphQLField(
        "linkType"
    )
    "Partner link discriminator."

    def fields(
        self, *subfields: HasUnspecifiedPartnerGraphQLField
    ) -> "HasUnspecifiedPartnerFields":
        """Subfields should come from the HasUnspecifiedPartnerFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "HasUnspecifiedPartnerFields":
        self._alias = alias
        return self


class HourAngleRangeFields(GraphQLField):
    min_hours: "HourAngleRangeGraphQLField" = HourAngleRangeGraphQLField("minHours")
    "Minimum Hour Angle (hours)"
    max_hours: "HourAngleRangeGraphQLField" = HourAngleRangeGraphQLField("maxHours")
    "Maximum Hour Angle (hours)"

    def fields(self, *subfields: HourAngleRangeGraphQLField) -> "HourAngleRangeFields":
        """Subfields should come from the HourAngleRangeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "HourAngleRangeFields":
        self._alias = alias
        return self


class Igrins2AtomFields(GraphQLField):
    """IGRINS-2 atom, a collection of steps that should be executed in their entirety"""

    id: "Igrins2AtomGraphQLField" = Igrins2AtomGraphQLField("id")
    "Atom id"
    description: "Igrins2AtomGraphQLField" = Igrins2AtomGraphQLField("description")
    "Atom description, if any"
    observe_class: "Igrins2AtomGraphQLField" = Igrins2AtomGraphQLField("observeClass")
    "Observe class for this atom"

    @classmethod
    def steps(cls) -> "Igrins2StepFields":
        """Individual steps that comprise the atom"""
        return Igrins2StepFields("steps")

    def fields(
        self, *subfields: Union[Igrins2AtomGraphQLField, "Igrins2StepFields"]
    ) -> "Igrins2AtomFields":
        """Subfields should come from the Igrins2AtomFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Igrins2AtomFields":
        self._alias = alias
        return self


class Igrins2DynamicFields(GraphQLField):
    """IGRINS-2 dynamic step configuration"""

    @classmethod
    def exposure(cls) -> "TimeSpanFields":
        """IGRINS-2 exposure time"""
        return TimeSpanFields("exposure")

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        """Central wavelength, which is fixed at 2.1 microns."""
        return WavelengthFields("centralWavelength")

    def fields(
        self,
        *subfields: Union[
            Igrins2DynamicGraphQLField, "TimeSpanFields", "WavelengthFields"
        ],
    ) -> "Igrins2DynamicFields":
        """Subfields should come from the Igrins2DynamicFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Igrins2DynamicFields":
        self._alias = alias
        return self


class Igrins2ExecutionConfigFields(GraphQLField):
    """IGRINS-2 Execution Config"""

    @classmethod
    def static(cls) -> "Igrins2StaticFields":
        """IGRINS-2 static configuration"""
        return Igrins2StaticFields("static")

    @classmethod
    def acquisition(cls) -> "Igrins2ExecutionSequenceFields":
        """IGRINS-2 SVC (Slit-Viewing Camera) acquisition execution sequence. Null unless the
        observation has an SVC configuration."""
        return Igrins2ExecutionSequenceFields("acquisition")

    @classmethod
    def science(cls) -> "Igrins2ExecutionSequenceFields":
        """IGRINS-2 science execution"""
        return Igrins2ExecutionSequenceFields("science")

    def fields(
        self,
        *subfields: Union[
            Igrins2ExecutionConfigGraphQLField,
            "Igrins2ExecutionSequenceFields",
            "Igrins2StaticFields",
        ],
    ) -> "Igrins2ExecutionConfigFields":
        """Subfields should come from the Igrins2ExecutionConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Igrins2ExecutionConfigFields":
        self._alias = alias
        return self


class Igrins2ExecutionSequenceFields(GraphQLField):
    """Next atom to execute and potential future atoms."""

    @classmethod
    def next_atom(cls) -> "Igrins2AtomFields":
        """Next atom to execute."""
        return Igrins2AtomFields("nextAtom")

    @classmethod
    def possible_future(cls) -> "Igrins2AtomFields":
        """(Prefix of the) remaining atoms to execute, if any."""
        return Igrins2AtomFields("possibleFuture")

    has_more: "Igrins2ExecutionSequenceGraphQLField" = (
        Igrins2ExecutionSequenceGraphQLField("hasMore")
    )
    "Whether there are additional atoms beyond those listed in possibleFuture."

    def fields(
        self,
        *subfields: Union[Igrins2ExecutionSequenceGraphQLField, "Igrins2AtomFields"],
    ) -> "Igrins2ExecutionSequenceFields":
        """Subfields should come from the Igrins2ExecutionSequenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Igrins2ExecutionSequenceFields":
        self._alias = alias
        return self


class Igrins2LongSlitFields(GraphQLField):
    """IGRINS-2 Long Slit mode"""

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """The exposure time mode used for ITC lookup for the science sequence."""
        return ExposureTimeModeFields("exposureTimeMode")

    @classmethod
    def svc(cls) -> "Igrins2SvcConfigFields":
        """Slit-Viewing Camera (SVC) acquisition configuration. Null (the default) means
        SVC images are not saved.
        A non-null value means SVC images are saved using the
        given exposure time and telescope offset positions."""
        return Igrins2SvcConfigFields("svc")

    @classmethod
    def telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Effective telescope configs (explicit override coalesced with the default)."""
        return SlitTelescopeConfigsFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Default telescope configs: the nod-along-slit ABBA pattern,
        q = -1.25, +1.25, +1.25, -1.25 arcsec, all guided."""
        return SlitTelescopeConfigsFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Optional explicitly specified telescope configs. If set they override the
        default."""
        return SlitTelescopeConfigsFields("explicitTelescopeConfigs")

    @classmethod
    def telluric_type(cls) -> "TelluricTypeFields":
        """Telluric type configuration for this observation."""
        return TelluricTypeFields("telluricType")

    def fields(
        self,
        *subfields: Union[
            Igrins2LongSlitGraphQLField,
            "ExposureTimeModeFields",
            "Igrins2SvcConfigFields",
            "SlitTelescopeConfigsFields",
            "TelluricTypeFields",
        ],
    ) -> "Igrins2LongSlitFields":
        """Subfields should come from the Igrins2LongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Igrins2LongSlitFields":
        self._alias = alias
        return self


class Igrins2StaticFields(GraphQLField):
    """IGRINS-2 static configuration"""

    save_svc_images: "Igrins2StaticGraphQLField" = Igrins2StaticGraphQLField(
        "saveSVCImages"
    )
    "Whether to save SVC images."
    offset_mode: "Igrins2StaticGraphQLField" = Igrins2StaticGraphQLField("offsetMode")
    "Offset mode."

    def fields(self, *subfields: Igrins2StaticGraphQLField) -> "Igrins2StaticFields":
        """Subfields should come from the Igrins2StaticFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Igrins2StaticFields":
        self._alias = alias
        return self


class Igrins2StepFields(GraphQLField):
    """IGRINS-2 step with potential breakpoint"""

    @classmethod
    def instrument_config(cls) -> "Igrins2DynamicFields":
        """Instrument configuration for this step"""
        return Igrins2DynamicFields("instrumentConfig")

    id: "Igrins2StepGraphQLField" = Igrins2StepGraphQLField("id")
    "Step id"
    breakpoint: "Igrins2StepGraphQLField" = Igrins2StepGraphQLField("breakpoint")
    "Whether to pause before the execution of this step"

    @classmethod
    def step_config(cls) -> "StepConfigInterface":
        """The sequence step itself"""
        return StepConfigInterface("stepConfig")

    @classmethod
    def telescope_config(cls) -> "TelescopeConfigFields":
        """The telescope configuration at this step."""
        return TelescopeConfigFields("telescopeConfig")

    @classmethod
    def estimate(cls) -> "StepEstimateFields":
        """Time estimate for this step's execution"""
        return StepEstimateFields("estimate")

    observe_class: "Igrins2StepGraphQLField" = Igrins2StepGraphQLField("observeClass")
    "Observe class for this step"

    def fields(
        self,
        *subfields: Union[
            Igrins2StepGraphQLField,
            "Igrins2DynamicFields",
            "StepConfigInterface",
            "StepEstimateFields",
            "TelescopeConfigFields",
        ],
    ) -> "Igrins2StepFields":
        """Subfields should come from the Igrins2StepFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Igrins2StepFields":
        self._alias = alias
        return self


class Igrins2SvcConfigFields(GraphQLField):
    """IGRINS-2 Slit-Viewing Camera (SVC) acquisition configuration. A non-null value
    means SVC images are saved using the given exposure duration and telescope dither
    positions; null means SVC images are not saved."""

    @classmethod
    def exposure(cls) -> "TimeSpanFields":
        """SVC exposure time, either explicitly specified in explicitExposure or else
        taken from defaultExposure."""
        return TimeSpanFields("exposure")

    @classmethod
    def default_exposure(cls) -> "TimeSpanFields":
        """Default SVC exposure time (1.63 s)."""
        return TimeSpanFields("defaultExposure")

    @classmethod
    def explicit_exposure(cls) -> "TimeSpanFields":
        """Optional explicitly specified SVC exposure time. If set it overrides the default."""
        return TimeSpanFields("explicitExposure")

    @classmethod
    def telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Effective SVC telescope configs (explicit override coalesced with the default)."""
        return TelescopeConfigSpecFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Default SVC telescope configs: the p-offset dither (0,0) and (5,0) arcsec,
        both guided."""
        return TelescopeConfigSpecFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "TelescopeConfigSpecFields":
        """Optional explicitly specified SVC telescope configs. If set they override the
        default."""
        return TelescopeConfigSpecFields("explicitTelescopeConfigs")

    def fields(
        self,
        *subfields: Union[
            Igrins2SvcConfigGraphQLField, "TelescopeConfigSpecFields", "TimeSpanFields"
        ],
    ) -> "Igrins2SvcConfigFields":
        """Subfields should come from the Igrins2SvcConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "Igrins2SvcConfigFields":
        self._alias = alias
        return self


class ImagingConfigOptionFields(GraphQLField):
    """Describes an instrument configuration option for imaging."""

    instrument: "ImagingConfigOptionGraphQLField" = ImagingConfigOptionGraphQLField(
        "instrument"
    )
    filter_label: "ImagingConfigOptionGraphQLField" = ImagingConfigOptionGraphQLField(
        "filterLabel"
    )
    adaptive_optics: "ImagingConfigOptionGraphQLField" = (
        ImagingConfigOptionGraphQLField("adaptiveOptics")
    )
    capability: "ImagingConfigOptionGraphQLField" = ImagingConfigOptionGraphQLField(
        "capability"
    )
    "A special capability (if any) that the configuration may have."
    site: "ImagingConfigOptionGraphQLField" = ImagingConfigOptionGraphQLField("site")

    @classmethod
    def fov(cls) -> "AngleFields":
        return AngleFields("fov")

    @classmethod
    def gmos_north(cls) -> "ImagingConfigOptionGmosNorthFields":
        """For GMOS North options, the GMOS North configuration.  Null for other
        instruments."""
        return ImagingConfigOptionGmosNorthFields("gmosNorth")

    @classmethod
    def gmos_south(cls) -> "ImagingConfigOptionGmosSouthFields":
        """For GMOS South options, the GMOS South configuration.  Null for other
        instruments."""
        return ImagingConfigOptionGmosSouthFields("gmosSouth")

    @classmethod
    def flamingos_2(cls) -> "ImagingConfigOptionFlamingos2Fields":
        """For Flamingos2 options, the Flamingos2 configuration.  Null for other
        instruments."""
        return ImagingConfigOptionFlamingos2Fields("flamingos2")

    @classmethod
    def gnirs(cls) -> "ImagingConfigOptionGnirsFields":
        """For GNIRS options, the GNIRS configuration.  Null for other instruments."""
        return ImagingConfigOptionGnirsFields("gnirs")

    def fields(
        self,
        *subfields: Union[
            ImagingConfigOptionGraphQLField,
            "AngleFields",
            "ImagingConfigOptionFlamingos2Fields",
            "ImagingConfigOptionGmosNorthFields",
            "ImagingConfigOptionGmosSouthFields",
            "ImagingConfigOptionGnirsFields",
        ],
    ) -> "ImagingConfigOptionFields":
        """Subfields should come from the ImagingConfigOptionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ImagingConfigOptionFields":
        self._alias = alias
        return self


class ImagingConfigOptionFlamingos2Fields(GraphQLField):
    filter_: "ImagingConfigOptionFlamingos2GraphQLField" = (
        ImagingConfigOptionFlamingos2GraphQLField("filter")
    )

    def fields(
        self, *subfields: ImagingConfigOptionFlamingos2GraphQLField
    ) -> "ImagingConfigOptionFlamingos2Fields":
        """Subfields should come from the ImagingConfigOptionFlamingos2Fields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ImagingConfigOptionFlamingos2Fields":
        self._alias = alias
        return self


class ImagingConfigOptionGmosNorthFields(GraphQLField):
    filter_: "ImagingConfigOptionGmosNorthGraphQLField" = (
        ImagingConfigOptionGmosNorthGraphQLField("filter")
    )

    def fields(
        self, *subfields: ImagingConfigOptionGmosNorthGraphQLField
    ) -> "ImagingConfigOptionGmosNorthFields":
        """Subfields should come from the ImagingConfigOptionGmosNorthFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ImagingConfigOptionGmosNorthFields":
        self._alias = alias
        return self


class ImagingConfigOptionGmosSouthFields(GraphQLField):
    filter_: "ImagingConfigOptionGmosSouthGraphQLField" = (
        ImagingConfigOptionGmosSouthGraphQLField("filter")
    )

    def fields(
        self, *subfields: ImagingConfigOptionGmosSouthGraphQLField
    ) -> "ImagingConfigOptionGmosSouthFields":
        """Subfields should come from the ImagingConfigOptionGmosSouthFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ImagingConfigOptionGmosSouthFields":
        self._alias = alias
        return self


class ImagingConfigOptionGnirsFields(GraphQLField):
    filter_: "ImagingConfigOptionGnirsGraphQLField" = (
        ImagingConfigOptionGnirsGraphQLField("filter")
    )
    camera: "ImagingConfigOptionGnirsGraphQLField" = (
        ImagingConfigOptionGnirsGraphQLField("camera")
    )

    def fields(
        self, *subfields: ImagingConfigOptionGnirsGraphQLField
    ) -> "ImagingConfigOptionGnirsFields":
        """Subfields should come from the ImagingConfigOptionGnirsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ImagingConfigOptionGnirsFields":
        self._alias = alias
        return self


class ImagingPatternFields(GraphQLField):
    """An imaging offset pattern: the offset generators and the ordered segments that
    take positions from them.  The segments are repeated, in order, until enough
    object exposures have been collected."""

    @classmethod
    def generators(cls) -> "TelescopeConfigGeneratorFields":
        """Offset generators, which the segments refer to by their position in this list."""
        return TelescopeConfigGeneratorFields("generators")

    @classmethod
    def segments(cls) -> "ImagingSegmentFields":
        return ImagingSegmentFields("segments")

    def fields(
        self,
        *subfields: Union[
            ImagingPatternGraphQLField,
            "ImagingSegmentFields",
            "TelescopeConfigGeneratorFields",
        ],
    ) -> "ImagingPatternFields":
        """Subfields should come from the ImagingPatternFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ImagingPatternFields":
        self._alias = alias
        return self


class ImagingScienceRequirementsFields(GraphQLField):
    @classmethod
    def minimum_fov(cls) -> "AngleFields":
        """minimumFov, which may be unset by assigning a null value, or ignored by
        skipping it altogether."""
        return AngleFields("minimumFov")

    narrow_filters: "ImagingScienceRequirementsGraphQLField" = (
        ImagingScienceRequirementsGraphQLField("narrowFilters")
    )
    "narrowFilters, which may be unset by assigning a null value, or ignored by\nskipping it altogether."
    broad_filters: "ImagingScienceRequirementsGraphQLField" = (
        ImagingScienceRequirementsGraphQLField("broadFilters")
    )
    "broadFilters, which may be unset by assigning a null value, or ignored by\nskipping it altogether."
    combined_filters: "ImagingScienceRequirementsGraphQLField" = (
        ImagingScienceRequirementsGraphQLField("combinedFilters")
    )
    "combinedFilters, which may be unset by assigning a null value, or ignored by\nskipping it altogether."

    def fields(
        self, *subfields: Union[ImagingScienceRequirementsGraphQLField, "AngleFields"]
    ) -> "ImagingScienceRequirementsFields":
        """Subfields should come from the ImagingScienceRequirementsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ImagingScienceRequirementsFields":
        self._alias = alias
        return self


class ImagingSegmentFields(GraphQLField):
    """A number of positions taken from one generator, as object or sky positions."""

    generator: "ImagingSegmentGraphQLField" = ImagingSegmentGraphQLField("generator")
    "Position of the generator in the pattern's `generators` list, from 0."
    purpose: "ImagingSegmentGraphQLField" = ImagingSegmentGraphQLField("purpose")
    count: "ImagingSegmentGraphQLField" = ImagingSegmentGraphQLField("count")
    "Number of positions taken each time the pattern repeats.  Null when the\nsegment takes as many positions as the object exposures need; the pattern is\nthen run once."
    guiding: "ImagingSegmentGraphQLField" = ImagingSegmentGraphQLField("guiding")
    "Whether the positions are guided.  Null for a generator of `ENUMERATED` type,\nwhere each position has its own guide state."

    def fields(self, *subfields: ImagingSegmentGraphQLField) -> "ImagingSegmentFields":
        """Subfields should come from the ImagingSegmentFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ImagingSegmentFields":
        self._alias = alias
        return self


class ImagingVariantFields(GraphQLField):
    """The specific imaging sub-type, one of which will be defined and the remaining
    options null."""

    variant_type: "ImagingVariantGraphQLField" = ImagingVariantGraphQLField(
        "variantType"
    )

    @classmethod
    def grouped(cls) -> "GroupedImagingVariantFields":
        """Grouped mode collects all datasets for each filter before changing filters."""
        return GroupedImagingVariantFields("grouped")

    @classmethod
    def interleaved(cls) -> "InterleavedImagingVariantFields":
        """Interleaved mode cycles through all filters repeatedly."""
        return InterleavedImagingVariantFields("interleaved")

    @classmethod
    def pre_imaging(cls) -> "PreImagingVariantFields":
        """PreImaging mode is used for MOS mask creation."""
        return PreImagingVariantFields("preImaging")

    def fields(
        self,
        *subfields: Union[
            ImagingVariantGraphQLField,
            "GroupedImagingVariantFields",
            "InterleavedImagingVariantFields",
            "PreImagingVariantFields",
        ],
    ) -> "ImagingVariantFields":
        """Subfields should come from the ImagingVariantFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ImagingVariantFields":
        self._alias = alias
        return self


class InsertSmartGcalResultFields(GraphQLField):
    """The result of inserting smart GCAL steps into a sequence."""

    @classmethod
    def observation(cls) -> "ObservationFields":
        """The observation whose sequence was edited."""
        return ObservationFields("observation")

    step_ids: "InsertSmartGcalResultGraphQLField" = InsertSmartGcalResultGraphQLField(
        "stepIds"
    )
    "Ids of the inserted GCAL steps, in the order in which they appear in the\nsequence.  The last may be used as the `afterStepId` of a subsequent\n`insertSmartGcal` in order to add more steps after these."

    def fields(
        self, *subfields: Union[InsertSmartGcalResultGraphQLField, "ObservationFields"]
    ) -> "InsertSmartGcalResultFields":
        """Subfields should come from the InsertSmartGcalResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "InsertSmartGcalResultFields":
        self._alias = alias
        return self


class InterleavedImagingVariantFields(GraphQLField):
    """When doing "interleaved" filter imaging, the sequence repeatedly alternates
    through the set of filters in use."""

    @classmethod
    def pattern(cls) -> "ImagingPatternFields":
        """Where the telescope is positioned for each exposure, and in which order
        object and sky positions are taken."""
        return ImagingPatternFields("pattern")

    round_up: "InterleavedImagingVariantGraphQLField" = (
        InterleavedImagingVariantGraphQLField("roundUp")
    )
    "When true every repetition of the pattern is completed, so more object\nexposures than requested may be collected.  When false the object exposures\nstop at the requested number, and the sky positions of the repetition that is\nunder way are still taken."
    exposures_per_offset: "InterleavedImagingVariantGraphQLField" = (
        InterleavedImagingVariantGraphQLField("exposuresPerOffset")
    )
    "Number of consecutive science exposures to collect in one filter at each\nobject offset position before moving on to the next filter and position.  A\nfilter's final position may receive fewer exposures so that its overall\nexposure count is honored."

    def fields(
        self,
        *subfields: Union[
            InterleavedImagingVariantGraphQLField, "ImagingPatternFields"
        ],
    ) -> "InterleavedImagingVariantFields":
        """Subfields should come from the InterleavedImagingVariantFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "InterleavedImagingVariantFields":
        self._alias = alias
        return self


class ItcInterface(GraphQLField):
    """ITC results for a particular observation, including relevant instrument
    configurations and targets.  There are specific instances for each `ItcType`."""

    itc_type: "ItcGraphQLField" = ItcGraphQLField("itcType")
    "The type of the Itc results."

    def fields(self, *subfields: ItcGraphQLField) -> "ItcInterface":
        """Subfields should come from the ItcInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcInterface":
        self._alias = alias
        return self

    def on(self, type_name: str, *subfields: GraphQLField) -> "ItcInterface":
        self._inline_fragments[type_name] = subfields
        return self


class ItcFlamingos2ImagingFields(GraphQLField):
    """Flamingos 2 imaging ITC results.  Here each filter is paired with its result
    set."""

    itc_type: "ItcFlamingos2ImagingGraphQLField" = ItcFlamingos2ImagingGraphQLField(
        "itcType"
    )
    "The type of the Itc results."

    @classmethod
    def flamingos_2_imaging_science(cls) -> "ItcFlamingos2ImagingResultSetFields":
        return ItcFlamingos2ImagingResultSetFields("flamingos2ImagingScience")

    def fields(
        self,
        *subfields: Union[
            ItcFlamingos2ImagingGraphQLField, "ItcFlamingos2ImagingResultSetFields"
        ],
    ) -> "ItcFlamingos2ImagingFields":
        """Subfields should come from the ItcFlamingos2ImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcFlamingos2ImagingFields":
        self._alias = alias
        return self


class ItcFlamingos2ImagingResultSetFields(GraphQLField):
    """Combines a Flamingos 2 filter with an `ItcResultSet`. In other words, ITC
    results for all targets but a single filter."""

    filter_: "ItcFlamingos2ImagingResultSetGraphQLField" = (
        ItcFlamingos2ImagingResultSetGraphQLField("filter")
    )

    @classmethod
    def results(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("results")

    def fields(
        self,
        *subfields: Union[
            ItcFlamingos2ImagingResultSetGraphQLField, "ItcResultSetFields"
        ],
    ) -> "ItcFlamingos2ImagingResultSetFields":
        """Subfields should come from the ItcFlamingos2ImagingResultSetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcFlamingos2ImagingResultSetFields":
        self._alias = alias
        return self


class ItcGhostIfuFields(GraphQLField):
    """GHOST IFU ITC results.  Each channel is paired with its result set."""

    itc_type: "ItcGhostIfuGraphQLField" = ItcGhostIfuGraphQLField("itcType")
    "The type of the Itc results."

    @classmethod
    def red(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("red")

    @classmethod
    def blue(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("blue")

    def fields(
        self, *subfields: Union[ItcGhostIfuGraphQLField, "ItcResultSetFields"]
    ) -> "ItcGhostIfuFields":
        """Subfields should come from the ItcGhostIfuFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcGhostIfuFields":
        self._alias = alias
        return self


class ItcGmosNorthImagingFields(GraphQLField):
    """GMOS North imaging ITC results.  Here each filter is paired with its result
    set."""

    itc_type: "ItcGmosNorthImagingGraphQLField" = ItcGmosNorthImagingGraphQLField(
        "itcType"
    )
    "The type of the Itc results."

    @classmethod
    def gmos_north_imaging_science(cls) -> "ItcGmosNorthImagingResultSetFields":
        return ItcGmosNorthImagingResultSetFields("gmosNorthImagingScience")

    def fields(
        self,
        *subfields: Union[
            ItcGmosNorthImagingGraphQLField, "ItcGmosNorthImagingResultSetFields"
        ],
    ) -> "ItcGmosNorthImagingFields":
        """Subfields should come from the ItcGmosNorthImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcGmosNorthImagingFields":
        self._alias = alias
        return self


class ItcGmosNorthImagingResultSetFields(GraphQLField):
    """Combines a GMOS North filter with an `ItcResultSet`. In other words, ITC
    results for all targets but a single filter."""

    filter_: "ItcGmosNorthImagingResultSetGraphQLField" = (
        ItcGmosNorthImagingResultSetGraphQLField("filter")
    )

    @classmethod
    def results(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("results")

    def fields(
        self,
        *subfields: Union[
            ItcGmosNorthImagingResultSetGraphQLField, "ItcResultSetFields"
        ],
    ) -> "ItcGmosNorthImagingResultSetFields":
        """Subfields should come from the ItcGmosNorthImagingResultSetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcGmosNorthImagingResultSetFields":
        self._alias = alias
        return self


class ItcGmosSouthImagingFields(GraphQLField):
    """GMOS South imaging ITC results.  Here each filter is paired with its result
    set."""

    itc_type: "ItcGmosSouthImagingGraphQLField" = ItcGmosSouthImagingGraphQLField(
        "itcType"
    )
    "The type of the Itc results."

    @classmethod
    def gmos_south_imaging_science(cls) -> "ItcGmosSouthImagingResultSetFields":
        return ItcGmosSouthImagingResultSetFields("gmosSouthImagingScience")

    def fields(
        self,
        *subfields: Union[
            ItcGmosSouthImagingGraphQLField, "ItcGmosSouthImagingResultSetFields"
        ],
    ) -> "ItcGmosSouthImagingFields":
        """Subfields should come from the ItcGmosSouthImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcGmosSouthImagingFields":
        self._alias = alias
        return self


class ItcGmosSouthImagingResultSetFields(GraphQLField):
    """Combines a GMOS South filter with an `ItcResultSet`. In other words, ITC
    results for all targets but a single filter."""

    filter_: "ItcGmosSouthImagingResultSetGraphQLField" = (
        ItcGmosSouthImagingResultSetGraphQLField("filter")
    )

    @classmethod
    def results(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("results")

    def fields(
        self,
        *subfields: Union[
            ItcGmosSouthImagingResultSetGraphQLField, "ItcResultSetFields"
        ],
    ) -> "ItcGmosSouthImagingResultSetFields":
        """Subfields should come from the ItcGmosSouthImagingResultSetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcGmosSouthImagingResultSetFields":
        self._alias = alias
        return self


class ItcGnirsImagingFields(GraphQLField):
    """GNIRS imaging ITC results.  Here each filter is paired with its result set."""

    itc_type: "ItcGnirsImagingGraphQLField" = ItcGnirsImagingGraphQLField("itcType")
    "The type of the Itc results."

    @classmethod
    def acquisition(cls) -> "ItcResultSetFields":
        """The ITC results for the acquisition sequence, which is sized by its own ITC
        calculation rather than by any of the science results.  GNIRS acquisitions
        fold every exposure the ITC asks for into the coadds of a single step, so the
        `total` signal-to-noise is what that step delivers.  Null when the
        observation has no acquisition ITC result."""
        return ItcResultSetFields("acquisition")

    @classmethod
    def gnirs_imaging_science(cls) -> "ItcGnirsImagingResultSetFields":
        return ItcGnirsImagingResultSetFields("gnirsImagingScience")

    def fields(
        self,
        *subfields: Union[
            ItcGnirsImagingGraphQLField,
            "ItcGnirsImagingResultSetFields",
            "ItcResultSetFields",
        ],
    ) -> "ItcGnirsImagingFields":
        """Subfields should come from the ItcGnirsImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcGnirsImagingFields":
        self._alias = alias
        return self


class ItcGnirsImagingResultSetFields(GraphQLField):
    """Combines a GNIRS filter with an `ItcResultSet`. In other words, ITC results
    for all targets but a single filter."""

    filter_: "ItcGnirsImagingResultSetGraphQLField" = (
        ItcGnirsImagingResultSetGraphQLField("filter")
    )

    @classmethod
    def results(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("results")

    def fields(
        self,
        *subfields: Union[ItcGnirsImagingResultSetGraphQLField, "ItcResultSetFields"],
    ) -> "ItcGnirsImagingResultSetFields":
        """Subfields should come from the ItcGnirsImagingResultSetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcGnirsImagingResultSetFields":
        self._alias = alias
        return self


class ItcGnirsSpectroscopyFields(GraphQLField):
    """GNIRS spectroscopy ITC results: one result set per entry in the observation's
    central wavelength list, in the same order, so the nth element here corresponds
    to the nth `centralWavelengths` element.  Each entry is a separate configuration,
    and a central wavelength may therefore appear more than once."""

    itc_type: "ItcGnirsSpectroscopyGraphQLField" = ItcGnirsSpectroscopyGraphQLField(
        "itcType"
    )
    "The type of the Itc results."

    @classmethod
    def acquisition(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("acquisition")

    @classmethod
    def gnirs_spectroscopy_science(cls) -> "ItcGnirsSpectroscopyResultSetFields":
        return ItcGnirsSpectroscopyResultSetFields("gnirsSpectroscopyScience")

    def fields(
        self,
        *subfields: Union[
            ItcGnirsSpectroscopyGraphQLField,
            "ItcGnirsSpectroscopyResultSetFields",
            "ItcResultSetFields",
        ],
    ) -> "ItcGnirsSpectroscopyFields":
        """Subfields should come from the ItcGnirsSpectroscopyFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcGnirsSpectroscopyFields":
        self._alias = alias
        return self


class ItcGnirsSpectroscopyResultSetFields(GraphQLField):
    """Combines a GNIRS spectroscopy central wavelength with an `ItcResultSet`. In
    other words, ITC results for all targets but a single entry in the observation's
    central wavelength list.  The wavelength does not identify the entry, since it
    may be repeated; see `ItcGnirsSpectroscopy.gnirsSpectroscopyScience`."""

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        return WavelengthFields("centralWavelength")

    @classmethod
    def results(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("results")

    def fields(
        self,
        *subfields: Union[
            ItcGnirsSpectroscopyResultSetGraphQLField,
            "ItcResultSetFields",
            "WavelengthFields",
        ],
    ) -> "ItcGnirsSpectroscopyResultSetFields":
        """Subfields should come from the ItcGnirsSpectroscopyResultSetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcGnirsSpectroscopyResultSetFields":
        self._alias = alias
        return self


class ItcPeakPixelFields(GraphQLField):
    """The brightest pixel found by the ITC, taken across the CCDs it reported."""

    flux: "ItcPeakPixelGraphQLField" = ItcPeakPixelGraphQLField("flux")
    "The maximum, across the CCDs, of each CCD's peak pixel flux: the highest\nelectron count in any single pixel."
    adu: "ItcPeakPixelGraphQLField" = ItcPeakPixelGraphQLField("adu")
    "The maximum, across the CCDs, of each CCD's peak pixel flux converted to ADU\nusing that CCD's own amplifier gain."

    def fields(self, *subfields: ItcPeakPixelGraphQLField) -> "ItcPeakPixelFields":
        """Subfields should come from the ItcPeakPixelFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcPeakPixelFields":
        self._alias = alias
        return self


class ItcResultFields(GraphQLField):
    """An ITC result for a single target."""

    target_id: "ItcResultGraphQLField" = ItcResultGraphQLField("targetId")

    @classmethod
    def exposure_time(cls) -> "TimeSpanFields":
        """Exposure time of a single exposure (per coadd, for instruments with coadds)."""
        return TimeSpanFields("exposureTime")

    frame_count: "ItcResultGraphQLField" = ItcResultGraphQLField("frameCount")
    "Number of frames to take. A frame is what the detector delivers: `coadds`\nexposures summed on chip. Without coadds a frame is one exposure."
    coadds: "ItcResultGraphQLField" = ItcResultGraphQLField("coadds")
    "Coadds per frame.  Chosen by the ITC in signal-to-noise mode, the requested\nvalue in time-and-count mode, and 1 for instruments without coadds."
    exposure_count: "ItcResultGraphQLField" = ItcResultGraphQLField("exposureCount")
    gnirs_read_mode: "ItcResultGraphQLField" = ItcResultGraphQLField("gnirsReadMode")
    "The GNIRS read mode this result was computed with: chosen by the ITC in\nsignal-to-noise mode, the requested one in time-and-count mode. Null for\nother instruments and for results stored before this field was implemented."
    flamingos_2_read_mode: "ItcResultGraphQLField" = ItcResultGraphQLField(
        "flamingos2ReadMode"
    )
    "The Flamingos 2 read mode this result was computed with: chosen by the ITC in\nsignal-to-noise mode, the requested one in time-and-count mode. Null for\nother instruments and for results stored before this field was implemented."

    @classmethod
    def signal_to_noise_at(cls) -> "SignalToNoiseAtFields":
        return SignalToNoiseAtFields("signalToNoiseAt")

    @classmethod
    def peak_pixel(cls) -> "ItcPeakPixelFields":
        """The brightest pixel the ITC found, as computed for a single exposure.  Null
        when the ITC reported no CCD data or a frozen row.
        For an acquisition whose exposure time was clamped to the instrument's acquisition
        limits, this is what the ITC computed for the unclamped time, so it may disagree
        with the exposure time reported alongside it."""
        return ItcPeakPixelFields("peakPixel")

    def fields(
        self,
        *subfields: Union[
            ItcResultGraphQLField,
            "ItcPeakPixelFields",
            "SignalToNoiseAtFields",
            "TimeSpanFields",
        ],
    ) -> "ItcResultFields":
        """Subfields should come from the ItcResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcResultFields":
        self._alias = alias
        return self


class ItcResultSetFields(GraphQLField):
    """Contains the result of calling the ITC for all targets, but a single instrument
    configuration.  Since the observation may contain multiple targets, there may
    be multiple results. The "selected" field contains the representative result
    for all targets.  If a signal-to-noise target has been chosen for the
    observation (see `TargetEnvironment.explicitSignalToNoiseTarget`), that target's result
    is used.  Otherwise the brightest target (the one requiring the shortest
    exposure time) is used.  If there is a mix of failures and successes, the
    overall "selected" result will be a failure. The "all" field contains results
    for all targets regardless."""

    @classmethod
    def selected(cls) -> "ItcResultFields":
        return ItcResultFields("selected")

    @classmethod
    def all(cls) -> "ItcResultFields":
        return ItcResultFields("all")

    index: "ItcResultSetGraphQLField" = ItcResultSetGraphQLField("index")

    def fields(
        self, *subfields: Union[ItcResultSetGraphQLField, "ItcResultFields"]
    ) -> "ItcResultSetFields":
        """Subfields should come from the ItcResultSetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcResultSetFields":
        self._alias = alias
        return self


class ItcScienceOnlySpectroscopyFields(GraphQLField):
    """ITC results for spectroscopy observations that have no acquisition estimate:
    IGRINS-2.  Its SVC acquisition sequence, when present, uses the SVC exposure
    time configuration."""

    itc_type: "ItcScienceOnlySpectroscopyGraphQLField" = (
        ItcScienceOnlySpectroscopyGraphQLField("itcType")
    )
    "The type of the Itc results."

    @classmethod
    def spectroscopy_science(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("spectroscopyScience")

    def fields(
        self,
        *subfields: Union[ItcScienceOnlySpectroscopyGraphQLField, "ItcResultSetFields"],
    ) -> "ItcScienceOnlySpectroscopyFields":
        """Subfields should come from the ItcScienceOnlySpectroscopyFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcScienceOnlySpectroscopyFields":
        self._alias = alias
        return self


class ItcSpectroscopyFields(GraphQLField):
    """ITC results for spectroscopy observations."""

    itc_type: "ItcSpectroscopyGraphQLField" = ItcSpectroscopyGraphQLField("itcType")
    "The type of the Itc results."

    @classmethod
    def acquisition(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("acquisition")

    @classmethod
    def spectroscopy_science(cls) -> "ItcResultSetFields":
        return ItcResultSetFields("spectroscopyScience")

    def fields(
        self, *subfields: Union[ItcSpectroscopyGraphQLField, "ItcResultSetFields"]
    ) -> "ItcSpectroscopyFields":
        """Subfields should come from the ItcSpectroscopyFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ItcSpectroscopyFields":
        self._alias = alias
        return self


class KeckCallPropertiesFields(GraphQLField):
    """Keck-specific call for proposals properties.  Note, properties shared across all
    observatories are found in the `CallForProposals` type."""

    instruments: "KeckCallPropertiesGraphQLField" = KeckCallPropertiesGraphQLField(
        "instruments"
    )
    "When specified, the observations executed in this Call will only use these\ninstruments.  When not specified, all otherwise available instruments may be\nused."

    @classmethod
    def coordinate_limits(cls) -> "CoordinateLimitsFields":
        """Coordinate limits, associated with Keck, for targets that may be observed in
        this Call for Proposals."""
        return CoordinateLimitsFields("coordinateLimits")

    def fields(
        self,
        *subfields: Union[KeckCallPropertiesGraphQLField, "CoordinateLimitsFields"],
    ) -> "KeckCallPropertiesFields":
        """Subfields should come from the KeckCallPropertiesFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "KeckCallPropertiesFields":
        self._alias = alias
        return self


class KeckProgramReferenceFields(GraphQLField):
    """Reference for a Keck time-exchange program."""

    label: "KeckProgramReferenceGraphQLField" = KeckProgramReferenceGraphQLField(
        "label"
    )
    type_: "KeckProgramReferenceGraphQLField" = KeckProgramReferenceGraphQLField("type")
    semester: "KeckProgramReferenceGraphQLField" = KeckProgramReferenceGraphQLField(
        "semester"
    )
    semester_index: "KeckProgramReferenceGraphQLField" = (
        KeckProgramReferenceGraphQLField("semesterIndex")
    )

    def fields(
        self, *subfields: KeckProgramReferenceGraphQLField
    ) -> "KeckProgramReferenceFields":
        """Subfields should come from the KeckProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "KeckProgramReferenceFields":
        self._alias = alias
        return self


class KeckProposalTypeFields(GraphQLField):
    """Proposal properties for an exchange proposal requesting time at Keck."""

    min_percent_time: "KeckProposalTypeGraphQLField" = KeckProposalTypeGraphQLField(
        "minPercentTime"
    )
    "Minimum percentage of observing time required to consider this proposal\nsuccessful."

    @classmethod
    def partner_splits(cls) -> "PartnerSplitFields":
        """Describes how time for the program will be apportioned across partners."""
        return PartnerSplitFields("partnerSplits")

    def fields(
        self, *subfields: Union[KeckProposalTypeGraphQLField, "PartnerSplitFields"]
    ) -> "KeckProposalTypeFields":
        """Subfields should come from the KeckProposalTypeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "KeckProposalTypeFields":
        self._alias = alias
        return self


class LargeProgramFields(GraphQLField):
    """Proposal properties for Large Program CallForProposals."""

    science_subtype: "LargeProgramGraphQLField" = LargeProgramGraphQLField(
        "scienceSubtype"
    )
    "The science type of this Call for Proposals."
    min_percent_time: "LargeProgramGraphQLField" = LargeProgramGraphQLField(
        "minPercentTime"
    )
    "Minimum percentage of observing time (first semester) required to consider this\nproposal successful."
    min_percent_total_time: "LargeProgramGraphQLField" = LargeProgramGraphQLField(
        "minPercentTotalTime"
    )
    "Minimum percentage of the total observing time (over all semesters) required\nto consider this proposal successful."

    @classmethod
    def total_time(cls) -> "TimeSpanFields":
        """Total time requested (over multiple all semesters) for this proposal."""
        return TimeSpanFields("totalTime")

    @classmethod
    def aeon_multi_facility(cls) -> "AeonMultiFacilityFields":
        """The AEON/Multi-facility aspects of this proposal.  Null unless the proposal
        is part of the AEON/Multi-facility program."""
        return AeonMultiFacilityFields("aeonMultiFacility")

    jwst_synergy: "LargeProgramGraphQLField" = LargeProgramGraphQLField("jwstSynergy")
    "Whether this proposal has JWST synergy."

    def fields(
        self,
        *subfields: Union[
            LargeProgramGraphQLField, "AeonMultiFacilityFields", "TimeSpanFields"
        ],
    ) -> "LargeProgramFields":
        """Subfields should come from the LargeProgramFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "LargeProgramFields":
        self._alias = alias
        return self


class LibraryProgramReferenceFields(GraphQLField):
    label: "LibraryProgramReferenceGraphQLField" = LibraryProgramReferenceGraphQLField(
        "label"
    )
    type_: "LibraryProgramReferenceGraphQLField" = LibraryProgramReferenceGraphQLField(
        "type"
    )
    description: "LibraryProgramReferenceGraphQLField" = (
        LibraryProgramReferenceGraphQLField("description")
    )
    instrument: "LibraryProgramReferenceGraphQLField" = (
        LibraryProgramReferenceGraphQLField("instrument")
    )

    def fields(
        self, *subfields: LibraryProgramReferenceGraphQLField
    ) -> "LibraryProgramReferenceFields":
        """Subfields should come from the LibraryProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "LibraryProgramReferenceFields":
        self._alias = alias
        return self


class LineFluxIntegratedFields(GraphQLField):
    value: "LineFluxIntegratedGraphQLField" = LineFluxIntegratedGraphQLField("value")
    units: "LineFluxIntegratedGraphQLField" = LineFluxIntegratedGraphQLField("units")

    def fields(
        self, *subfields: LineFluxIntegratedGraphQLField
    ) -> "LineFluxIntegratedFields":
        """Subfields should come from the LineFluxIntegratedFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "LineFluxIntegratedFields":
        self._alias = alias
        return self


class LineFluxSurfaceFields(GraphQLField):
    value: "LineFluxSurfaceGraphQLField" = LineFluxSurfaceGraphQLField("value")
    units: "LineFluxSurfaceGraphQLField" = LineFluxSurfaceGraphQLField("units")

    def fields(
        self, *subfields: LineFluxSurfaceGraphQLField
    ) -> "LineFluxSurfaceFields":
        """Subfields should come from the LineFluxSurfaceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "LineFluxSurfaceFields":
        self._alias = alias
        return self


class LinkUserResultFields(GraphQLField):
    @classmethod
    def user(cls) -> "ProgramUserFields":
        return ProgramUserFields("user")

    def fields(
        self, *subfields: Union[LinkUserResultGraphQLField, "ProgramUserFields"]
    ) -> "LinkUserResultFields":
        """Subfields should come from the LinkUserResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "LinkUserResultFields":
        self._alias = alias
        return self


class MaskDefinitionFields(GraphQLField):
    """The design read from a MOS mask attachment's file (ODF/MDF): the instrument
    the mask was cut for, the position angle it must be observed at, and its
    slits."""

    name: "MaskDefinitionGraphQLField" = MaskDefinitionGraphQLField("name")
    "The mask name of the attachment."
    instrument: "MaskDefinitionGraphQLField" = MaskDefinitionGraphQLField("instrument")
    "The instrument the mask was designed for."
    pixel_scale: "MaskDefinitionGraphQLField" = MaskDefinitionGraphQLField("pixelScale")
    "Nominal plate scale of the pre-image, in arcseconds per pixel."

    @classmethod
    def pointing(cls) -> "CoordinatesFields":
        """Pointing centre of the pre-image the mask was designed on."""
        return CoordinatesFields("pointing")

    @classmethod
    def position_angle(cls) -> "AngleFields":
        """The position angle the mask must be observed at."""
        return AngleFields("positionAngle")

    dispersion_direction: "MaskDefinitionGraphQLField" = MaskDefinitionGraphQLField(
        "dispersionDirection"
    )
    "Axis along which the instrument spreads a spectrum, in pre-image detector\ncoordinates.  It decides how the design's x and y columns were read: a\nslit's width is its extent along the dispersion direction, its length the\nextent across it."

    @classmethod
    def slits(cls) -> "MaskSlitFields":
        """Every aperture in the design, acquisition boxes included."""
        return MaskSlitFields("slits")

    science_slit_count: "MaskDefinitionGraphQLField" = MaskDefinitionGraphQLField(
        "scienceSlitCount"
    )
    "Number of science slits in the design, alignment-star boxes excluded."
    acquisition_slit_count: "MaskDefinitionGraphQLField" = MaskDefinitionGraphQLField(
        "acquisitionSlitCount"
    )
    "Number of alignment-star boxes in the design."

    @classmethod
    def average_slit_width(cls) -> "AngleFields":
        """Mean width of the science slits.  Alignment-star boxes are excluded so
        their wide boxes do not skew the mean, and a design with no science slits
        has no average."""
        return AngleFields("averageSlitWidth")

    @classmethod
    def nod_and_shuffle(cls) -> "MaskNodAndShuffleFields":
        """The nod & shuffle design of the mask, null when it was not designed for nod
        & shuffle.  Also null for masks uploaded before the design was recorded."""
        return MaskNodAndShuffleFields("nodAndShuffle")

    def fields(
        self,
        *subfields: Union[
            MaskDefinitionGraphQLField,
            "AngleFields",
            "CoordinatesFields",
            "MaskNodAndShuffleFields",
            "MaskSlitFields",
        ],
    ) -> "MaskDefinitionFields":
        """Subfields should come from the MaskDefinitionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "MaskDefinitionFields":
        self._alias = alias
        return self


class MaskNodAndShuffleFields(GraphQLField):
    """The nod & shuffle design of a MOS mask: micro shuffle, where every science
    slit has the same length, or band shuffle, where slits are confined to bands."""

    shuffle_distance: "MaskNodAndShuffleGraphQLField" = MaskNodAndShuffleGraphQLField(
        "shuffleDistance"
    )
    "Charge shuffle distance the mask was designed for, in unbinned pixels."
    binning: "MaskNodAndShuffleGraphQLField" = MaskNodAndShuffleGraphQLField("binning")
    "Detector binning the design assumes."

    @classmethod
    def slit_length(cls) -> "AngleFields":
        """Micro shuffle: the length of every science slit.  Null for band shuffle."""
        return AngleFields("slitLength")

    band_size: "MaskNodAndShuffleGraphQLField" = MaskNodAndShuffleGraphQLField(
        "bandSize"
    )
    "Band shuffle: height of a science band, in unbinned pixels.  Null for micro\nshuffle."
    band_offset: "MaskNodAndShuffleGraphQLField" = MaskNodAndShuffleGraphQLField(
        "bandOffset"
    )
    "Band shuffle: offset of the band pattern, in unbinned pixels.  Null for\nmicro shuffle."

    def fields(
        self, *subfields: Union[MaskNodAndShuffleGraphQLField, "AngleFields"]
    ) -> "MaskNodAndShuffleFields":
        """Subfields should come from the MaskNodAndShuffleFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "MaskNodAndShuffleFields":
        self._alias = alias
        return self


class MaskSlitFields(GraphQLField):
    """One aperture of a MOS mask design.  The width is always the extent along the
    dispersion direction (horizontal for GMOS-S/N, vertical for FLAMINGOS2) and
    the length the extent across it."""

    id: "MaskSlitGraphQLField" = MaskSlitGraphQLField("id")
    "Object identifier, unique within the mask."

    @classmethod
    def coordinates(cls) -> "CoordinatesFields":
        """Sky position of the object the slit targets."""
        return CoordinatesFields("coordinates")

    x: "MaskSlitGraphQLField" = MaskSlitGraphQLField("x")
    "Object centroid on the pre-image along the detector x axis, in pixels\n(`x_ccd` in the design file).  Fractional: it is a measured centroid, not a\npixel index."
    y: "MaskSlitGraphQLField" = MaskSlitGraphQLField("y")
    "Object centroid on the pre-image along the detector y axis, in pixels\n(`y_ccd` in the design file)."

    @classmethod
    def width(cls) -> "AngleFields":
        """Extent along the dispersion direction."""
        return AngleFields("width")

    @classmethod
    def length(cls) -> "AngleFields":
        """Extent across the dispersion direction."""
        return AngleFields("length")

    @classmethod
    def offset_along_slit(cls) -> "AngleFields":
        """Displacement of the slit from the object along the slit's length.  A signed
        quantity: the slit may be slid either way, and negative displacements are
        rendered in the signed representation (-1.5 arcseconds reads as -1.5), not
        wrapped to just under a full turn."""
        return AngleFields("offsetAlongSlit")

    @classmethod
    def offset_across_slit(cls) -> "AngleFields":
        """Displacement of the slit from the object across its width.  A non-zero value
        drives a point source off the slit and loses flux.  A signed quantity,
        rendered in the signed representation like `offsetAlongSlit`."""
        return AngleFields("offsetAcrossSlit")

    @classmethod
    def tilt(cls) -> "AngleFields":
        """Slit position angle, counter-clockwise positive.  A signed quantity bounded
        to 45 degrees either way, rendered in the signed representation like
        `offsetAlongSlit`."""
        return AngleFields("tilt")

    priority: "MaskSlitGraphQLField" = MaskSlitGraphQLField("priority")
    "Placement priority of the object.  ACQUISITION marks an alignment-star box\nrather than a science slit."

    def fields(
        self,
        *subfields: Union[MaskSlitGraphQLField, "AngleFields", "CoordinatesFields"],
    ) -> "MaskSlitFields":
        """Subfields should come from the MaskSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "MaskSlitFields":
        self._alias = alias
        return self


class MonitoringProgramReferenceFields(GraphQLField):
    label: "MonitoringProgramReferenceGraphQLField" = (
        MonitoringProgramReferenceGraphQLField("label")
    )
    type_: "MonitoringProgramReferenceGraphQLField" = (
        MonitoringProgramReferenceGraphQLField("type")
    )
    instrument: "MonitoringProgramReferenceGraphQLField" = (
        MonitoringProgramReferenceGraphQLField("instrument")
    )
    semester: "MonitoringProgramReferenceGraphQLField" = (
        MonitoringProgramReferenceGraphQLField("semester")
    )
    semester_index: "MonitoringProgramReferenceGraphQLField" = (
        MonitoringProgramReferenceGraphQLField("semesterIndex")
    )

    def fields(
        self, *subfields: MonitoringProgramReferenceGraphQLField
    ) -> "MonitoringProgramReferenceFields":
        """Subfields should come from the MonitoringProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "MonitoringProgramReferenceFields":
        self._alias = alias
        return self


class MosMaskSelectResultFields(GraphQLField):
    """The matching MOS mask attachments, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "AttachmentFields":
        """Matching MOS mask attachments up to the return size limit of 1000."""
        return AttachmentFields("matches")

    has_more: "MosMaskSelectResultGraphQLField" = MosMaskSelectResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self, *subfields: Union[MosMaskSelectResultGraphQLField, "AttachmentFields"]
    ) -> "MosMaskSelectResultFields":
        """Subfields should come from the MosMaskSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "MosMaskSelectResultFields":
        self._alias = alias
        return self


class NonsiderealFields(GraphQLField):
    des: "NonsiderealGraphQLField" = NonsiderealGraphQLField("des")
    "Human readable designation that discriminates among ephemeris keys of the same type."
    key_type: "NonsiderealGraphQLField" = NonsiderealGraphQLField("keyType")
    "Nonsidereal target lookup type."
    key: "NonsiderealGraphQLField" = NonsiderealGraphQLField("key")
    "Synthesis of `keyType` and `des`"

    def fields(self, *subfields: NonsiderealGraphQLField) -> "NonsiderealFields":
        """Subfields should come from the NonsiderealFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "NonsiderealFields":
        self._alias = alias
        return self


class ObservationFields(GraphQLField):
    id: "ObservationGraphQLField" = ObservationGraphQLField("id")
    "Observation ID"
    existence: "ObservationGraphQLField" = ObservationGraphQLField("existence")
    "DELETED or PRESENT"

    @classmethod
    def reference(cls) -> "ObservationReferenceFields":
        """Observation reference, if any (requires the existence of a reference for the
        program itself)."""
        return ObservationReferenceFields("reference")

    index: "ObservationGraphQLField" = ObservationGraphQLField("index")
    "Observation index, relative to other observations in the same program."
    title: "ObservationGraphQLField" = ObservationGraphQLField("title")
    "Observation title generated from id and targets"
    subtitle: "ObservationGraphQLField" = ObservationGraphQLField("subtitle")
    "User-supplied observation-identifying detail information"
    science_band: "ObservationGraphQLField" = ObservationGraphQLField("scienceBand")
    "Observations are associated with a science band once time has been allocated\nto a program."
    observation_time: "ObservationGraphQLField" = ObservationGraphQLField(
        "observationTime"
    )
    "Reference time used for execution and visualization and time-dependent calculations\n(e.g., average parallactic angle and guide star selection)"

    @classmethod
    def observation_duration(cls) -> "TimeSpanFields":
        """Used in conjunction with observationTime for time-dependentent calulations. If not
        set, the remaining observation execution time will be used."""
        return TimeSpanFields("observationDuration")

    @classmethod
    def pos_angle_constraint(cls) -> "PosAngleConstraintFields":
        """Position angle constraint, if any."""
        return PosAngleConstraintFields("posAngleConstraint")

    @classmethod
    def program(cls) -> "ProgramFields":
        """The program that contains this observation"""
        return ProgramFields("program")

    @classmethod
    def target_environment(cls) -> "TargetEnvironmentFields":
        """The observation's target(s)"""
        return TargetEnvironmentFields("targetEnvironment")

    @classmethod
    def constraint_set(cls) -> "ConstraintSetFields":
        """The constraint set for the observation"""
        return ConstraintSetFields("constraintSet")

    @classmethod
    def timing_windows(cls) -> "TimingWindowFields":
        """Deprecated (using `schedulingConstraints` instead).  Observation timing
        windows."""
        return TimingWindowFields("timingWindows")

    @classmethod
    def scheduling_constraints(cls) -> "SchedulingConstraintsFields":
        """Observation scheduling constraints."""
        return SchedulingConstraintsFields("schedulingConstraints")

    @classmethod
    def attachments(cls) -> "AttachmentFields":
        """attachments"""
        return AttachmentFields("attachments")

    @classmethod
    def science_requirements(cls) -> "ScienceRequirementsFields":
        """The top level science requirements"""
        return ScienceRequirementsFields("scienceRequirements")

    @classmethod
    def observing_mode(cls) -> "ObservingModeFields":
        """The science configuration"""
        return ObservingModeFields("observingMode")

    instrument: "ObservationGraphQLField" = ObservationGraphQLField("instrument")
    "The instrument in use for this observation, if the observing mode is set."

    @classmethod
    def execution(cls) -> "ExecutionFields":
        """Execution sequence and runtime artifacts"""
        return ExecutionFields("execution")

    @classmethod
    def itc(cls) -> "ItcInterface":
        """The ITC result for this observation, assuming it has associated target(s)
        and a selected observing mode."""
        return ItcInterface("itc")

    group_id: "ObservationGraphQLField" = ObservationGraphQLField("groupId")
    "Enclosing group, if any."
    group_index: "ObservationGraphQLField" = ObservationGraphQLField("groupIndex")
    "Index in enclosing group or at the top level if ungrouped. If left unspecified on creation, observation will be added last in its enclosing group or at the top level. Cannot be set to null."
    calibration_role: "ObservationGraphQLField" = ObservationGraphQLField(
        "calibrationRole"
    )
    "The Calibration role of this observation"
    is_user_defined_telluric: "ObservationGraphQLField" = ObservationGraphQLField(
        "isUserDefinedTelluric"
    )
    "Whether this is a telluric calibration whose target and configuration the\nuser defines (science telluric type USER_DEFINED).  Such a telluric is\neditable like a science observation and is never regenerated."
    observer_notes: "ObservationGraphQLField" = ObservationGraphQLField("observerNotes")
    "Notes for the observer"
    priority: "ObservationGraphQLField" = ObservationGraphQLField("priority")
    "The PI's declared priority for this observation, relative to the other\nobservations of the same program. Defaults to MEDIUM."

    @classmethod
    def configuration(cls) -> "ConfigurationFields":
        """Parameters relevant to approved configurations."""
        return ConfigurationFields("configuration")

    @classmethod
    def configuration_requests(cls) -> "ConfigurationRequestFields":
        """Program configuration requests applicable to this observation."""
        return ConfigurationRequestFields("configurationRequests")

    @classmethod
    def workflow(cls) -> "CalculatedObservationWorkflowFields":
        """Obtains the current observation workflow state and valid transitions (and any
        validation errors). Because this calculation is expensive, it is performed in
        the background when something relevant changes and may be in a state of flux
        when queried.  The calculation state in the result can be used to determine
        whether a pending update is expected."""
        return CalculatedObservationWorkflowFields("workflow")

    @classmethod
    def group_standing(cls) -> "CalculatedGroupStandingFields":
        """Whether the groups around the observation still want it: its group's
        standing, or viable outside any group.  Independent of the workflow state.
        Calculated in the background, like the group's: see
        `CalculatedGroupStanding`.  Its recalculation is reported by its group's
        `groupCalculationUpdate` event, not by `observationEdit`."""
        return CalculatedGroupStandingFields("groupStanding")

    @classmethod
    def archive_duplication(cls) -> "ArchiveDuplicationFields":
        """Result of the Archive Duplication Search: what the Gemini Observatory Archive
        held around this observation's pointing."""
        return ArchiveDuplicationFields("archiveDuplication")

    @classmethod
    def qa(cls) -> "ObservationQaFields":
        """The QA verdict for the observation as a whole."""
        return ObservationQaFields("qa")

    def fields(
        self,
        *subfields: Union[
            ObservationGraphQLField,
            "ArchiveDuplicationFields",
            "AttachmentFields",
            "CalculatedGroupStandingFields",
            "CalculatedObservationWorkflowFields",
            "ConfigurationFields",
            "ConfigurationRequestFields",
            "ConstraintSetFields",
            "ExecutionFields",
            "ItcInterface",
            "ObservationQaFields",
            "ObservationReferenceFields",
            "ObservingModeFields",
            "PosAngleConstraintFields",
            "ProgramFields",
            "SchedulingConstraintsFields",
            "ScienceRequirementsFields",
            "TargetEnvironmentFields",
            "TimeSpanFields",
            "TimingWindowFields",
        ],
    ) -> "ObservationFields":
        """Subfields should come from the ObservationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservationFields":
        self._alias = alias
        return self


class ObservationGuideTargetSelectionFields(GraphQLField):
    """The observation target an observation guides on."""

    target_id: "ObservationGuideTargetSelectionGraphQLField" = (
        ObservationGuideTargetSelectionGraphQLField("targetId")
    )
    "The id of the target, or null for the observation's only science target.\nWithout an id the selection is an error when the guide star is resolved if the\nobservation has more than one science target. An id that is not one of the\nobservation's science targets makes the selection unusable."

    def fields(
        self, *subfields: ObservationGuideTargetSelectionGraphQLField
    ) -> "ObservationGuideTargetSelectionFields":
        """Subfields should come from the ObservationGuideTargetSelectionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservationGuideTargetSelectionFields":
        self._alias = alias
        return self


class ObservationQaFields(GraphQLField):
    """The QA verdict for an observation as a whole.  It is calculated from the QA
    states of the observation's written science datasets unless staff override it.
    Acquisition datasets are ignored, as are datasets that were never written
    (such as those of aborted exposures):

    * no science datasets, or any not yet assessed: no verdict (null)
    * all datasets PASS: PASS
    * all datasets FAIL: FAIL
    * otherwise: USABLE

    An override stays in place as datasets are added or their QA states change,
    until staff clear it.  Even when some datasets fail, the observation as a
    whole may pass."""

    state: "ObservationQaGraphQLField" = ObservationQaGraphQLField("state")
    "The effective QA state: the staff override when there is one, otherwise the\ncalculated state.  Null when the observation has no verdict."
    computed: "ObservationQaGraphQLField" = ObservationQaGraphQLField("computed")
    "The QA state calculated from the science datasets, ignoring any override.\nNull when there are no science datasets or any is not yet assessed."
    override: "ObservationQaGraphQLField" = ObservationQaGraphQLField("override")
    "The staff-assigned QA state, if any.  Set it with `qaStateOverride` in\n`ObservationPropertiesInput`."

    @classmethod
    def datasets(cls) -> "DatasetQaCountsFields":
        """The number of science datasets in each QA state."""
        return DatasetQaCountsFields("datasets")

    def fields(
        self, *subfields: Union[ObservationQaGraphQLField, "DatasetQaCountsFields"]
    ) -> "ObservationQaFields":
        """Subfields should come from the ObservationQaFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservationQaFields":
        self._alias = alias
        return self


class ObservationReferenceFields(GraphQLField):
    """Observation reference type, broken into its constituient parts and including
    a formatted label."""

    label: "ObservationReferenceGraphQLField" = ObservationReferenceGraphQLField(
        "label"
    )
    "Formatted observation reference label."

    @classmethod
    def program(cls) -> "ProgramReferenceInterface":
        """The program reference."""
        return ProgramReferenceInterface("program")

    index: "ObservationReferenceGraphQLField" = ObservationReferenceGraphQLField(
        "index"
    )
    "The observation index relative to its program."

    def fields(
        self,
        *subfields: Union[
            ObservationReferenceGraphQLField, "ProgramReferenceInterface"
        ],
    ) -> "ObservationReferenceFields":
        """Subfields should come from the ObservationReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservationReferenceFields":
        self._alias = alias
        return self


class ObservationSelectResultFields(GraphQLField):
    """The matching observation results, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "ObservationFields":
        """Matching observations up to the return size limit of 1000"""
        return ObservationFields("matches")

    has_more: "ObservationSelectResultGraphQLField" = (
        ObservationSelectResultGraphQLField("hasMore")
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self,
        *subfields: Union[ObservationSelectResultGraphQLField, "ObservationFields"],
    ) -> "ObservationSelectResultFields":
        """Subfields should come from the ObservationSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservationSelectResultFields":
        self._alias = alias
        return self


class ObservationTimeEstimateFields(GraphQLField):
    """Time estimate for executing an observation: the setup time(s) and the science
    sequence time.  In the execution digest this estimate is continually updated
    (and reduces) as the observation is executed; in `originalEstimate` it is
    fixed at the start of execution so that the estimate may be compared with the
    actual time required after the fact."""

    @classmethod
    def setup(cls) -> "SetupTimeFields":
        """Setup time estimates."""
        return SetupTimeFields("setup")

    setup_count: "ObservationTimeEstimateGraphQLField" = (
        ObservationTimeEstimateGraphQLField("setupCount")
    )
    "Expected number of setups."
    reacquisition_count: "ObservationTimeEstimateGraphQLField" = (
        ObservationTimeEstimateGraphQLField("reacquisitionCount")
    )
    "Expected number of reacquisitions: recentering on the target between full\nsetups.  Only spectroscopy guided by a PWFS is expected to need them."

    @classmethod
    def calibrations(cls) -> "CalibrationDigestFields":
        """Calibrations still needed over the remaining science time, existing and
        expected."""
        return CalibrationDigestFields("calibrations")

    calibration_count: "ObservationTimeEstimateGraphQLField" = (
        ObservationTimeEstimateGraphQLField("calibrationCount")
    )
    "Number of tellurics still needed."

    @classmethod
    def science(cls) -> "CategorizedTimeFields":
        """Science sequence time estimate."""
        return CategorizedTimeFields("science")

    @classmethod
    def total(cls) -> "CategorizedTimeFields":
        """Total time estimate: science time plus full setup time for every setup,
        reacquisition time for every reacquisition, and the expected calibration
        time.  Add the existing calibration time for the cost of the observation
        with all its calibrations."""
        return CategorizedTimeFields("total")

    def fields(
        self,
        *subfields: Union[
            ObservationTimeEstimateGraphQLField,
            "CalibrationDigestFields",
            "CategorizedTimeFields",
            "SetupTimeFields",
        ],
    ) -> "ObservationTimeEstimateFields":
        """Subfields should come from the ObservationTimeEstimateFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservationTimeEstimateFields":
        self._alias = alias
        return self


class ObservationValidationFields(GraphQLField):
    """An observation validation problem"""

    code: "ObservationValidationGraphQLField" = ObservationValidationGraphQLField(
        "code"
    )
    "The type of validation problem"
    severity: "ObservationValidationGraphQLField" = ObservationValidationGraphQLField(
        "severity"
    )
    "Whether the problem is an error or a warning, as determined by the code."
    messages: "ObservationValidationGraphQLField" = ObservationValidationGraphQLField(
        "messages"
    )
    "Particular errors for this validation type"

    def fields(
        self, *subfields: ObservationValidationGraphQLField
    ) -> "ObservationValidationFields":
        """Subfields should come from the ObservationValidationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservationValidationFields":
        self._alias = alias
        return self


class ObservationWorkflowFields(GraphQLField):
    state: "ObservationWorkflowGraphQLField" = ObservationWorkflowGraphQLField("state")
    valid_transitions: "ObservationWorkflowGraphQLField" = (
        ObservationWorkflowGraphQLField("validTransitions")
    )

    @classmethod
    def validation_errors(cls) -> "ObservationValidationFields":
        return ObservationValidationFields("validationErrors")

    def fields(
        self,
        *subfields: Union[
            ObservationWorkflowGraphQLField, "ObservationValidationFields"
        ],
    ) -> "ObservationWorkflowFields":
        """Subfields should come from the ObservationWorkflowFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservationWorkflowFields":
        self._alias = alias
        return self


class ObservingModeFields(GraphQLField):
    """Base science mode"""

    instrument: "ObservingModeGraphQLField" = ObservingModeGraphQLField("instrument")
    "Instrument, or null for exchange observations (which have no Gemini instrument)."
    mode: "ObservingModeGraphQLField" = ObservingModeGraphQLField("mode")
    "Mode type"

    @classmethod
    def daytime_calibration(cls) -> "DaytimeCalibrationFields":
        """Daytime calibration mode (staff only)."""
        return DaytimeCalibrationFields("daytimeCalibration")

    @classmethod
    def exchange(cls) -> "ExchangeFields":
        """Observations executed at Keck or Subaru."""
        return ExchangeFields("exchange")

    @classmethod
    def flamingos_2_imaging(cls) -> "Flamingos2ImagingFields":
        """Flamingos 2 Imaging mode"""
        return Flamingos2ImagingFields("flamingos2Imaging")

    @classmethod
    def flamingos_2_long_slit(cls) -> "Flamingos2LongSlitFields":
        """Flamingos 2 Long Slit mode"""
        return Flamingos2LongSlitFields("flamingos2LongSlit")

    @classmethod
    def flamingos_2_mos(cls) -> "Flamingos2MosFields":
        """Flamingos 2 MOS mode"""
        return Flamingos2MosFields("flamingos2Mos")

    @classmethod
    def ghost_ifu(cls) -> "GhostIfuFields":
        """GHOST IFU mode"""
        return GhostIfuFields("ghostIfu")

    @classmethod
    def gmos_north_ifu(cls) -> "GmosNorthIfuFields":
        """GMOS North IFU mode"""
        return GmosNorthIfuFields("gmosNorthIfu")

    @classmethod
    def gmos_north_imaging(cls) -> "GmosNorthImagingFields":
        """GMOS North Imaging mode"""
        return GmosNorthImagingFields("gmosNorthImaging")

    @classmethod
    def gmos_north_long_slit(cls) -> "GmosNorthLongSlitFields":
        """GMOS North Long Slit mode"""
        return GmosNorthLongSlitFields("gmosNorthLongSlit")

    @classmethod
    def gmos_north_mos(cls) -> "GmosNorthMosFields":
        """GMOS North MOS mode"""
        return GmosNorthMosFields("gmosNorthMos")

    @classmethod
    def gmos_south_ifu(cls) -> "GmosSouthIfuFields":
        """GMOS South IFU mode"""
        return GmosSouthIfuFields("gmosSouthIfu")

    @classmethod
    def gmos_south_imaging(cls) -> "GmosSouthImagingFields":
        """GMOS South Imaging mode"""
        return GmosSouthImagingFields("gmosSouthImaging")

    @classmethod
    def gmos_south_long_slit(cls) -> "GmosSouthLongSlitFields":
        """GMOS South Long Slit mode"""
        return GmosSouthLongSlitFields("gmosSouthLongSlit")

    @classmethod
    def gmos_south_mos(cls) -> "GmosSouthMosFields":
        """GMOS South MOS mode"""
        return GmosSouthMosFields("gmosSouthMos")

    @classmethod
    def gnirs_ifu(cls) -> "GnirsIfuFields":
        """GNIRS IFU mode"""
        return GnirsIfuFields("gnirsIfu")

    @classmethod
    def gnirs_imaging(cls) -> "GnirsImagingFields":
        """GNIRS Imaging mode"""
        return GnirsImagingFields("gnirsImaging")

    @classmethod
    def gnirs_long_slit(cls) -> "GnirsLongSlitFields":
        """GNIRS Long Slit mode"""
        return GnirsLongSlitFields("gnirsLongSlit")

    @classmethod
    def gnirs_spectroscopy(cls) -> "GnirsSpectroscopyFields":
        """GNIRS spectroscopy mode, long slit and IFU combined."""
        return GnirsSpectroscopyFields("gnirsSpectroscopy")

    @classmethod
    def igrins_2_long_slit(cls) -> "Igrins2LongSlitFields":
        """IGRINS-2 Long Slit mode"""
        return Igrins2LongSlitFields("igrins2LongSlit")

    @classmethod
    def scorpio_imaging(cls) -> "ScorpioImagingFields":
        """SCORPIO Imaging mode"""
        return ScorpioImagingFields("scorpioImaging")

    @classmethod
    def scorpio_long_slit(cls) -> "ScorpioLongSlitFields":
        """SCORPIO Long Slit mode"""
        return ScorpioLongSlitFields("scorpioLongSlit")

    @classmethod
    def visitor(cls) -> "VisitorFields":
        return VisitorFields("visitor")

    def fields(
        self,
        *subfields: Union[
            ObservingModeGraphQLField,
            "DaytimeCalibrationFields",
            "ExchangeFields",
            "Flamingos2ImagingFields",
            "Flamingos2LongSlitFields",
            "Flamingos2MosFields",
            "GhostIfuFields",
            "GmosNorthIfuFields",
            "GmosNorthImagingFields",
            "GmosNorthLongSlitFields",
            "GmosNorthMosFields",
            "GmosSouthIfuFields",
            "GmosSouthImagingFields",
            "GmosSouthLongSlitFields",
            "GmosSouthMosFields",
            "GnirsIfuFields",
            "GnirsImagingFields",
            "GnirsLongSlitFields",
            "GnirsSpectroscopyFields",
            "Igrins2LongSlitFields",
            "ScorpioImagingFields",
            "ScorpioLongSlitFields",
            "VisitorFields",
        ],
    ) -> "ObservingModeFields":
        """Subfields should come from the ObservingModeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservingModeFields":
        self._alias = alias
        return self


class ObservingNightFields(GraphQLField):
    """An observing night at a site."""

    site: "ObservingNightGraphQLField" = ObservingNightGraphQLField("site")
    date: "ObservingNightGraphQLField" = ObservingNightGraphQLField("date")
    "The local date on which the night ends.  A night runs from 14:00 local time\non the day before to 14:00 on this date."

    def fields(self, *subfields: ObservingNightGraphQLField) -> "ObservingNightFields":
        """Subfields should come from the ObservingNightFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ObservingNightFields":
        self._alias = alias
        return self


class OffsetFields(GraphQLField):
    @classmethod
    def p(cls) -> "OffsetPFields":
        """Offset in p"""
        return OffsetPFields("p")

    @classmethod
    def q(cls) -> "OffsetQFields":
        """Offset in q"""
        return OffsetQFields("q")

    def fields(
        self, *subfields: Union[OffsetGraphQLField, "OffsetPFields", "OffsetQFields"]
    ) -> "OffsetFields":
        """Subfields should come from the OffsetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "OffsetFields":
        self._alias = alias
        return self


class OffsetPFields(GraphQLField):
    microarcseconds: "OffsetPGraphQLField" = OffsetPGraphQLField("microarcseconds")
    "p offset in µas"
    milliarcseconds: "OffsetPGraphQLField" = OffsetPGraphQLField("milliarcseconds")
    "p offset in mas"
    arcseconds: "OffsetPGraphQLField" = OffsetPGraphQLField("arcseconds")
    "p offset in arcsec"

    def fields(self, *subfields: OffsetPGraphQLField) -> "OffsetPFields":
        """Subfields should come from the OffsetPFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "OffsetPFields":
        self._alias = alias
        return self


class OffsetQFields(GraphQLField):
    microarcseconds: "OffsetQGraphQLField" = OffsetQGraphQLField("microarcseconds")
    "q offset in µas"
    milliarcseconds: "OffsetQGraphQLField" = OffsetQGraphQLField("milliarcseconds")
    "q offset in mas"
    arcseconds: "OffsetQGraphQLField" = OffsetQGraphQLField("arcseconds")
    "q offset in arcsec"

    def fields(self, *subfields: OffsetQGraphQLField) -> "OffsetQFields":
        """Subfields should come from the OffsetQFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "OffsetQFields":
        self._alias = alias
        return self


class OpportunityFields(GraphQLField):
    """A Target of Opportunity: a placeholder standing in an asterism for an object not
    yet identified.  It carries the patch of sky the object may appear in, and no
    coordinates -- when the alert arrives, an ordinary sidereal or nonsidereal
    target takes its place in the asterism."""

    @classmethod
    def region(cls) -> "RegionFields":
        return RegionFields("region")

    def fields(
        self, *subfields: Union[OpportunityGraphQLField, "RegionFields"]
    ) -> "OpportunityFields":
        """Subfields should come from the OpportunityFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "OpportunityFields":
        self._alias = alias
        return self


class OrGroupConstraintsFields(GraphQLField):
    """The constraints of an OR group, which requires some number of its elements
    and has no other constraints."""

    type_: "OrGroupConstraintsGraphQLField" = OrGroupConstraintsGraphQLField("type")
    "Which kind of constraints these are."
    minimum_required: "OrGroupConstraintsGraphQLField" = OrGroupConstraintsGraphQLField(
        "minimumRequired"
    )
    "How many of the group's elements must be completed.  It never exceeds the\nnumber of elements, unless the group is empty: it is lowered automatically\nwhenever elements join or leave a group that then has fewer."

    def fields(
        self, *subfields: OrGroupConstraintsGraphQLField
    ) -> "OrGroupConstraintsFields":
        """Subfields should come from the OrGroupConstraintsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "OrGroupConstraintsFields":
        self._alias = alias
        return self


class ParallaxFields(GraphQLField):
    microarcseconds: "ParallaxGraphQLField" = ParallaxGraphQLField("microarcseconds")
    "Parallax in microarcseconds"
    milliarcseconds: "ParallaxGraphQLField" = ParallaxGraphQLField("milliarcseconds")
    "Parallax in milliarcseconds"

    def fields(self, *subfields: ParallaxGraphQLField) -> "ParallaxFields":
        """Subfields should come from the ParallaxFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ParallaxFields":
        self._alias = alias
        return self


class PartnerLinkInterface(GraphQLField):
    """Represents the association of a user with a `Partner`, if any."""

    link_type: "PartnerLinkGraphQLField" = PartnerLinkGraphQLField("linkType")
    "Partner link discriminator."

    def fields(self, *subfields: PartnerLinkGraphQLField) -> "PartnerLinkInterface":
        """Subfields should come from the PartnerLinkInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "PartnerLinkInterface":
        self._alias = alias
        return self

    def on(self, type_name: str, *subfields: GraphQLField) -> "PartnerLinkInterface":
        self._inline_fragments[type_name] = subfields
        return self


class PartnerSplitFields(GraphQLField):
    """Partner splits detail how requested time for a Queue or Classical proposal
    should be distributed amongst Gemini partners."""

    partner: "PartnerSplitGraphQLField" = PartnerSplitGraphQLField("partner")
    percent: "PartnerSplitGraphQLField" = PartnerSplitGraphQLField("percent")
    "Percentage of requested time that should be associated with the partner."

    @classmethod
    def lead(cls) -> "ProgramUserFields":
        """The partner lead: the investigator the partner contacts during ITAC.  Each
        partner with requested time needs a lead before the proposal can be submitted.
        The lead is an investigator affiliated with the partner, and the PI is always
        the lead of the PI's own partner (a non-partner PI leads US).  Null until a
        lead is assigned, and always null for a partner without requested time."""
        return ProgramUserFields("lead")

    def fields(
        self, *subfields: Union[PartnerSplitGraphQLField, "ProgramUserFields"]
    ) -> "PartnerSplitFields":
        """Subfields should come from the PartnerSplitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "PartnerSplitFields":
        self._alias = alias
        return self


class PoorWeatherFields(GraphQLField):
    """Proposal properties for Regular Semester (Poor Weather) CallForProposals."""

    science_subtype: "PoorWeatherGraphQLField" = PoorWeatherGraphQLField(
        "scienceSubtype"
    )
    "The science type of this Call for Proposals."

    def fields(self, *subfields: PoorWeatherGraphQLField) -> "PoorWeatherFields":
        """Subfields should come from the PoorWeatherFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "PoorWeatherFields":
        self._alias = alias
        return self


class PosAngleConstraintFields(GraphQLField):
    """Constraints (if any) on the observation's position angle."""

    mode: "PosAngleConstraintGraphQLField" = PosAngleConstraintGraphQLField("mode")
    "The position angle constraint mode in use.  The value will determine whether\nthe angle is respected or ignored."

    @classmethod
    def angle(cls) -> "AngleFields":
        """The fixed position angle.  This will be kept but ignored for UNBOUNDED and
        AVERAGE_PARALLACTIC modes."""
        return AngleFields("angle")

    def fields(
        self, *subfields: Union[PosAngleConstraintGraphQLField, "AngleFields"]
    ) -> "PosAngleConstraintFields":
        """Subfields should come from the PosAngleConstraintFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "PosAngleConstraintFields":
        self._alias = alias
        return self


class PreImagingVariantFields(GraphQLField):
    """A special imaging case, MOS pre-imaging is defined by an offset region."""

    @classmethod
    def offset_1(cls) -> "OffsetFields":
        return OffsetFields("offset1")

    @classmethod
    def offset_2(cls) -> "OffsetFields":
        return OffsetFields("offset2")

    @classmethod
    def offset_3(cls) -> "OffsetFields":
        return OffsetFields("offset3")

    @classmethod
    def offset_4(cls) -> "OffsetFields":
        return OffsetFields("offset4")

    exposures_per_offset: "PreImagingVariantGraphQLField" = (
        PreImagingVariantGraphQLField("exposuresPerOffset")
    )
    "Number of consecutive science exposures to collect in one filter at each\noffset position before moving on to the next position.  A filter's final\nposition may receive fewer exposures so that its overall exposure count is\nhonored."

    def fields(
        self, *subfields: Union[PreImagingVariantGraphQLField, "OffsetFields"]
    ) -> "PreImagingVariantFields":
        """Subfields should come from the PreImagingVariantFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "PreImagingVariantFields":
        self._alias = alias
        return self


class ProgramFields(GraphQLField):
    id: "ProgramGraphQLField" = ProgramGraphQLField("id")
    "Program ID"
    existence: "ProgramGraphQLField" = ProgramGraphQLField("existence")
    "DELETED or PRESENT"
    name: "ProgramGraphQLField" = ProgramGraphQLField("name")
    "Program name / title."
    description: "ProgramGraphQLField" = ProgramGraphQLField("description")
    "Program description / abstract."

    @classmethod
    def notes(cls, include_deleted: bool) -> "ProgramNoteFields":
        """Notes associated with the program, if any."""
        arguments: dict[str, dict[str, Any]] = {
            "includeDeleted": {"type": "Boolean!", "value": include_deleted}
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return ProgramNoteFields("notes", arguments=cleared_arguments)

    type_: "ProgramGraphQLField" = ProgramGraphQLField("type")
    "Program type"

    @classmethod
    def reference(cls) -> "ProgramReferenceInterface":
        """Program reference, if any."""
        return ProgramReferenceInterface("reference")

    @classmethod
    def proposal(cls) -> "ProposalFields":
        """Program proposal"""
        return ProposalFields("proposal")

    @classmethod
    def active(cls) -> "DateIntervalFields":
        """Active period for this program.  Observations must be completed during this
        time interval. By default, if there is an associated proposal tied to a
        particular Call for Proposals (CfP), the active period will correspond to the
        Cfp active period."""
        return DateIntervalFields("active")

    status: "ProgramGraphQLField" = ProgramGraphQLField("status")
    "Effective program status: `explicitStatus` when set, otherwise\n`defaultStatus`."
    explicit_status: "ProgramGraphQLField" = ProgramGraphQLField("explicitStatus")
    "Explicitly declared program status, if any, masking the derived\n`defaultStatus`.  May be set (and cleared) only by those with staff access\nor better."
    default_status: "ProgramGraphQLField" = ProgramGraphQLField("defaultStatus")
    "Derived program status: ACTIVE when the current UTC date falls within the\n`active` period (inclusive of both bounds), INACTIVE otherwise."
    proposal_status: "ProgramGraphQLField" = ProgramGraphQLField("proposalStatus")
    "Proposal status of the program"

    @classmethod
    def pi(cls) -> "ProgramUserFields":
        """Principal Investigator"""
        return ProgramUserFields("pi")

    @classmethod
    def users(cls) -> "ProgramUserFields":
        """Users assigned to this science program"""
        return ProgramUserFields("users")

    @classmethod
    def observations(
        cls,
        include_deleted: bool,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "ObservationSelectResultFields":
        """All observations associated with the program."""
        arguments: dict[str, dict[str, Any]] = {
            "includeDeleted": {"type": "Boolean!", "value": include_deleted},
            "OFFSET": {"type": "ObservationId", "value": offset},
            "OFFSET_AT": {"type": "ObservationId", "value": offset_at},
            "OFFSET_AFTER": {"type": "ObservationId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return ObservationSelectResultFields(
            "observations", arguments=cleared_arguments
        )

    @classmethod
    def configuration_requests(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "ConfigurationRequestSelectResultFields":
        """All configuration requests associated with the program."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "ConfigurationRequestId", "value": offset},
            "OFFSET_AT": {"type": "ConfigurationRequestId", "value": offset_at},
            "OFFSET_AFTER": {"type": "ConfigurationRequestId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return ConfigurationRequestSelectResultFields(
            "configurationRequests", arguments=cleared_arguments
        )

    @classmethod
    def attachments(cls) -> "AttachmentFields":
        """Attachments assocated with the program"""
        return AttachmentFields("attachments")

    @classmethod
    def group_elements(cls, include_deleted: bool) -> "GroupElementFields":
        """Top-level group elements (observations and sub-groups) in the program."""
        arguments: dict[str, dict[str, Any]] = {
            "includeDeleted": {"type": "Boolean!", "value": include_deleted}
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return GroupElementFields("groupElements", arguments=cleared_arguments)

    @classmethod
    def all_group_elements(cls, include_deleted: bool) -> "GroupElementFields":
        """All group elements (observations and sub-groups) in the program."""
        arguments: dict[str, dict[str, Any]] = {
            "includeDeleted": {"type": "Boolean!", "value": include_deleted}
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return GroupElementFields("allGroupElements", arguments=cleared_arguments)

    @classmethod
    def time_estimate_range(cls) -> "CalculatedCategorizedTimeRangeFields":
        """Remaining execution time estimate range, assuming it can be calculated.  In
        order for an observation to have an estimate, it must be fully defined such
        that a sequence can be generated for it.  If a program has observations that
        are required and which are not fully defined, the remaining time estimate
        cannot be calculated."""
        return CalculatedCategorizedTimeRangeFields("timeEstimateRange")

    @classmethod
    def time_estimate_banded(cls) -> "CalculatedBandedTimeFields":
        """Prepared time by band ignoring OR groups' `minimumRequired`, for observations
        that can be calculated.  In order for an observation to have an estimate, it
        must be fully defined such that a sequence can be generated for it.  All
        defined observations in every band present in the program are included."""
        return CalculatedBandedTimeFields("timeEstimateBanded")

    @classmethod
    def time_charge(cls) -> "BandedTimeFields":
        """Program-wide time charge, summing all corrected observation time charges."""
        return BandedTimeFields("timeCharge")

    @classmethod
    def user_invitations(cls) -> "UserInvitationFields":
        """All user invitations associated with this program."""
        return UserInvitationFields("userInvitations")

    @classmethod
    def allocations(cls) -> "AllocationFields":
        """All partner time allocations."""
        return AllocationFields("allocations")

    @classmethod
    def tac_feedback(cls) -> "TacFeedbackFields":
        """TAC feedback for each time accounting category that has provided it, ordered
        by time accounting category."""
        return TacFeedbackFields("tacFeedback")

    calibration_role: "ProgramGraphQLField" = ProgramGraphQLField("calibrationRole")
    "Calibration role of the program"

    @classmethod
    def goa(cls) -> "GoaPropertiesFields":
        """Observatory archive properties related to this program."""
        return GoaPropertiesFields("goa")

    @classmethod
    def proposal_summary_generation(cls) -> "ProposalSummaryGenerationFields":
        """State of this program's proposal summary regeneration."""
        return ProposalSummaryGenerationFields("proposalSummaryGeneration")

    resource_limit: "ProgramGraphQLField" = ProgramGraphQLField("resourceLimit")
    "Maximum number of resources (observations, groups, targets, attachments, and\nprogram notes, combined) that may be associated with this program."
    resource_count: "ProgramGraphQLField" = ProgramGraphQLField("resourceCount")
    "Current number of resources (present, non-system observations, groups,\ntargets, attachments, and program notes) associated with this program, counted\nagainst `resourceLimit`."
    dismissed_warnings: "ProgramGraphQLField" = ProgramGraphQLField("dismissedWarnings")
    "List of validation codes that have been dismissed for this program.  An\nobservation with a warning that has not been dismissed cannot be made READY,\nand a READY observation that picks one up reverts to DEFINED until it is\ndismissed."
    too_activation_ceiling: "ProgramGraphQLField" = ProgramGraphQLField(
        "tooActivationCeiling"
    )
    "The most disruptive Target of Opportunity activation the program's observations\nmay declare; one above it is flagged and cannot become ready.  Null when the\nprogram has no ceiling, which means no restriction.  Accepting a proposal sets\nit if it is not already set: to `NONE` for classical, poor weather and Keck\nproposals, and otherwise to `maxTooActivation`.  Staff may set or clear it on\nany program through `ProgramPropertiesInput.tooActivationCeiling`."
    max_too_activation: "ProgramGraphQLField" = ProgramGraphQLField("maxTooActivation")
    "The most disruptive Target of Opportunity activation among the program's\nobservations, or `NONE` if it has none.  A summary of what the observations\nask for; nothing is enforced against it."
    max_scheduling_mode: "ProgramGraphQLField" = ProgramGraphQLField(
        "maxSchedulingMode"
    )
    "The most restrictive scheduling mode among the program's observations, or\n`UNCONSTRAINED` if it has none.  A summary of what the observations ask for."

    @classmethod
    def emails(cls) -> "EmailFields":
        """List of related emails sent by the system."""
        return EmailFields("emails")

    def fields(
        self,
        *subfields: Union[
            ProgramGraphQLField,
            "AllocationFields",
            "AttachmentFields",
            "BandedTimeFields",
            "CalculatedBandedTimeFields",
            "CalculatedCategorizedTimeRangeFields",
            "ConfigurationRequestSelectResultFields",
            "DateIntervalFields",
            "EmailFields",
            "GoaPropertiesFields",
            "GroupElementFields",
            "ObservationSelectResultFields",
            "ProgramNoteFields",
            "ProgramReferenceInterface",
            "ProgramUserFields",
            "ProposalFields",
            "ProposalSummaryGenerationFields",
            "TacFeedbackFields",
            "UserInvitationFields",
        ],
    ) -> "ProgramFields":
        """Subfields should come from the ProgramFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProgramFields":
        self._alias = alias
        return self


class ProgramNoteFields(GraphQLField):
    """Program notes are arbitrary titled text messages associated with a particular
    program.  Notes may be private, in which case they are only visible to staff."""

    id: "ProgramNoteGraphQLField" = ProgramNoteGraphQLField("id")
    "This note's unique id."

    @classmethod
    def program(cls) -> "ProgramFields":
        """The program with which this note is associated."""
        return ProgramFields("program")

    title: "ProgramNoteGraphQLField" = ProgramNoteGraphQLField("title")
    "The note title."
    text: "ProgramNoteGraphQLField" = ProgramNoteGraphQLField("text")
    "The note text, if any."
    is_private: "ProgramNoteGraphQLField" = ProgramNoteGraphQLField("isPrivate")
    "Whether the note is only available to Gemini staff."
    existence: "ProgramNoteGraphQLField" = ProgramNoteGraphQLField("existence")
    "DELETED or PRESENT"

    def fields(
        self, *subfields: Union[ProgramNoteGraphQLField, "ProgramFields"]
    ) -> "ProgramNoteFields":
        """Subfields should come from the ProgramNoteFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProgramNoteFields":
        self._alias = alias
        return self


class ProgramNoteSelectResultFields(GraphQLField):
    @classmethod
    def matches(cls) -> "ProgramNoteFields":
        """Matching notes up to the return size limit of 1000."""
        return ProgramNoteFields("matches")

    has_more: "ProgramNoteSelectResultGraphQLField" = (
        ProgramNoteSelectResultGraphQLField("hasMore")
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self,
        *subfields: Union[ProgramNoteSelectResultGraphQLField, "ProgramNoteFields"],
    ) -> "ProgramNoteSelectResultFields":
        """Subfields should come from the ProgramNoteSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProgramNoteSelectResultFields":
        self._alias = alias
        return self


class ProgramReferenceInterface(GraphQLField):
    """Defines the category of program references, where specific implementations exist
    for calibration, engineering, etc."""

    label: "ProgramReferenceGraphQLField" = ProgramReferenceGraphQLField("label")
    type_: "ProgramReferenceGraphQLField" = ProgramReferenceGraphQLField("type")

    def fields(
        self, *subfields: ProgramReferenceGraphQLField
    ) -> "ProgramReferenceInterface":
        """Subfields should come from the ProgramReferenceInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProgramReferenceInterface":
        self._alias = alias
        return self

    def on(
        self, type_name: str, *subfields: GraphQLField
    ) -> "ProgramReferenceInterface":
        self._inline_fragments[type_name] = subfields
        return self


class ProgramSelectResultFields(GraphQLField):
    """The matching program results, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "ProgramFields":
        """Matching programs up to the return size limit of 1000"""
        return ProgramFields("matches")

    has_more: "ProgramSelectResultGraphQLField" = ProgramSelectResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self, *subfields: Union[ProgramSelectResultGraphQLField, "ProgramFields"]
    ) -> "ProgramSelectResultFields":
        """Subfields should come from the ProgramSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProgramSelectResultFields":
        self._alias = alias
        return self


class ProgramUserFields(GraphQLField):
    """An assignment of a user to a program."""

    id: "ProgramUserGraphQLField" = ProgramUserGraphQLField("id")
    role: "ProgramUserGraphQLField" = ProgramUserGraphQLField("role")

    @classmethod
    def program(cls) -> "ProgramFields":
        return ProgramFields("program")

    @classmethod
    def user(cls) -> "UserFields":
        return UserFields("user")

    @classmethod
    def partner_link(cls) -> "PartnerLinkInterface":
        """How the partner is associated with a partner."""
        return PartnerLinkInterface("partnerLink")

    @classmethod
    def preferred_profile(cls) -> "UserProfileFields":
        """The preferred profile overrides any values that may be in the Orcid profile (user.profile)."""
        return UserProfileFields("preferredProfile")

    educational_status: "ProgramUserGraphQLField" = ProgramUserGraphQLField(
        "educationalStatus"
    )
    "User educational status. PHD/Undergrad/Grad/Other."
    gender: "ProgramUserGraphQLField" = ProgramUserGraphQLField("gender")
    "Users' reported gender."
    thesis: "ProgramUserGraphQLField" = ProgramUserGraphQLField("thesis")
    "Flag indicating whether the user's proposal is part of a thesis."

    @classmethod
    def invitations(cls) -> "UserInvitationFields":
        """User invitations, if any, associated with this program user."""
        return UserInvitationFields("invitations")

    affiliation: "ProgramUserGraphQLField" = ProgramUserGraphQLField("affiliation")
    "Investigator affiliation."
    has_data_access: "ProgramUserGraphQLField" = ProgramUserGraphQLField(
        "hasDataAccess"
    )
    "Has access to data."
    classical_visitor: "ProgramUserGraphQLField" = ProgramUserGraphQLField(
        "classicalVisitor"
    )
    "Whether this investigator will visit to carry out the observations.\nThis property is only meaningful for classical proposals."
    is_partner_lead: "ProgramUserGraphQLField" = ProgramUserGraphQLField(
        "isPartnerLead"
    )
    "Whether this investigator is the partner lead for their partner (see\n`PartnerSplit.lead`)."
    display_name: "ProgramUserGraphQLField" = ProgramUserGraphQLField("displayName")
    "Name created preferentially from the fields of the preferred profile, falling back\nto the Orcid profile if the preferred fields are not set."
    email: "ProgramUserGraphQLField" = ProgramUserGraphQLField("email")
    "The user's email address from the preferred profile, falling back to the Orcid profile\nif the preferred email is not set."

    def fields(
        self,
        *subfields: Union[
            ProgramUserGraphQLField,
            "PartnerLinkInterface",
            "ProgramFields",
            "UserFields",
            "UserInvitationFields",
            "UserProfileFields",
        ],
    ) -> "ProgramUserFields":
        """Subfields should come from the ProgramUserFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProgramUserFields":
        self._alias = alias
        return self


class ProgramUserSelectResultFields(GraphQLField):
    """The matching program user results, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "ProgramUserFields":
        """Matching program users up to the return size limit of 1000"""
        return ProgramUserFields("matches")

    has_more: "ProgramUserSelectResultGraphQLField" = (
        ProgramUserSelectResultGraphQLField("hasMore")
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self,
        *subfields: Union[ProgramUserSelectResultGraphQLField, "ProgramUserFields"],
    ) -> "ProgramUserSelectResultFields":
        """Subfields should come from the ProgramUserSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProgramUserSelectResultFields":
        self._alias = alias
        return self


class ProperMotionFields(GraphQLField):
    @classmethod
    def ra(cls) -> "ProperMotionRAFields":
        """Proper motion in RA"""
        return ProperMotionRAFields("ra")

    @classmethod
    def dec(cls) -> "ProperMotionDeclinationFields":
        """Proper motion in declination"""
        return ProperMotionDeclinationFields("dec")

    def fields(
        self,
        *subfields: Union[
            ProperMotionGraphQLField,
            "ProperMotionDeclinationFields",
            "ProperMotionRAFields",
        ],
    ) -> "ProperMotionFields":
        """Subfields should come from the ProperMotionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProperMotionFields":
        self._alias = alias
        return self


class ProperMotionDeclinationFields(GraphQLField):
    microarcseconds_per_year: "ProperMotionDeclinationGraphQLField" = (
        ProperMotionDeclinationGraphQLField("microarcsecondsPerYear")
    )
    "Proper motion in properMotion μas/year"
    milliarcseconds_per_year: "ProperMotionDeclinationGraphQLField" = (
        ProperMotionDeclinationGraphQLField("milliarcsecondsPerYear")
    )
    "Proper motion in properMotion mas/year"

    def fields(
        self, *subfields: ProperMotionDeclinationGraphQLField
    ) -> "ProperMotionDeclinationFields":
        """Subfields should come from the ProperMotionDeclinationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProperMotionDeclinationFields":
        self._alias = alias
        return self


class ProperMotionRAFields(GraphQLField):
    microarcseconds_per_year: "ProperMotionRAGraphQLField" = ProperMotionRAGraphQLField(
        "microarcsecondsPerYear"
    )
    "Proper motion in properMotion μas/year"
    milliarcseconds_per_year: "ProperMotionRAGraphQLField" = ProperMotionRAGraphQLField(
        "milliarcsecondsPerYear"
    )
    "Proper motion in properMotion mas/year"

    def fields(self, *subfields: ProperMotionRAGraphQLField) -> "ProperMotionRAFields":
        """Subfields should come from the ProperMotionRAFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProperMotionRAFields":
        self._alias = alias
        return self


class ProposalFields(GraphQLField):
    @classmethod
    def reference(cls) -> "ProposalReferenceFields":
        """The proposal reference, assuming the proposal has been submitted and
        assigned a semester."""
        return ProposalReferenceFields("reference")

    @classmethod
    def call(cls) -> "CallForProposalsFields":
        """The corresponding CallForProposals definition itself, if the call id has been
        set."""
        return CallForProposalsFields("call")

    category: "ProposalGraphQLField" = ProposalGraphQLField("category")
    "Proposal TAC category"

    @classmethod
    def time_request(cls) -> "CalculatedCategorizedTimeRangeFields":
        """The observing time this proposal requests: `explicitTimeRequest` if set,
        otherwise `defaultTimeRequest`."""
        return CalculatedCategorizedTimeRangeFields("timeRequest")

    @classmethod
    def default_time_request(cls) -> "CalculatedCategorizedTimeRangeFields":
        """The request that applies when none is explicitly set: the sum of the time
        estimates of the program's observations, the same figure reported by the
        program's `timeEstimateRange`.  Observations that are not fully defined have
        no estimate and so contribute nothing to it."""
        return CalculatedCategorizedTimeRangeFields("defaultTimeRequest")

    @classmethod
    def explicit_time_request(cls) -> "TimeSpanFields":
        """The time explicitly requested for this proposal, if any: by the PI before
        submission, or by staff during review.  Set it when the sum of the
        observations' estimates does not describe the real ask -- most obviously for a
        Target of Opportunity proposal, whose observations cannot all be written down
        before the targets are known."""
        return TimeSpanFields("explicitTimeRequest")

    @classmethod
    def gemini(cls) -> "GeminiProposalTypeInterface":
        """Properties of a Gemini proposal that depend upon the Call for Proposals type.
        Set for Gemini proposals; null otherwise (when `keck` or `subaru` is set)."""
        return GeminiProposalTypeInterface("gemini")

    @classmethod
    def keck(cls) -> "KeckProposalTypeFields":
        """Properties of an exchange proposal requesting time at Keck.  Set for Keck
        exchange proposals; null otherwise."""
        return KeckProposalTypeFields("keck")

    @classmethod
    def subaru(cls) -> "SubaruProposalTypeFields":
        """Properties of an exchange proposal requesting time at Subaru.  Set for Subaru
        exchange proposals; null otherwise."""
        return SubaruProposalTypeFields("subaru")

    @classmethod
    def submission_history(cls) -> "ProposalStatusChangeFields":
        """Every submission (SUBMITTED) and retraction (NOT_SUBMITTED) of the proposal,
        oldest first.  Empty if it was never submitted."""
        return ProposalStatusChangeFields("submissionHistory")

    def fields(
        self,
        *subfields: Union[
            ProposalGraphQLField,
            "CalculatedCategorizedTimeRangeFields",
            "CallForProposalsFields",
            "GeminiProposalTypeInterface",
            "KeckProposalTypeFields",
            "ProposalReferenceFields",
            "ProposalStatusChangeFields",
            "SubaruProposalTypeFields",
            "TimeSpanFields",
        ],
    ) -> "ProposalFields":
        """Subfields should come from the ProposalFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProposalFields":
        self._alias = alias
        return self


class ProposalReferenceFields(GraphQLField):
    label: "ProposalReferenceGraphQLField" = ProposalReferenceGraphQLField("label")
    semester: "ProposalReferenceGraphQLField" = ProposalReferenceGraphQLField(
        "semester"
    )
    semester_index: "ProposalReferenceGraphQLField" = ProposalReferenceGraphQLField(
        "semesterIndex"
    )

    def fields(
        self, *subfields: ProposalReferenceGraphQLField
    ) -> "ProposalReferenceFields":
        """Subfields should come from the ProposalReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProposalReferenceFields":
        self._alias = alias
        return self


class ProposalStatusChangeFields(GraphQLField):
    """A single submission or retraction of a proposal."""

    timestamp: "ProposalStatusChangeGraphQLField" = ProposalStatusChangeGraphQLField(
        "timestamp"
    )
    "When the status changed."
    status: "ProposalStatusChangeGraphQLField" = ProposalStatusChangeGraphQLField(
        "status"
    )
    "SUBMITTED for a submission, NOT_SUBMITTED for a retraction."

    def fields(
        self, *subfields: ProposalStatusChangeGraphQLField
    ) -> "ProposalStatusChangeFields":
        """Subfields should come from the ProposalStatusChangeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProposalStatusChangeFields":
        self._alias = alias
        return self


class ProposalSummaryFailureFields(GraphQLField):
    """One failed render of a proposal summary regeneration."""

    partner: "ProposalSummaryFailureGraphQLField" = ProposalSummaryFailureGraphQLField(
        "partner"
    )
    "The partner whose render failed.  Null for the single render of a proposal\nwith no partner splits."
    message: "ProposalSummaryFailureGraphQLField" = ProposalSummaryFailureGraphQLField(
        "message"
    )
    "Why this render failed, in terms an investigator can act on."

    def fields(
        self, *subfields: ProposalSummaryFailureGraphQLField
    ) -> "ProposalSummaryFailureFields":
        """Subfields should come from the ProposalSummaryFailureFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProposalSummaryFailureFields":
        self._alias = alias
        return self


class ProposalSummaryGenerationFields(GraphQLField):
    """State of a program's proposal summary regeneration.

    GENERATING is expected to terminate under normal operation (timeouts and retries), but may remain GENERATING if rendering is unavailable."""

    state: "ProposalSummaryGenerationGraphQLField" = (
        ProposalSummaryGenerationGraphQLField("state")
    )
    "The state of `ProposalSummaryGeneration`."
    requested_at: "ProposalSummaryGenerationGraphQLField" = (
        ProposalSummaryGenerationGraphQLField("requestedAt")
    )
    "When the oldest render still outstanding was requested. Null when state is IDLE."

    @classmethod
    def failures(cls) -> "ProposalSummaryFailureFields":
        """The renders of the last regeneration that failed, one entry per partner.
        Empty unless state is FAILED."""
        return ProposalSummaryFailureFields("failures")

    def fields(
        self,
        *subfields: Union[
            ProposalSummaryGenerationGraphQLField, "ProposalSummaryFailureFields"
        ],
    ) -> "ProposalSummaryGenerationFields":
        """Subfields should come from the ProposalSummaryGenerationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProposalSummaryGenerationFields":
        self._alias = alias
        return self


class ProposalSummaryPropertiesFields(GraphQLField):
    """Properties of an ODB-generated proposal summary PDF."""

    partner: "ProposalSummaryPropertiesGraphQLField" = (
        ProposalSummaryPropertiesGraphQLField("partner")
    )
    "The partner the summary was rendered for.  Null for the single summary of a\nproposal with no partner splits."
    style: "ProposalSummaryPropertiesGraphQLField" = (
        ProposalSummaryPropertiesGraphQLField("style")
    )
    "The style the summary was produced in.  Recorded at generation, so it stays\naccurate if the partner-to-style mapping changes later."

    def fields(
        self, *subfields: ProposalSummaryPropertiesGraphQLField
    ) -> "ProposalSummaryPropertiesFields":
        """Subfields should come from the ProposalSummaryPropertiesFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ProposalSummaryPropertiesFields":
        self._alias = alias
        return self


class QueueFields(GraphQLField):
    """Proposal properties for Regular Semester (Queue) CallForProposals."""

    science_subtype: "QueueGraphQLField" = QueueGraphQLField("scienceSubtype")
    "The science type of this Call for Proposals."
    min_percent_time: "QueueGraphQLField" = QueueGraphQLField("minPercentTime")
    "Minimum percentage of observing time required to consider this proposal\nsuccessful."

    @classmethod
    def partner_splits(cls) -> "PartnerSplitFields":
        """Describes how time for the program will be apportioned across partners."""
        return PartnerSplitFields("partnerSplits")

    exchange_partner: "QueueGraphQLField" = QueueGraphQLField("exchangePartner")
    "When the time request is made on behalf of an exchange partner community\n(i.e., the PI is from Keck or Subaru), the exchange partner is given here and\nthe entire request is associated with it.  In that case `partnerSplits` is\nempty.  Null when the request uses Gemini partner splits."
    consider_for_band_3: "QueueGraphQLField" = QueueGraphQLField("considerForBand3")
    "Whether this proposal should be considered for Band 3. Defaults to CONSIDER\non creation; must be CONSIDER or DO_NOT_CONSIDER before the proposal can\nbe submitted."

    @classmethod
    def aeon_multi_facility(cls) -> "AeonMultiFacilityFields":
        """The AEON/Multi-facility aspects of this proposal.  Null unless the proposal
        is part of the AEON/Multi-facility program."""
        return AeonMultiFacilityFields("aeonMultiFacility")

    jwst_synergy: "QueueGraphQLField" = QueueGraphQLField("jwstSynergy")
    "Whether this proposal has JWST synergy."
    us_long_term: "QueueGraphQLField" = QueueGraphQLField("usLongTerm")
    "Whether this is a US Long Term proposal."

    def fields(
        self,
        *subfields: Union[
            QueueGraphQLField, "AeonMultiFacilityFields", "PartnerSplitFields"
        ],
    ) -> "QueueFields":
        """Subfields should come from the QueueFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "QueueFields":
        self._alias = alias
        return self


class RadialVelocityFields(GraphQLField):
    centimeters_per_second: "RadialVelocityGraphQLField" = RadialVelocityGraphQLField(
        "centimetersPerSecond"
    )
    "Radial velocity in cm/s"
    meters_per_second: "RadialVelocityGraphQLField" = RadialVelocityGraphQLField(
        "metersPerSecond"
    )
    "Radial velocity in m/s"
    kilometers_per_second: "RadialVelocityGraphQLField" = RadialVelocityGraphQLField(
        "kilometersPerSecond"
    )
    "Radial velocity in km/s"

    def fields(self, *subfields: RadialVelocityGraphQLField) -> "RadialVelocityFields":
        """Subfields should come from the RadialVelocityFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RadialVelocityFields":
        self._alias = alias
        return self


class RandomTelescopeConfigGeneratorFields(GraphQLField):
    @classmethod
    def size(cls) -> "AngleFields":
        return AngleFields("size")

    @classmethod
    def center(cls) -> "OffsetFields":
        return OffsetFields("center")

    seed: "RandomTelescopeConfigGeneratorGraphQLField" = (
        RandomTelescopeConfigGeneratorGraphQLField("seed")
    )
    count: "RandomTelescopeConfigGeneratorGraphQLField" = (
        RandomTelescopeConfigGeneratorGraphQLField("count")
    )
    "When set, this many positions are generated once and then repeat."

    def fields(
        self,
        *subfields: Union[
            RandomTelescopeConfigGeneratorGraphQLField, "AngleFields", "OffsetFields"
        ],
    ) -> "RandomTelescopeConfigGeneratorFields":
        """Subfields should come from the RandomTelescopeConfigGeneratorFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RandomTelescopeConfigGeneratorFields":
        self._alias = alias
        return self


class RecordDatasetResultFields(GraphQLField):
    """The result of recording a new dataset."""

    @classmethod
    def dataset(cls) -> "DatasetFields":
        """The new dataset that was added."""
        return DatasetFields("dataset")

    def fields(
        self, *subfields: Union[RecordDatasetResultGraphQLField, "DatasetFields"]
    ) -> "RecordDatasetResultFields":
        """Subfields should come from the RecordDatasetResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RecordDatasetResultFields":
        self._alias = alias
        return self


class RecordVisitResultFields(GraphQLField):
    """The result of recording a new Visit."""

    @classmethod
    def visit(cls) -> "VisitFields":
        return VisitFields("visit")

    def fields(
        self, *subfields: Union[RecordVisitResultGraphQLField, "VisitFields"]
    ) -> "RecordVisitResultFields":
        """Subfields should come from the RecordVisitResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RecordVisitResultFields":
        self._alias = alias
        return self


class RedeemUserInvitationResultFields(GraphQLField):
    @classmethod
    def invitation(cls) -> "UserInvitationFields":
        """The redeemed invitation."""
        return UserInvitationFields("invitation")

    def fields(
        self,
        *subfields: Union[
            RedeemUserInvitationResultGraphQLField, "UserInvitationFields"
        ],
    ) -> "RedeemUserInvitationResultFields":
        """Subfields should come from the RedeemUserInvitationResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RedeemUserInvitationResultFields":
        self._alias = alias
        return self


class RefreshArchiveDuplicationResultFields(GraphQLField):
    """The result of re-running the Archive Duplication Search."""

    @classmethod
    def archive_duplication(cls) -> "ArchiveDuplicationFields":
        """The search result as it now stands."""
        return ArchiveDuplicationFields("archiveDuplication")

    @classmethod
    def observation(cls) -> "ObservationFields":
        """The observation that was searched."""
        return ObservationFields("observation")

    def fields(
        self,
        *subfields: Union[
            RefreshArchiveDuplicationResultGraphQLField,
            "ArchiveDuplicationFields",
            "ObservationFields",
        ],
    ) -> "RefreshArchiveDuplicationResultFields":
        """Subfields should come from the RefreshArchiveDuplicationResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RefreshArchiveDuplicationResultFields":
        self._alias = alias
        return self


class RegenerateProposalSummariesResultFields(GraphQLField):
    """The result of requesting proposal summary regeneration."""

    @classmethod
    def program(cls) -> "ProgramFields":
        """The program whose summaries were queued; the rendered PDFs appear as its SUMMARY attachments."""
        return ProgramFields("program")

    def fields(
        self,
        *subfields: Union[
            RegenerateProposalSummariesResultGraphQLField, "ProgramFields"
        ],
    ) -> "RegenerateProposalSummariesResultFields":
        """Subfields should come from the RegenerateProposalSummariesResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RegenerateProposalSummariesResultFields":
        self._alias = alias
        return self


class RegionFields(GraphQLField):
    @classmethod
    def right_ascension_arc(cls) -> "RightAscensionArcFields":
        return RightAscensionArcFields("rightAscensionArc")

    @classmethod
    def declination_arc(cls) -> "DeclinationArcFields":
        return DeclinationArcFields("declinationArc")

    def fields(
        self,
        *subfields: Union[
            RegionGraphQLField, "DeclinationArcFields", "RightAscensionArcFields"
        ],
    ) -> "RegionFields":
        """Subfields should come from the RegionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RegionFields":
        self._alias = alias
        return self


class ReplaceFlamingos2SequenceResultFields(GraphQLField):
    """The result of a replace sequence mutation, consisting of the newly inserted
    sequence."""

    @classmethod
    def sequence(cls) -> "Flamingos2AtomFields":
        return Flamingos2AtomFields("sequence")

    def fields(
        self,
        *subfields: Union[
            ReplaceFlamingos2SequenceResultGraphQLField, "Flamingos2AtomFields"
        ],
    ) -> "ReplaceFlamingos2SequenceResultFields":
        """Subfields should come from the ReplaceFlamingos2SequenceResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ReplaceFlamingos2SequenceResultFields":
        self._alias = alias
        return self


class ReplaceGhostSequenceResultFields(GraphQLField):
    """The result of a replace sequence mutation, consisting of the newly inserted
    sequence."""

    @classmethod
    def sequence(cls) -> "GhostAtomFields":
        return GhostAtomFields("sequence")

    def fields(
        self,
        *subfields: Union[ReplaceGhostSequenceResultGraphQLField, "GhostAtomFields"],
    ) -> "ReplaceGhostSequenceResultFields":
        """Subfields should come from the ReplaceGhostSequenceResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ReplaceGhostSequenceResultFields":
        self._alias = alias
        return self


class ReplaceGmosNorthSequenceResultFields(GraphQLField):
    """The result of a replace sequence mutation, consisting of the newly inserted
    sequence."""

    @classmethod
    def sequence(cls) -> "GmosNorthAtomFields":
        return GmosNorthAtomFields("sequence")

    def fields(
        self,
        *subfields: Union[
            ReplaceGmosNorthSequenceResultGraphQLField, "GmosNorthAtomFields"
        ],
    ) -> "ReplaceGmosNorthSequenceResultFields":
        """Subfields should come from the ReplaceGmosNorthSequenceResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ReplaceGmosNorthSequenceResultFields":
        self._alias = alias
        return self


class ReplaceGmosSouthSequenceResultFields(GraphQLField):
    """The result of a replace sequence mutation, consisting of the newly inserted
    sequence."""

    @classmethod
    def sequence(cls) -> "GmosSouthAtomFields":
        return GmosSouthAtomFields("sequence")

    def fields(
        self,
        *subfields: Union[
            ReplaceGmosSouthSequenceResultGraphQLField, "GmosSouthAtomFields"
        ],
    ) -> "ReplaceGmosSouthSequenceResultFields":
        """Subfields should come from the ReplaceGmosSouthSequenceResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ReplaceGmosSouthSequenceResultFields":
        self._alias = alias
        return self


class ReplaceGnirsSequenceResultFields(GraphQLField):
    """The result of a replace sequence mutation, consisting of the newly inserted
    sequence."""

    @classmethod
    def sequence(cls) -> "GnirsAtomFields":
        return GnirsAtomFields("sequence")

    def fields(
        self,
        *subfields: Union[ReplaceGnirsSequenceResultGraphQLField, "GnirsAtomFields"],
    ) -> "ReplaceGnirsSequenceResultFields":
        """Subfields should come from the ReplaceGnirsSequenceResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ReplaceGnirsSequenceResultFields":
        self._alias = alias
        return self


class ReplaceIgrins2SequenceResultFields(GraphQLField):
    """The result of a replace sequence mutation, consisting of the newly inserted
    sequence."""

    @classmethod
    def sequence(cls) -> "Igrins2AtomFields":
        return Igrins2AtomFields("sequence")

    def fields(
        self,
        *subfields: Union[
            ReplaceIgrins2SequenceResultGraphQLField, "Igrins2AtomFields"
        ],
    ) -> "ReplaceIgrins2SequenceResultFields":
        """Subfields should come from the ReplaceIgrins2SequenceResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ReplaceIgrins2SequenceResultFields":
        self._alias = alias
        return self


class ResetAcquisitionResultFields(GraphQLField):
    """The result of resetting the acquisition sequence."""

    @classmethod
    def observation(cls) -> "ObservationFields":
        """The observation whose acquisition was reset."""
        return ObservationFields("observation")

    def fields(
        self, *subfields: Union[ResetAcquisitionResultGraphQLField, "ObservationFields"]
    ) -> "ResetAcquisitionResultFields":
        """Subfields should come from the ResetAcquisitionResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ResetAcquisitionResultFields":
        self._alias = alias
        return self


class RevokeGroupConstraintWaiverResultFields(GraphQLField):
    @classmethod
    def waiver(cls) -> "GroupConstraintWaiverFields":
        """The revoked waiver."""
        return GroupConstraintWaiverFields("waiver")

    def fields(
        self,
        *subfields: Union[
            RevokeGroupConstraintWaiverResultGraphQLField, "GroupConstraintWaiverFields"
        ],
    ) -> "RevokeGroupConstraintWaiverResultFields":
        """Subfields should come from the RevokeGroupConstraintWaiverResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RevokeGroupConstraintWaiverResultFields":
        self._alias = alias
        return self


class RevokeUserInvitationResultFields(GraphQLField):
    @classmethod
    def invitation(cls) -> "UserInvitationFields":
        """The revoked invitation."""
        return UserInvitationFields("invitation")

    def fields(
        self,
        *subfields: Union[
            RevokeUserInvitationResultGraphQLField, "UserInvitationFields"
        ],
    ) -> "RevokeUserInvitationResultFields":
        """Subfields should come from the RevokeUserInvitationResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RevokeUserInvitationResultFields":
        self._alias = alias
        return self


class RightAscensionFields(GraphQLField):
    hms: "RightAscensionGraphQLField" = RightAscensionGraphQLField("hms")
    "Right Ascension (RA) in HH:MM:SS.SSS format"
    hours: "RightAscensionGraphQLField" = RightAscensionGraphQLField("hours")
    "Right Ascension (RA) in hours"
    degrees: "RightAscensionGraphQLField" = RightAscensionGraphQLField("degrees")
    "Right Ascension (RA) in degrees"
    microseconds: "RightAscensionGraphQLField" = RightAscensionGraphQLField(
        "microseconds"
    )
    "Right Ascension (RA) in µs"

    def fields(self, *subfields: RightAscensionGraphQLField) -> "RightAscensionFields":
        """Subfields should come from the RightAscensionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RightAscensionFields":
        self._alias = alias
        return self


class RightAscensionArcFields(GraphQLField):
    type_: "RightAscensionArcGraphQLField" = RightAscensionArcGraphQLField("type")

    @classmethod
    def start(cls) -> "RightAscensionFields":
        return RightAscensionFields("start")

    @classmethod
    def end(cls) -> "RightAscensionFields":
        return RightAscensionFields("end")

    def fields(
        self, *subfields: Union[RightAscensionArcGraphQLField, "RightAscensionFields"]
    ) -> "RightAscensionArcFields":
        """Subfields should come from the RightAscensionArcFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "RightAscensionArcFields":
        self._alias = alias
        return self


class SchedulingConstraintsFields(GraphQLField):
    """Configuration that controls how and when the Scheduler may plan execution of an
    observation, including whether it can be split across multiple visits and any
    timing constraints."""

    too_activation: "SchedulingConstraintsGraphQLField" = (
        SchedulingConstraintsGraphQLField("tooActivation")
    )
    "Whether this observation is a Target of Opportunity, and how disruptive its\nexecution may be.  Declared, not derived: an observation is a Target of\nOpportunity exactly when this is above `NONE`, whatever its asterism holds.\nAn observation above its program's `tooActivationCeiling`, when the program\nhas one, is flagged and cannot become ready to execute."
    scheduling_mode: "SchedulingConstraintsGraphQLField" = (
        SchedulingConstraintsGraphQLField("schedulingMode")
    )
    "What the Scheduler may do to this observation."

    @classmethod
    def timing_windows(cls) -> "TimingWindowFields":
        """One or more windows during which the observation is permitted to execute.  If
        empty, there are no timing constraints for the observation."""
        return TimingWindowFields("timingWindows")

    def fields(
        self, *subfields: Union[SchedulingConstraintsGraphQLField, "TimingWindowFields"]
    ) -> "SchedulingConstraintsFields":
        """Subfields should come from the SchedulingConstraintsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SchedulingConstraintsFields":
        self._alias = alias
        return self


class ScienceFields(GraphQLField):
    """Science step"""

    step_type: "ScienceGraphQLField" = ScienceGraphQLField("stepType")
    "Step type"

    def fields(self, *subfields: ScienceGraphQLField) -> "ScienceFields":
        """Subfields should come from the ScienceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScienceFields":
        self._alias = alias
        return self


class ScienceProgramReferenceFields(GraphQLField):
    label: "ScienceProgramReferenceGraphQLField" = ScienceProgramReferenceGraphQLField(
        "label"
    )
    type_: "ScienceProgramReferenceGraphQLField" = ScienceProgramReferenceGraphQLField(
        "type"
    )
    science_subtype: "ScienceProgramReferenceGraphQLField" = (
        ScienceProgramReferenceGraphQLField("scienceSubtype")
    )
    semester: "ScienceProgramReferenceGraphQLField" = (
        ScienceProgramReferenceGraphQLField("semester")
    )
    semester_index: "ScienceProgramReferenceGraphQLField" = (
        ScienceProgramReferenceGraphQLField("semesterIndex")
    )

    def fields(
        self, *subfields: ScienceProgramReferenceGraphQLField
    ) -> "ScienceProgramReferenceFields":
        """Subfields should come from the ScienceProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScienceProgramReferenceFields":
        self._alias = alias
        return self


class ScienceRequirementsFields(GraphQLField):
    mode: "ScienceRequirementsGraphQLField" = ScienceRequirementsGraphQLField("mode")
    "Science mode"

    @classmethod
    def exposure_time_mode(cls) -> "ExposureTimeModeFields":
        """Requested exposure time mode."""
        return ExposureTimeModeFields("exposureTimeMode")

    @classmethod
    def spectroscopy(cls) -> "SpectroscopyScienceRequirementsFields":
        """Spectroscopy requirements, if mode is Spectroscopy, this mode must be set"""
        return SpectroscopyScienceRequirementsFields("spectroscopy")

    @classmethod
    def imaging(cls) -> "ImagingScienceRequirementsFields":
        """Imaging requirements, if mode is Imaging, this mode must be set"""
        return ImagingScienceRequirementsFields("imaging")

    def fields(
        self,
        *subfields: Union[
            ScienceRequirementsGraphQLField,
            "ExposureTimeModeFields",
            "ImagingScienceRequirementsFields",
            "SpectroscopyScienceRequirementsFields",
        ],
    ) -> "ScienceRequirementsFields":
        """Subfields should come from the ScienceRequirementsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScienceRequirementsFields":
        self._alias = alias
        return self


class ScorpioAtomFields(GraphQLField):
    """SCORPIO atom, a collection of steps that should be executed in their entirety"""

    id: "ScorpioAtomGraphQLField" = ScorpioAtomGraphQLField("id")
    "Atom id"
    description: "ScorpioAtomGraphQLField" = ScorpioAtomGraphQLField("description")
    "Optional description of the atom."
    observe_class: "ScorpioAtomGraphQLField" = ScorpioAtomGraphQLField("observeClass")
    "Observe class for this atom as a whole (combined observe class for each of\nits steps)."

    @classmethod
    def steps(cls) -> "ScorpioStepFields":
        """Individual steps that comprise the atom"""
        return ScorpioStepFields("steps")

    def fields(
        self, *subfields: Union[ScorpioAtomGraphQLField, "ScorpioStepFields"]
    ) -> "ScorpioAtomFields":
        """Subfields should come from the ScorpioAtomFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScorpioAtomFields":
        self._alias = alias
        return self


class ScorpioDynamicFields(GraphQLField):
    """SCORPIO instrument configuration for a single step.  Only the visible channels
    are represented.  A channel that is off is null."""

    @classmethod
    def g(cls) -> "ScorpioVisChannelFields":
        return ScorpioVisChannelFields("g")

    @classmethod
    def r(cls) -> "ScorpioVisChannelFields":
        return ScorpioVisChannelFields("r")

    @classmethod
    def i(cls) -> "ScorpioVisChannelFields":
        return ScorpioVisChannelFields("i")

    @classmethod
    def z(cls) -> "ScorpioVisChannelFields":
        return ScorpioVisChannelFields("z")

    fpu_mask: "ScorpioDynamicGraphQLField" = ScorpioDynamicGraphQLField("fpuMask")
    "Focal plane mask in use."
    fpu: "ScorpioDynamicGraphQLField" = ScorpioDynamicGraphQLField("fpu")
    "The slit, when the focal plane mask is LONG_SLIT."
    disperser: "ScorpioDynamicGraphQLField" = ScorpioDynamicGraphQLField("disperser")

    def fields(
        self, *subfields: Union[ScorpioDynamicGraphQLField, "ScorpioVisChannelFields"]
    ) -> "ScorpioDynamicFields":
        """Subfields should come from the ScorpioDynamicFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScorpioDynamicFields":
        self._alias = alias
        return self


class ScorpioExecutionConfigFields(GraphQLField):
    """SCORPIO Execution Config"""

    @classmethod
    def static(cls) -> "ScorpioStaticFields":
        """SCORPIO static configuration"""
        return ScorpioStaticFields("static")

    @classmethod
    def science(cls) -> "ScorpioExecutionSequenceFields":
        """SCORPIO science execution"""
        return ScorpioExecutionSequenceFields("science")

    def fields(
        self,
        *subfields: Union[
            ScorpioExecutionConfigGraphQLField,
            "ScorpioExecutionSequenceFields",
            "ScorpioStaticFields",
        ],
    ) -> "ScorpioExecutionConfigFields":
        """Subfields should come from the ScorpioExecutionConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScorpioExecutionConfigFields":
        self._alias = alias
        return self


class ScorpioExecutionSequenceFields(GraphQLField):
    """Next atom to execute and potential future atoms."""

    @classmethod
    def next_atom(cls) -> "ScorpioAtomFields":
        """Next atom to execute."""
        return ScorpioAtomFields("nextAtom")

    @classmethod
    def possible_future(cls) -> "ScorpioAtomFields":
        """(Prefix of the) remaining atoms to execute, if any."""
        return ScorpioAtomFields("possibleFuture")

    has_more: "ScorpioExecutionSequenceGraphQLField" = (
        ScorpioExecutionSequenceGraphQLField("hasMore")
    )
    "Whether there are more anticipated atoms than those that appear in\n'possibleFuture'."

    def fields(
        self,
        *subfields: Union[ScorpioExecutionSequenceGraphQLField, "ScorpioAtomFields"],
    ) -> "ScorpioExecutionSequenceFields":
        """Subfields should come from the ScorpioExecutionSequenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScorpioExecutionSequenceFields":
        self._alias = alias
        return self


class ScorpioImagingFields(GraphQLField):
    """SCORPIO Imaging mode.  Only the visible arm is configured, with one exposure
    time mode for each of its channels.  All channels are exposed at once, so the
    offsets apply to every channel."""

    channel_selection: "ScorpioImagingGraphQLField" = ScorpioImagingGraphQLField(
        "channelSelection"
    )
    "The arms used for science.  Only VIS_ONLY is currently supported."
    step_count: "ScorpioImagingGraphQLField" = ScorpioImagingGraphQLField("stepCount")
    "Number of science object steps, one at each offset.  Each step takes the\nexposure count of every channel.  Sky steps are not included."

    @classmethod
    def g(cls) -> "ExposureTimeModeFields":
        """Exposure time mode of the g channel.  It has the same exposure time and count
        as r, which shares its detector controller."""
        return ExposureTimeModeFields("g")

    @classmethod
    def r(cls) -> "ExposureTimeModeFields":
        """Exposure time mode of the r channel.  It has the same exposure time and count
        as g, which shares its detector controller."""
        return ExposureTimeModeFields("r")

    @classmethod
    def i(cls) -> "ExposureTimeModeFields":
        """Exposure time mode of the i channel.  It has the same exposure time and count
        as z, which shares its detector controller."""
        return ExposureTimeModeFields("i")

    @classmethod
    def z(cls) -> "ExposureTimeModeFields":
        """Exposure time mode of the z channel.  It has the same exposure time and count
        as i, which shares its detector controller."""
        return ExposureTimeModeFields("z")

    @classmethod
    def pattern(cls) -> "ImagingPatternFields":
        """Where the telescope is positioned for each step, and in which order object
        and sky positions are taken."""
        return ImagingPatternFields("pattern")

    round_up: "ScorpioImagingGraphQLField" = ScorpioImagingGraphQLField("roundUp")
    "When true every repetition of the pattern is completed, so more object steps\nthan `stepCount` may be collected.  When false the object steps stop at\n`stepCount`, and the sky positions of the repetition that is under way are\nstill taken."

    def fields(
        self,
        *subfields: Union[
            ScorpioImagingGraphQLField, "ExposureTimeModeFields", "ImagingPatternFields"
        ],
    ) -> "ScorpioImagingFields":
        """Subfields should come from the ScorpioImagingFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScorpioImagingFields":
        self._alias = alias
        return self


class ScorpioLongSlitFields(GraphQLField):
    """SCORPIO Long Slit mode.  Only the visible arm is configured, with one exposure
    time mode for each of its channels."""

    fpu: "ScorpioLongSlitGraphQLField" = ScorpioLongSlitGraphQLField("fpu")
    "The long slit."
    channel_selection: "ScorpioLongSlitGraphQLField" = ScorpioLongSlitGraphQLField(
        "channelSelection"
    )
    "The arms used for science.  Only VIS_ONLY is currently supported."

    @classmethod
    def g(cls) -> "ExposureTimeModeFields":
        """Exposure time mode of the g channel.  It has the same exposure time and count
        as r, which shares its detector controller."""
        return ExposureTimeModeFields("g")

    @classmethod
    def r(cls) -> "ExposureTimeModeFields":
        """Exposure time mode of the r channel.  It has the same exposure time and count
        as g, which shares its detector controller."""
        return ExposureTimeModeFields("r")

    @classmethod
    def i(cls) -> "ExposureTimeModeFields":
        """Exposure time mode of the i channel.  It has the same exposure time and count
        as z, which shares its detector controller."""
        return ExposureTimeModeFields("i")

    @classmethod
    def z(cls) -> "ExposureTimeModeFields":
        """Exposure time mode of the z channel.  It has the same exposure time and count
        as i, which shares its detector controller."""
        return ExposureTimeModeFields("z")

    @classmethod
    def telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Effective telescope configs (explicit override coalesced with the default)."""
        return SlitTelescopeConfigsFields("telescopeConfigs")

    @classmethod
    def default_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Default telescope configs: four positions along the slit,
        q = 0, -15, +15, 0 arcsec, all guided."""
        return SlitTelescopeConfigsFields("defaultTelescopeConfigs")

    @classmethod
    def explicit_telescope_configs(cls) -> "SlitTelescopeConfigsFields":
        """Optional explicitly specified telescope configs. If set they override the
        default."""
        return SlitTelescopeConfigsFields("explicitTelescopeConfigs")

    repeats: "ScorpioLongSlitGraphQLField" = ScorpioLongSlitGraphQLField("repeats")
    "Number of passes over the telescope configs (nod-and-read).  Defaults to 1."

    def fields(
        self,
        *subfields: Union[
            ScorpioLongSlitGraphQLField,
            "ExposureTimeModeFields",
            "SlitTelescopeConfigsFields",
        ],
    ) -> "ScorpioLongSlitFields":
        """Subfields should come from the ScorpioLongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScorpioLongSlitFields":
        self._alias = alias
        return self


class ScorpioStaticFields(GraphQLField):
    """SCORPIO configuration that applies across all steps."""

    channel_selection: "ScorpioStaticGraphQLField" = ScorpioStaticGraphQLField(
        "channelSelection"
    )

    def fields(self, *subfields: ScorpioStaticGraphQLField) -> "ScorpioStaticFields":
        """Subfields should come from the ScorpioStaticFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScorpioStaticFields":
        self._alias = alias
        return self


class ScorpioStepFields(GraphQLField):
    """SCORPIO step with potential breakpoint."""

    @classmethod
    def instrument_config(cls) -> "ScorpioDynamicFields":
        """Instrument configuration for this step"""
        return ScorpioDynamicFields("instrumentConfig")

    id: "ScorpioStepGraphQLField" = ScorpioStepGraphQLField("id")
    "Step id"
    breakpoint: "ScorpioStepGraphQLField" = ScorpioStepGraphQLField("breakpoint")
    "Whether to pause before the execution of this step"

    @classmethod
    def step_config(cls) -> "StepConfigInterface":
        """The sequence step itself"""
        return StepConfigInterface("stepConfig")

    @classmethod
    def telescope_config(cls) -> "TelescopeConfigFields":
        """The telescope configuration at this step."""
        return TelescopeConfigFields("telescopeConfig")

    @classmethod
    def estimate(cls) -> "StepEstimateFields":
        """Time estimate for this step's execution"""
        return StepEstimateFields("estimate")

    observe_class: "ScorpioStepGraphQLField" = ScorpioStepGraphQLField("observeClass")
    "Observe class for this step"

    def fields(
        self,
        *subfields: Union[
            ScorpioStepGraphQLField,
            "ScorpioDynamicFields",
            "StepConfigInterface",
            "StepEstimateFields",
            "TelescopeConfigFields",
        ],
    ) -> "ScorpioStepFields":
        """Subfields should come from the ScorpioStepFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScorpioStepFields":
        self._alias = alias
        return self


class ScorpioVisChannelFields(GraphQLField):
    """SCORPIO visible channel configuration for a single step."""

    @classmethod
    def exposure_time(cls) -> "TimeSpanFields":
        return TimeSpanFields("exposureTime")

    exposure_count: "ScorpioVisChannelGraphQLField" = ScorpioVisChannelGraphQLField(
        "exposureCount"
    )
    readout_mode: "ScorpioVisChannelGraphQLField" = ScorpioVisChannelGraphQLField(
        "readoutMode"
    )

    def fields(
        self, *subfields: Union[ScorpioVisChannelGraphQLField, "TimeSpanFields"]
    ) -> "ScorpioVisChannelFields":
        """Subfields should come from the ScorpioVisChannelFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "ScorpioVisChannelFields":
        self._alias = alias
        return self


class SequenceDigestFields(GraphQLField):
    observe_class: "SequenceDigestGraphQLField" = SequenceDigestGraphQLField(
        "observeClass"
    )
    "ObserveClass of the whole sequence."

    @classmethod
    def time_estimate(cls) -> "CategorizedTimeFields":
        """Time estimate for the whole sequence."""
        return CategorizedTimeFields("timeEstimate")

    @classmethod
    def telescope_configs(cls) -> "TelescopeConfigFields":
        """TelescopeConfig (offset + guiding) for each step."""
        return TelescopeConfigFields("telescopeConfigs")

    atom_count: "SequenceDigestGraphQLField" = SequenceDigestGraphQLField("atomCount")
    "Total count of anticipated atoms, including the 'nextAtom', 'possibleFuture'\nand any remaining atoms not included in 'possibleFuture'."
    gcal_sets: "SequenceDigestGraphQLField" = SequenceDigestGraphQLField("gcalSets")
    "Number of GCAL sets: atoms that contain at least one GCAL step.  A set may\nhold only a flat or only an arc, so this cannot be derived from the step\ncounts in 'steps'."

    @classmethod
    def steps(cls) -> "StepDigestsFields":
        """Steps in the sequence by kind, with their counts and times."""
        return StepDigestsFields("steps")

    execution_state: "SequenceDigestGraphQLField" = SequenceDigestGraphQLField(
        "executionState"
    )
    "Execution state for the sequence. Note, acquisition sequences are never\n'COMPLETED'.  The execution state for the observation as a whole is that of\nthe science sequence."

    @classmethod
    def step_violations(cls) -> "StepViolationFields":
        """The problems found in steps of the sequence, errors first, each reported once
        however many steps share it.  They include the instrument's exposure rules
        that steps violate (CONFIGURATION_ERROR for exposures that cannot be taken,
        EXPOSURE_TIME_WARNING for those merely outside the recommended range, which
        are reported for science steps alone) and, for GMOS spectroscopy, science
        steps exposed to second order light (SECOND_ORDER_OVERLAP).  They also
        include the calibrations left out of a generated sequence because no Smart
        GCAL entry is defined for their configuration (MISSING_SMART_GCAL), which no
        step shows."""
        return StepViolationFields("stepViolations")

    def fields(
        self,
        *subfields: Union[
            SequenceDigestGraphQLField,
            "CategorizedTimeFields",
            "StepDigestsFields",
            "StepViolationFields",
            "TelescopeConfigFields",
        ],
    ) -> "SequenceDigestFields":
        """Subfields should come from the SequenceDigestFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SequenceDigestFields":
        self._alias = alias
        return self


class SequenceEventFields(GraphQLField):
    """Sequence-level events.  As commands are issued to execute a sequence, corresponding events are generated."""

    id: "SequenceEventGraphQLField" = SequenceEventGraphQLField("id")
    "Event id."

    @classmethod
    def visit(cls) -> "VisitFields":
        """Visit associated with the event."""
        return VisitFields("visit")

    @classmethod
    def observation(cls) -> "ObservationFields":
        """Observation whose execution produced this event."""
        return ObservationFields("observation")

    recorded_time: "SequenceEventGraphQLField" = SequenceEventGraphQLField(
        "recordedTime"
    )
    "Time at which this event was recorded in the database."
    received: "SequenceEventGraphQLField" = SequenceEventGraphQLField("received")
    "Deprecated alias for `recordedTime`."
    client_time: "SequenceEventGraphQLField" = SequenceEventGraphQLField("clientTime")
    "Client-supplied event time, if provided."
    effective_time: "SequenceEventGraphQLField" = SequenceEventGraphQLField(
        "effectiveTime"
    )
    "Time we associate with this event.  This is the client-supplied event time when\none was provided, otherwise the time the event was recorded (see `recordedTime`)."
    event_type: "SequenceEventGraphQLField" = SequenceEventGraphQLField("eventType")
    "Event type."
    command: "SequenceEventGraphQLField" = SequenceEventGraphQLField("command")
    "Sequence event data."
    idempotency_key: "SequenceEventGraphQLField" = SequenceEventGraphQLField(
        "idempotencyKey"
    )
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."

    def fields(
        self,
        *subfields: Union[
            SequenceEventGraphQLField, "ObservationFields", "VisitFields"
        ],
    ) -> "SequenceEventFields":
        """Subfields should come from the SequenceEventFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SequenceEventFields":
        self._alias = alias
        return self


class SetAllocationsResultFields(GraphQLField):
    @classmethod
    def allocations(cls) -> "AllocationFields":
        return AllocationFields("allocations")

    def fields(
        self, *subfields: Union[SetAllocationsResultGraphQLField, "AllocationFields"]
    ) -> "SetAllocationsResultFields":
        """Subfields should come from the SetAllocationsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SetAllocationsResultFields":
        self._alias = alias
        return self


class SetGuideTargetResultFields(GraphQLField):
    """The result of selecting the guide target of an observation."""

    @classmethod
    def observation(cls) -> "ObservationFields":
        return ObservationFields("observation")

    def fields(
        self, *subfields: Union[SetGuideTargetResultGraphQLField, "ObservationFields"]
    ) -> "SetGuideTargetResultFields":
        """Subfields should come from the SetGuideTargetResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SetGuideTargetResultFields":
        self._alias = alias
        return self


class SetProgramReferenceResultFields(GraphQLField):
    @classmethod
    def reference(cls) -> "ProgramReferenceInterface":
        """The resulting program reference, if any."""
        return ProgramReferenceInterface("reference")

    def fields(
        self,
        *subfields: Union[
            SetProgramReferenceResultGraphQLField, "ProgramReferenceInterface"
        ],
    ) -> "SetProgramReferenceResultFields":
        """Subfields should come from the SetProgramReferenceResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SetProgramReferenceResultFields":
        self._alias = alias
        return self


class SetProgramResourceLimitResultFields(GraphQLField):
    """The result of `setProgramResourceLimit`."""

    @classmethod
    def program(cls) -> "ProgramFields":
        """The updated program."""
        return ProgramFields("program")

    def fields(
        self,
        *subfields: Union[SetProgramResourceLimitResultGraphQLField, "ProgramFields"],
    ) -> "SetProgramResourceLimitResultFields":
        """Subfields should come from the SetProgramResourceLimitResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SetProgramResourceLimitResultFields":
        self._alias = alias
        return self


class SetProposalStatusResultFields(GraphQLField):
    """The result of setting the proposal status."""

    @classmethod
    def program(cls) -> "ProgramFields":
        """The program on which the proposal status was set. Returning the program allows checking
        the proposal reference, program reference and other values that can be affected by changing
        the proposal status."""
        return ProgramFields("program")

    def fields(
        self, *subfields: Union[SetProposalStatusResultGraphQLField, "ProgramFields"]
    ) -> "SetProposalStatusResultFields":
        """Subfields should come from the SetProposalStatusResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SetProposalStatusResultFields":
        self._alias = alias
        return self


class SetupTimeFields(GraphQLField):
    @classmethod
    def full(cls) -> "TimeSpanFields":
        """Full setup time estimate, including slew, configuration and target acquisition"""
        return TimeSpanFields("full")

    @classmethod
    def reacquisition(cls) -> "TimeSpanFields":
        """A reduced setup time contemplating reacquiring a previously acquired target"""
        return TimeSpanFields("reacquisition")

    def fields(
        self, *subfields: Union[SetupTimeGraphQLField, "TimeSpanFields"]
    ) -> "SetupTimeFields":
        """Subfields should come from the SetupTimeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SetupTimeFields":
        self._alias = alias
        return self


class SiderealFields(GraphQLField):
    @classmethod
    def ra(cls) -> "RightAscensionFields":
        """Right ascension at epoch"""
        return RightAscensionFields("ra")

    @classmethod
    def dec(cls) -> "DeclinationFields":
        """Declination at epoch"""
        return DeclinationFields("dec")

    epoch: "SiderealGraphQLField" = SiderealGraphQLField("epoch")
    "Epoch, time of base observation"

    @classmethod
    def proper_motion(cls) -> "ProperMotionFields":
        """Proper motion per year in right ascension and declination"""
        return ProperMotionFields("properMotion")

    @classmethod
    def radial_velocity(cls) -> "RadialVelocityFields":
        """Radial velocity"""
        return RadialVelocityFields("radialVelocity")

    @classmethod
    def parallax(cls) -> "ParallaxFields":
        """Parallax"""
        return ParallaxFields("parallax")

    @classmethod
    def catalog_info(cls) -> "CatalogInfoFields":
        """Catalog info, if any, describing from where the information in this target was obtained"""
        return CatalogInfoFields("catalogInfo")

    def fields(
        self,
        *subfields: Union[
            SiderealGraphQLField,
            "CatalogInfoFields",
            "DeclinationFields",
            "ParallaxFields",
            "ProperMotionFields",
            "RadialVelocityFields",
            "RightAscensionFields",
        ],
    ) -> "SiderealFields":
        """Subfields should come from the SiderealFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SiderealFields":
        self._alias = alias
        return self


class SignalToNoiseAtFields(GraphQLField):
    """Calculated signal to noise at a specific wavelength"""

    single: "SignalToNoiseAtGraphQLField" = SignalToNoiseAtGraphQLField("single")
    "Single exposure signal to noise"
    total: "SignalToNoiseAtGraphQLField" = SignalToNoiseAtGraphQLField("total")
    "Total exposure signal to noise"

    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        """Wavelength sn was calculated at"""
        return WavelengthFields("wavelength")

    def fields(
        self, *subfields: Union[SignalToNoiseAtGraphQLField, "WavelengthFields"]
    ) -> "SignalToNoiseAtFields":
        """Subfields should come from the SignalToNoiseAtFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SignalToNoiseAtFields":
        self._alias = alias
        return self


class SignalToNoiseExposureTimeModeFields(GraphQLField):
    """Signal to noise exposure time mode"""

    value: "SignalToNoiseExposureTimeModeGraphQLField" = (
        SignalToNoiseExposureTimeModeGraphQLField("value")
    )
    "Signal/Noise value"

    @classmethod
    def at(cls) -> "WavelengthFields":
        """Signal/Noise wavelength"""
        return WavelengthFields("at")

    def fields(
        self,
        *subfields: Union[
            SignalToNoiseExposureTimeModeGraphQLField, "WavelengthFields"
        ],
    ) -> "SignalToNoiseExposureTimeModeFields":
        """Subfields should come from the SignalToNoiseExposureTimeModeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SignalToNoiseExposureTimeModeFields":
        self._alias = alias
        return self


class SiteCoordinateLimitsFields(GraphQLField):
    """Coordinate limits per site."""

    @classmethod
    def north(cls) -> "CoordinateLimitsFields":
        """Gemini North coordinate limits."""
        return CoordinateLimitsFields("north")

    @classmethod
    def south(cls) -> "CoordinateLimitsFields":
        """Gemini South coordinate limits."""
        return CoordinateLimitsFields("south")

    def fields(
        self,
        *subfields: Union[SiteCoordinateLimitsGraphQLField, "CoordinateLimitsFields"],
    ) -> "SiteCoordinateLimitsFields":
        """Subfields should come from the SiteCoordinateLimitsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SiteCoordinateLimitsFields":
        self._alias = alias
        return self


class SlewEventFields(GraphQLField):
    """Slew events."""

    id: "SlewEventGraphQLField" = SlewEventGraphQLField("id")
    "Event id."

    @classmethod
    def visit(cls) -> "VisitFields":
        """Visit associated with the event."""
        return VisitFields("visit")

    @classmethod
    def observation(cls) -> "ObservationFields":
        """Observation whose execution produced this event."""
        return ObservationFields("observation")

    recorded_time: "SlewEventGraphQLField" = SlewEventGraphQLField("recordedTime")
    "Time at which this event was recorded in the database."
    received: "SlewEventGraphQLField" = SlewEventGraphQLField("received")
    "Deprecated alias for `recordedTime`."
    client_time: "SlewEventGraphQLField" = SlewEventGraphQLField("clientTime")
    "Client-supplied event time, if provided."
    effective_time: "SlewEventGraphQLField" = SlewEventGraphQLField("effectiveTime")
    "Time we associate with this event.  This is the client-supplied event time when\none was provided, otherwise the time the event was recorded (see `recordedTime`)."
    event_type: "SlewEventGraphQLField" = SlewEventGraphQLField("eventType")
    "Event type."
    slew_stage: "SlewEventGraphQLField" = SlewEventGraphQLField("slewStage")
    "Slew event data."
    idempotency_key: "SlewEventGraphQLField" = SlewEventGraphQLField("idempotencyKey")
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."

    def fields(
        self,
        *subfields: Union[SlewEventGraphQLField, "ObservationFields", "VisitFields"],
    ) -> "SlewEventFields":
        """Subfields should come from the SlewEventFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SlewEventFields":
        self._alias = alias
        return self


class SlitTelescopeConfigsFields(GraphQLField):
    """A list of telescope configurations associated with a slit. The discriminant
    `offsetMode` selects which of `alongSlit` or `toSky` is populated."""

    offset_mode: "SlitTelescopeConfigsGraphQLField" = SlitTelescopeConfigsGraphQLField(
        "offsetMode"
    )

    @classmethod
    def along_slit(cls) -> "TelescopeConfigAlongSlitFields":
        return TelescopeConfigAlongSlitFields("alongSlit")

    @classmethod
    def to_sky(cls) -> "TelescopeConfigSpecFields":
        return TelescopeConfigSpecFields("toSky")

    def fields(
        self,
        *subfields: Union[
            SlitTelescopeConfigsGraphQLField,
            "TelescopeConfigAlongSlitFields",
            "TelescopeConfigSpecFields",
        ],
    ) -> "SlitTelescopeConfigsFields":
        """Subfields should come from the SlitTelescopeConfigsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SlitTelescopeConfigsFields":
        self._alias = alias
        return self


class SmartGcalFields(GraphQLField):
    """SmartGcal step configuration."""

    smart_gcal_type: "SmartGcalGraphQLField" = SmartGcalGraphQLField("smartGcalType")
    step_type: "SmartGcalGraphQLField" = SmartGcalGraphQLField("stepType")
    "Step type"

    def fields(self, *subfields: SmartGcalGraphQLField) -> "SmartGcalFields":
        """Subfields should come from the SmartGcalFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SmartGcalFields":
        self._alias = alias
        return self


class SourceProfileFields(GraphQLField):
    """Source profile, exactly one of the fields will be defined"""

    @classmethod
    def point(cls) -> "SpectralDefinitionIntegratedFields":
        """point source, integrated units"""
        return SpectralDefinitionIntegratedFields("point")

    @classmethod
    def uniform(cls) -> "SpectralDefinitionSurfaceFields":
        """uniform source, surface units"""
        return SpectralDefinitionSurfaceFields("uniform")

    @classmethod
    def gaussian(cls) -> "GaussianSourceFields":
        """gaussian source, integrated units"""
        return GaussianSourceFields("gaussian")

    def fields(
        self,
        *subfields: Union[
            SourceProfileGraphQLField,
            "GaussianSourceFields",
            "SpectralDefinitionIntegratedFields",
            "SpectralDefinitionSurfaceFields",
        ],
    ) -> "SourceProfileFields":
        """Subfields should come from the SourceProfileFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SourceProfileFields":
        self._alias = alias
        return self


class SpectralDefinitionIntegratedFields(GraphQLField):
    """Spectral definition integrated.  Exactly one of the fields will be defined."""

    @classmethod
    def band_normalized(cls) -> "BandNormalizedIntegratedFields":
        """Band normalized spectral definition"""
        return BandNormalizedIntegratedFields("bandNormalized")

    @classmethod
    def emission_lines(cls) -> "EmissionLinesIntegratedFields":
        """Emission lines spectral definition"""
        return EmissionLinesIntegratedFields("emissionLines")

    def fields(
        self,
        *subfields: Union[
            SpectralDefinitionIntegratedGraphQLField,
            "BandNormalizedIntegratedFields",
            "EmissionLinesIntegratedFields",
        ],
    ) -> "SpectralDefinitionIntegratedFields":
        """Subfields should come from the SpectralDefinitionIntegratedFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectralDefinitionIntegratedFields":
        self._alias = alias
        return self


class SpectralDefinitionSurfaceFields(GraphQLField):
    """Spectral definition surface.  Exactly one of the fields will be defined."""

    @classmethod
    def band_normalized(cls) -> "BandNormalizedSurfaceFields":
        """Band normalized spectral definition"""
        return BandNormalizedSurfaceFields("bandNormalized")

    @classmethod
    def emission_lines(cls) -> "EmissionLinesSurfaceFields":
        """Emission lines spectral definition"""
        return EmissionLinesSurfaceFields("emissionLines")

    def fields(
        self,
        *subfields: Union[
            SpectralDefinitionSurfaceGraphQLField,
            "BandNormalizedSurfaceFields",
            "EmissionLinesSurfaceFields",
        ],
    ) -> "SpectralDefinitionSurfaceFields":
        """Subfields should come from the SpectralDefinitionSurfaceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectralDefinitionSurfaceFields":
        self._alias = alias
        return self


class SpectroscopyConfigOptionFields(GraphQLField):
    """Describes an instrument configuration option for spectroscopy."""

    name: "SpectroscopyConfigOptionGraphQLField" = SpectroscopyConfigOptionGraphQLField(
        "name"
    )
    instrument: "SpectroscopyConfigOptionGraphQLField" = (
        SpectroscopyConfigOptionGraphQLField("instrument")
    )
    focal_plane: "SpectroscopyConfigOptionGraphQLField" = (
        SpectroscopyConfigOptionGraphQLField("focalPlane")
    )
    fpu_label: "SpectroscopyConfigOptionGraphQLField" = (
        SpectroscopyConfigOptionGraphQLField("fpuLabel")
    )

    @classmethod
    def slit_width(cls) -> "AngleFields":
        return AngleFields("slitWidth")

    @classmethod
    def slit_length(cls) -> "AngleFields":
        return AngleFields("slitLength")

    disperser_label: "SpectroscopyConfigOptionGraphQLField" = (
        SpectroscopyConfigOptionGraphQLField("disperserLabel")
    )
    filter_label: "SpectroscopyConfigOptionGraphQLField" = (
        SpectroscopyConfigOptionGraphQLField("filterLabel")
    )

    @classmethod
    def wavelength_min(cls) -> "WavelengthFields":
        return WavelengthFields("wavelengthMin")

    @classmethod
    def wavelength_max(cls) -> "WavelengthFields":
        return WavelengthFields("wavelengthMax")

    @classmethod
    def wavelength_optimal(cls) -> "WavelengthFields":
        return WavelengthFields("wavelengthOptimal")

    @classmethod
    def wavelength_coverage(cls) -> "WavelengthFields":
        return WavelengthFields("wavelengthCoverage")

    resolution: "SpectroscopyConfigOptionGraphQLField" = (
        SpectroscopyConfigOptionGraphQLField("resolution")
    )
    adaptive_optics: "SpectroscopyConfigOptionGraphQLField" = (
        SpectroscopyConfigOptionGraphQLField("adaptiveOptics")
    )
    capability: "SpectroscopyConfigOptionGraphQLField" = (
        SpectroscopyConfigOptionGraphQLField("capability")
    )
    "A special capability (if any) that the configuration may have."
    site: "SpectroscopyConfigOptionGraphQLField" = SpectroscopyConfigOptionGraphQLField(
        "site"
    )

    @classmethod
    def flamingos_2(cls) -> "SpectroscopyConfigOptionFlamingos2Fields":
        """For Flamingos2 options, the Flamingos 2configuration.  Null for other
        instruments."""
        return SpectroscopyConfigOptionFlamingos2Fields("flamingos2")

    @classmethod
    def ghost(cls) -> "SpectroscopyConfigOptionGhostFields":
        """For GHOST options, the GHOST configuration.  Null for other instruments."""
        return SpectroscopyConfigOptionGhostFields("ghost")

    @classmethod
    def gmos_north(cls) -> "SpectroscopyConfigOptionGmosNorthFields":
        """For GMOS North options, the GMOS North configuration.  Null for other
        instruments."""
        return SpectroscopyConfigOptionGmosNorthFields("gmosNorth")

    @classmethod
    def gmos_south(cls) -> "SpectroscopyConfigOptionGmosSouthFields":
        """For GMOS South options, the GMOS South configuration.  Null for other
        instruments."""
        return SpectroscopyConfigOptionGmosSouthFields("gmosSouth")

    @classmethod
    def gnirs(cls) -> "SpectroscopyConfigOptionGnirsFields":
        """For GNIRS options, the GNIRS configuration.  Null for other instruments."""
        return SpectroscopyConfigOptionGnirsFields("gnirs")

    @classmethod
    def scorpio(cls) -> "SpectroscopyConfigOptionScorpioFields":
        """For SCORPIO options, the SCORPIO configuration.  Null for other instruments."""
        return SpectroscopyConfigOptionScorpioFields("scorpio")

    def fields(
        self,
        *subfields: Union[
            SpectroscopyConfigOptionGraphQLField,
            "AngleFields",
            "SpectroscopyConfigOptionFlamingos2Fields",
            "SpectroscopyConfigOptionGhostFields",
            "SpectroscopyConfigOptionGmosNorthFields",
            "SpectroscopyConfigOptionGmosSouthFields",
            "SpectroscopyConfigOptionGnirsFields",
            "SpectroscopyConfigOptionScorpioFields",
            "WavelengthFields",
        ],
    ) -> "SpectroscopyConfigOptionFields":
        """Subfields should come from the SpectroscopyConfigOptionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectroscopyConfigOptionFields":
        self._alias = alias
        return self


class SpectroscopyConfigOptionFlamingos2Fields(GraphQLField):
    fpu: "SpectroscopyConfigOptionFlamingos2GraphQLField" = (
        SpectroscopyConfigOptionFlamingos2GraphQLField("fpu")
    )
    "The builtin FPU, present for single-slit configurations. Null for multislit\n(MOS) configurations, where the focal-plane unit is a custom mask."
    custom_slit_width: "SpectroscopyConfigOptionFlamingos2GraphQLField" = (
        SpectroscopyConfigOptionFlamingos2GraphQLField("customSlitWidth")
    )
    "The custom mask slit width, present for multislit (MOS) configurations. Null\nfor single-slit configurations, where the width is implied by `fpu`."
    disperser: "SpectroscopyConfigOptionFlamingos2GraphQLField" = (
        SpectroscopyConfigOptionFlamingos2GraphQLField("disperser")
    )
    filter_: "SpectroscopyConfigOptionFlamingos2GraphQLField" = (
        SpectroscopyConfigOptionFlamingos2GraphQLField("filter")
    )

    def fields(
        self, *subfields: SpectroscopyConfigOptionFlamingos2GraphQLField
    ) -> "SpectroscopyConfigOptionFlamingos2Fields":
        """Subfields should come from the SpectroscopyConfigOptionFlamingos2Fields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectroscopyConfigOptionFlamingos2Fields":
        self._alias = alias
        return self


class SpectroscopyConfigOptionGhostFields(GraphQLField):
    resolution_mode: "SpectroscopyConfigOptionGhostGraphQLField" = (
        SpectroscopyConfigOptionGhostGraphQLField("resolutionMode")
    )
    binning: "SpectroscopyConfigOptionGhostGraphQLField" = (
        SpectroscopyConfigOptionGhostGraphQLField("binning")
    )

    def fields(
        self, *subfields: SpectroscopyConfigOptionGhostGraphQLField
    ) -> "SpectroscopyConfigOptionGhostFields":
        """Subfields should come from the SpectroscopyConfigOptionGhostFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectroscopyConfigOptionGhostFields":
        self._alias = alias
        return self


class SpectroscopyConfigOptionGmosNorthFields(GraphQLField):
    fpu: "SpectroscopyConfigOptionGmosNorthGraphQLField" = (
        SpectroscopyConfigOptionGmosNorthGraphQLField("fpu")
    )
    "The builtin FPU, present for single-slit configurations. Null for multislit\n(MOS) configurations, where the focal-plane unit is a custom mask."
    custom_slit_width: "SpectroscopyConfigOptionGmosNorthGraphQLField" = (
        SpectroscopyConfigOptionGmosNorthGraphQLField("customSlitWidth")
    )
    "The custom mask slit width, present for multislit (MOS) configurations. Null\nfor single-slit configurations, where the width is implied by `fpu`."
    grating: "SpectroscopyConfigOptionGmosNorthGraphQLField" = (
        SpectroscopyConfigOptionGmosNorthGraphQLField("grating")
    )
    filter_: "SpectroscopyConfigOptionGmosNorthGraphQLField" = (
        SpectroscopyConfigOptionGmosNorthGraphQLField("filter")
    )

    def fields(
        self, *subfields: SpectroscopyConfigOptionGmosNorthGraphQLField
    ) -> "SpectroscopyConfigOptionGmosNorthFields":
        """Subfields should come from the SpectroscopyConfigOptionGmosNorthFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectroscopyConfigOptionGmosNorthFields":
        self._alias = alias
        return self


class SpectroscopyConfigOptionGmosSouthFields(GraphQLField):
    fpu: "SpectroscopyConfigOptionGmosSouthGraphQLField" = (
        SpectroscopyConfigOptionGmosSouthGraphQLField("fpu")
    )
    "The builtin FPU, present for single-slit configurations. Null for multislit\n(MOS) configurations, where the focal-plane unit is a custom mask."
    custom_slit_width: "SpectroscopyConfigOptionGmosSouthGraphQLField" = (
        SpectroscopyConfigOptionGmosSouthGraphQLField("customSlitWidth")
    )
    "The custom mask slit width, present for multislit (MOS) configurations. Null\nfor single-slit configurations, where the width is implied by `fpu`."
    grating: "SpectroscopyConfigOptionGmosSouthGraphQLField" = (
        SpectroscopyConfigOptionGmosSouthGraphQLField("grating")
    )
    filter_: "SpectroscopyConfigOptionGmosSouthGraphQLField" = (
        SpectroscopyConfigOptionGmosSouthGraphQLField("filter")
    )

    def fields(
        self, *subfields: SpectroscopyConfigOptionGmosSouthGraphQLField
    ) -> "SpectroscopyConfigOptionGmosSouthFields":
        """Subfields should come from the SpectroscopyConfigOptionGmosSouthFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectroscopyConfigOptionGmosSouthFields":
        self._alias = alias
        return self


class SpectroscopyConfigOptionGnirsFields(GraphQLField):
    grating: "SpectroscopyConfigOptionGnirsGraphQLField" = (
        SpectroscopyConfigOptionGnirsGraphQLField("grating")
    )
    filter_: "SpectroscopyConfigOptionGnirsGraphQLField" = (
        SpectroscopyConfigOptionGnirsGraphQLField("filter")
    )
    fpu_slit: "SpectroscopyConfigOptionGnirsGraphQLField" = (
        SpectroscopyConfigOptionGnirsGraphQLField("fpuSlit")
    )
    "Long-slit FPU, when this option is a single-slit configuration. Exactly one of\n`fpuSlit` / `fpuIfu` is present."
    fpu_ifu: "SpectroscopyConfigOptionGnirsGraphQLField" = (
        SpectroscopyConfigOptionGnirsGraphQLField("fpuIfu")
    )
    "IFU FPU, when this option is an integral field unit configuration. Exactly one\nof `fpuSlit` / `fpuIfu` is present."
    prism: "SpectroscopyConfigOptionGnirsGraphQLField" = (
        SpectroscopyConfigOptionGnirsGraphQLField("prism")
    )
    camera: "SpectroscopyConfigOptionGnirsGraphQLField" = (
        SpectroscopyConfigOptionGnirsGraphQLField("camera")
    )

    def fields(
        self, *subfields: SpectroscopyConfigOptionGnirsGraphQLField
    ) -> "SpectroscopyConfigOptionGnirsFields":
        """Subfields should come from the SpectroscopyConfigOptionGnirsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectroscopyConfigOptionGnirsFields":
        self._alias = alias
        return self


class SpectroscopyConfigOptionScorpioFields(GraphQLField):
    """SCORPIO exposes every channel at once, so a spectroscopy option is identified
    by its long slit alone."""

    fpu: "SpectroscopyConfigOptionScorpioGraphQLField" = (
        SpectroscopyConfigOptionScorpioGraphQLField("fpu")
    )

    def fields(
        self, *subfields: SpectroscopyConfigOptionScorpioGraphQLField
    ) -> "SpectroscopyConfigOptionScorpioFields":
        """Subfields should come from the SpectroscopyConfigOptionScorpioFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectroscopyConfigOptionScorpioFields":
        self._alias = alias
        return self


class SpectroscopyScienceRequirementsFields(GraphQLField):
    @classmethod
    def wavelength(cls) -> "WavelengthFields":
        """Requested central wavelength"""
        return WavelengthFields("wavelength")

    resolution: "SpectroscopyScienceRequirementsGraphQLField" = (
        SpectroscopyScienceRequirementsGraphQLField("resolution")
    )
    "Requested resolution"

    @classmethod
    def wavelength_coverage(cls) -> "WavelengthFields":
        """Wavelength range"""
        return WavelengthFields("wavelengthCoverage")

    focal_plane: "SpectroscopyScienceRequirementsGraphQLField" = (
        SpectroscopyScienceRequirementsGraphQLField("focalPlane")
    )
    "Focal plane choice"

    @classmethod
    def focal_plane_angle(cls) -> "AngleFields":
        """Focal plane angle"""
        return AngleFields("focalPlaneAngle")

    capability: "SpectroscopyScienceRequirementsGraphQLField" = (
        SpectroscopyScienceRequirementsGraphQLField("capability")
    )
    "Spectroscopy Capabilities"

    def fields(
        self,
        *subfields: Union[
            SpectroscopyScienceRequirementsGraphQLField,
            "AngleFields",
            "WavelengthFields",
        ],
    ) -> "SpectroscopyScienceRequirementsFields":
        """Subfields should come from the SpectroscopyScienceRequirementsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpectroscopyScienceRequirementsFields":
        self._alias = alias
        return self


class SpiralTelescopeConfigGeneratorFields(GraphQLField):
    @classmethod
    def size(cls) -> "AngleFields":
        return AngleFields("size")

    @classmethod
    def center(cls) -> "OffsetFields":
        return OffsetFields("center")

    seed: "SpiralTelescopeConfigGeneratorGraphQLField" = (
        SpiralTelescopeConfigGeneratorGraphQLField("seed")
    )

    def fields(
        self,
        *subfields: Union[
            SpiralTelescopeConfigGeneratorGraphQLField, "AngleFields", "OffsetFields"
        ],
    ) -> "SpiralTelescopeConfigGeneratorFields":
        """Subfields should come from the SpiralTelescopeConfigGeneratorFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SpiralTelescopeConfigGeneratorFields":
        self._alias = alias
        return self


class StepConfigInterface(GraphQLField):
    """Step (bias, dark, gcal, science, etc.)"""

    step_type: "StepConfigGraphQLField" = StepConfigGraphQLField("stepType")
    "Step type"

    def fields(self, *subfields: StepConfigGraphQLField) -> "StepConfigInterface":
        """Subfields should come from the StepConfigInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "StepConfigInterface":
        self._alias = alias
        return self

    def on(self, type_name: str, *subfields: GraphQLField) -> "StepConfigInterface":
        self._inline_fragments[type_name] = subfields
        return self


class StepDigestFields(GraphQLField):
    """Summary of the steps of one kind (bias, dark, arc, flat or science) in a sequence."""

    count: "StepDigestGraphQLField" = StepDigestGraphQLField("count")
    "Number of steps."

    @classmethod
    def time(cls) -> "CategorizedTimeFields":
        """Time estimate for these steps, including any configuration change that precedes them."""
        return CategorizedTimeFields("time")

    def fields(
        self, *subfields: Union[StepDigestGraphQLField, "CategorizedTimeFields"]
    ) -> "StepDigestFields":
        """Subfields should come from the StepDigestFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "StepDigestFields":
        self._alias = alias
        return self


class StepDigestsFields(GraphQLField):
    """The steps of a sequence by step type, with GCAL steps split into arcs and
    flats.  The five digests partition the sequence, so their times sum to the
    sequence timeEstimate."""

    @classmethod
    def bias(cls) -> "StepDigestFields":
        """Steps of type BIAS."""
        return StepDigestFields("bias")

    @classmethod
    def dark(cls) -> "StepDigestFields":
        """Steps of type DARK."""
        return StepDigestFields("dark")

    @classmethod
    def arc(cls) -> "StepDigestFields":
        """GCAL and SmartGCAL arc steps."""
        return StepDigestFields("arc")

    @classmethod
    def flat(cls) -> "StepDigestFields":
        """GCAL and SmartGCAL flat steps, including any whose lamp is not an arc."""
        return StepDigestFields("flat")

    @classmethod
    def science(cls) -> "StepDigestFields":
        """Steps of type SCIENCE, which includes acquisition exposures."""
        return StepDigestFields("science")

    def fields(
        self, *subfields: Union[StepDigestsGraphQLField, "StepDigestFields"]
    ) -> "StepDigestsFields":
        """Subfields should come from the StepDigestsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "StepDigestsFields":
        self._alias = alias
        return self


class StepEstimateFields(GraphQLField):
    """Time estimate for an individual step, including configuration changes and
    dataset production."""

    @classmethod
    def config_change(cls) -> "AllConfigChangeEstimatesFields":
        """Configuration changes required before the step is executed.  This will
        obviously depend not only on the step configuration but also the previous
        step configuration."""
        return AllConfigChangeEstimatesFields("configChange")

    @classmethod
    def detector(cls) -> "AllDetectorEstimatesFields":
        """Time for producing the datasets for this step."""
        return AllDetectorEstimatesFields("detector")

    @classmethod
    def total(cls) -> "TimeSpanFields":
        """Total time estimate for the step."""
        return TimeSpanFields("total")

    def fields(
        self,
        *subfields: Union[
            StepEstimateGraphQLField,
            "AllConfigChangeEstimatesFields",
            "AllDetectorEstimatesFields",
            "TimeSpanFields",
        ],
    ) -> "StepEstimateFields":
        """Subfields should come from the StepEstimateFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "StepEstimateFields":
        self._alias = alias
        return self


class StepEventFields(GraphQLField):
    """Step-level events.  The execution of a single step will generate multiple events."""

    id: "StepEventGraphQLField" = StepEventGraphQLField("id")
    "Event id."

    @classmethod
    def visit(cls) -> "VisitFields":
        """Visit associated with the event."""
        return VisitFields("visit")

    @classmethod
    def observation(cls) -> "ObservationFields":
        """Observation whose execution produced this event."""
        return ObservationFields("observation")

    recorded_time: "StepEventGraphQLField" = StepEventGraphQLField("recordedTime")
    "Time at which this event was recorded in the database."
    received: "StepEventGraphQLField" = StepEventGraphQLField("received")
    "Deprecated alias for `recordedTime`."
    client_time: "StepEventGraphQLField" = StepEventGraphQLField("clientTime")
    "Client-supplied event time, if provided."
    effective_time: "StepEventGraphQLField" = StepEventGraphQLField("effectiveTime")
    "Time we associate with this event.  This is the client-supplied event time when\none was provided, otherwise the time the event was recorded (see `recordedTime`)."
    event_type: "StepEventGraphQLField" = StepEventGraphQLField("eventType")
    "Event type."

    @classmethod
    def atom(cls) -> "AtomRecordFields":
        """Atom associated with this event."""
        return AtomRecordFields("atom")

    @classmethod
    def step(cls) -> "StepRecordFields":
        """Step associated with this event."""
        return StepRecordFields("step")

    step_stage: "StepEventGraphQLField" = StepEventGraphQLField("stepStage")
    "Step execution stage."
    idempotency_key: "StepEventGraphQLField" = StepEventGraphQLField("idempotencyKey")
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe event is created and is used to enable problem-free retry in the case of\nfailure."

    def fields(
        self,
        *subfields: Union[
            StepEventGraphQLField,
            "AtomRecordFields",
            "ObservationFields",
            "StepRecordFields",
            "VisitFields",
        ],
    ) -> "StepEventFields":
        """Subfields should come from the StepEventFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "StepEventFields":
        self._alias = alias
        return self


class StepRecordFields(GraphQLField):
    """A step as recorded by Observe.  There will be one instrument configuration per
    instrument, all but one of which will be null."""

    id: "StepRecordGraphQLField" = StepRecordGraphQLField("id")
    "Step ID."
    index: "StepRecordGraphQLField" = StepRecordGraphQLField("index")
    "Step Index, relative to other step records in the observation."
    instrument: "StepRecordGraphQLField" = StepRecordGraphQLField("instrument")
    "Instrument associated with the step. This will indicate which of the\ninstrument-specific dynamic fields (e.g., `gmosNorth: GmosNorthDynamic`) is\ndefined."

    @classmethod
    def atom(cls) -> "AtomRecordFields":
        """The atom in which the step was executed."""
        return AtomRecordFields("atom")

    execution_state: "StepRecordGraphQLField" = StepRecordGraphQLField("executionState")
    "The execution state of this step, according to events received (if any) from\nObserve."

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """Time interval during which this step executed.  This measures the range of
        time from the first event to the last, whether or not the step ever
        actually completed."""
        return TimestampIntervalFields("interval")

    @classmethod
    def step_config(cls) -> "StepConfigInterface":
        """The step configuration, apart from instrument details found in the
        instrument-specific 'StepRecord' implementation."""
        return StepConfigInterface("stepConfig")

    @classmethod
    def telescope_config(cls) -> "TelescopeConfigFields":
        """The telescope configuration for this step."""
        return TelescopeConfigFields("telescopeConfig")

    observe_class: "StepRecordGraphQLField" = StepRecordGraphQLField("observeClass")
    "The observe class of this step."

    @classmethod
    def estimate(cls) -> "TimeSpanFields":
        """Original time estimate for executing this step."""
        return TimeSpanFields("estimate")

    qa_state: "StepRecordGraphQLField" = StepRecordGraphQLField("qaState")
    "QA state based on a combination of dataset QA states.  The worst QA state is\ntaken as the overall step QA state.  For example, one FAIL dataset will\nresult in the step having a FAIL QA state.  Unset QA states are ignored, but\nif none are set the result will be null."

    @classmethod
    def datasets(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "DatasetSelectResultFields":
        """Datasets associated with this step."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "DatasetId", "value": offset},
            "OFFSET_AT": {"type": "DatasetId", "value": offset_at},
            "OFFSET_AFTER": {"type": "DatasetId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return DatasetSelectResultFields("datasets", arguments=cleared_arguments)

    @classmethod
    def events(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "ExecutionEventSelectResultFields":
        """Execution events associated with this step."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "ExecutionEventId", "value": offset},
            "OFFSET_AT": {"type": "ExecutionEventId", "value": offset_at},
            "OFFSET_AFTER": {"type": "ExecutionEventId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return ExecutionEventSelectResultFields("events", arguments=cleared_arguments)

    @classmethod
    def flamingos_2(cls) -> "Flamingos2DynamicFields":
        """Flamingos 2 instrument configuration for this step, if any.  This will be null
        unless the `instrument` discriminator is "FLAMINGOS2"."""
        return Flamingos2DynamicFields("flamingos2")

    @classmethod
    def ghost(cls) -> "GhostDynamicFields":
        """Ghost instrument configuration for this step, if any. This will be null unless
        the `instrument` discriminator is "GHOST"."""
        return GhostDynamicFields("ghost")

    @classmethod
    def gmos_north(cls) -> "GmosNorthDynamicFields":
        """GMOS North instrument configuration for this step, if any.  This will be null
        unless the `instrument` discriminator is "GMOS_NORTH"."""
        return GmosNorthDynamicFields("gmosNorth")

    @classmethod
    def gmos_south(cls) -> "GmosSouthDynamicFields":
        """GMOS South instrument configuration for this step, if any.  This will be null
        unless the `instrument` discriminator is "GMOS_SOUTH"."""
        return GmosSouthDynamicFields("gmosSouth")

    @classmethod
    def igrins_2(cls) -> "Igrins2DynamicFields":
        """IGRINS-2 instrument configuration for this step, if any.  This will be null
        unless the `instrument` discriminator is "IGRINS2"."""
        return Igrins2DynamicFields("igrins2")

    @classmethod
    def gnirs(cls) -> "GnirsDynamicFields":
        """GNIRS instrument configuration for this step, if any.  This will be null
        unless the `instrument` discriminator is "GNIRS"."""
        return GnirsDynamicFields("gnirs")

    @classmethod
    def scorpio(cls) -> "ScorpioDynamicFields":
        """SCORPIO instrument configuration for this step, if any.  This will be null
        unless the `instrument` discriminator is "SCORPIO"."""
        return ScorpioDynamicFields("scorpio")

    def fields(
        self,
        *subfields: Union[
            StepRecordGraphQLField,
            "AtomRecordFields",
            "DatasetSelectResultFields",
            "ExecutionEventSelectResultFields",
            "Flamingos2DynamicFields",
            "GhostDynamicFields",
            "GmosNorthDynamicFields",
            "GmosSouthDynamicFields",
            "GnirsDynamicFields",
            "Igrins2DynamicFields",
            "ScorpioDynamicFields",
            "StepConfigInterface",
            "TelescopeConfigFields",
            "TimeSpanFields",
            "TimestampIntervalFields",
        ],
    ) -> "StepRecordFields":
        """Subfields should come from the StepRecordFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "StepRecordFields":
        self._alias = alias
        return self


class StepRecordSelectResultFields(GraphQLField):
    """StepRecord query results, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "StepRecordFields":
        """Matching step records up to the return size limit of 1000."""
        return StepRecordFields("matches")

    has_more: "StepRecordSelectResultGraphQLField" = StepRecordSelectResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self, *subfields: Union[StepRecordSelectResultGraphQLField, "StepRecordFields"]
    ) -> "StepRecordSelectResultFields":
        """Subfields should come from the StepRecordSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "StepRecordSelectResultFields":
        self._alias = alias
        return self


class StepViolationFields(GraphQLField):
    """A problem found in steps of a sequence, as the observation validation it
    raises."""

    code: "StepViolationGraphQLField" = StepViolationGraphQLField("code")
    "The validation code reported for the problem."
    severity: "StepViolationGraphQLField" = StepViolationGraphQLField("severity")
    "Whether the problem is an error or a warning, as determined by the code."
    message: "StepViolationGraphQLField" = StepViolationGraphQLField("message")
    'The problem as a sentence, e.g. "Exposure times for GMOS North must be at\nleast 1 s."'

    def fields(self, *subfields: StepViolationGraphQLField) -> "StepViolationFields":
        """Subfields should come from the StepViolationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "StepViolationFields":
        self._alias = alias
        return self


class SubaruCallPropertiesFields(GraphQLField):
    """Subaru-specific CfP properties.  Note, properties shared across all observatories
    are found in the `CallForProposals` type."""

    type_: "SubaruCallPropertiesGraphQLField" = SubaruCallPropertiesGraphQLField("type")
    "Subaru proposal type."
    instruments: "SubaruCallPropertiesGraphQLField" = SubaruCallPropertiesGraphQLField(
        "instruments"
    )
    "When specified, the observations executed in this Call may only use these\ninstruments.  When not specified, all otherwise available instruments may be\nused."

    @classmethod
    def coordinate_limits(cls) -> "CoordinateLimitsFields":
        """Coordinate limits, associated with Subaru, for targets that may be observed in
        this Call for Proposals."""
        return CoordinateLimitsFields("coordinateLimits")

    def fields(
        self,
        *subfields: Union[SubaruCallPropertiesGraphQLField, "CoordinateLimitsFields"],
    ) -> "SubaruCallPropertiesFields":
        """Subfields should come from the SubaruCallPropertiesFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SubaruCallPropertiesFields":
        self._alias = alias
        return self


class SubaruProgramReferenceFields(GraphQLField):
    """Reference for a Subaru time-exchange program."""

    label: "SubaruProgramReferenceGraphQLField" = SubaruProgramReferenceGraphQLField(
        "label"
    )
    type_: "SubaruProgramReferenceGraphQLField" = SubaruProgramReferenceGraphQLField(
        "type"
    )
    semester: "SubaruProgramReferenceGraphQLField" = SubaruProgramReferenceGraphQLField(
        "semester"
    )
    semester_index: "SubaruProgramReferenceGraphQLField" = (
        SubaruProgramReferenceGraphQLField("semesterIndex")
    )
    subaru_type: "SubaruProgramReferenceGraphQLField" = (
        SubaruProgramReferenceGraphQLField("subaruType")
    )
    "The Subaru call type (normal or intensive) that determines the reference letter (U or I)."

    def fields(
        self, *subfields: SubaruProgramReferenceGraphQLField
    ) -> "SubaruProgramReferenceFields":
        """Subfields should come from the SubaruProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SubaruProgramReferenceFields":
        self._alias = alias
        return self


class SubaruProposalTypeFields(GraphQLField):
    """Proposal properties for an exchange proposal requesting time at Subaru."""

    min_percent_time: "SubaruProposalTypeGraphQLField" = SubaruProposalTypeGraphQLField(
        "minPercentTime"
    )
    "Minimum percentage of observing time required to consider this proposal\nsuccessful."

    @classmethod
    def partner_splits(cls) -> "PartnerSplitFields":
        """Describes how time for the program will be apportioned across partners."""
        return PartnerSplitFields("partnerSplits")

    def fields(
        self, *subfields: Union[SubaruProposalTypeGraphQLField, "PartnerSplitFields"]
    ) -> "SubaruProposalTypeFields":
        """Subfields should come from the SubaruProposalTypeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SubaruProposalTypeFields":
        self._alias = alias
        return self


class SystemProgramReferenceFields(GraphQLField):
    label: "SystemProgramReferenceGraphQLField" = SystemProgramReferenceGraphQLField(
        "label"
    )
    type_: "SystemProgramReferenceGraphQLField" = SystemProgramReferenceGraphQLField(
        "type"
    )

    def fields(
        self, *subfields: SystemProgramReferenceGraphQLField
    ) -> "SystemProgramReferenceFields":
        """Subfields should come from the SystemProgramReferenceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SystemProgramReferenceFields":
        self._alias = alias
        return self


class SystemVerificationFields(GraphQLField):
    """Proposal properties for System Verification CallForProposals."""

    science_subtype: "SystemVerificationGraphQLField" = SystemVerificationGraphQLField(
        "scienceSubtype"
    )
    "The science type of this Call for Proposals."
    min_percent_time: "SystemVerificationGraphQLField" = SystemVerificationGraphQLField(
        "minPercentTime"
    )
    "Minimum percentage of observing time required to consider this proposal\nsuccessful."

    def fields(
        self, *subfields: SystemVerificationGraphQLField
    ) -> "SystemVerificationFields":
        """Subfields should come from the SystemVerificationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "SystemVerificationFields":
        self._alias = alias
        return self


class TacFeedbackFields(GraphQLField):
    """The TAC (Time Allocation Committee) feedback of a time accounting category for
    a program."""

    time_accounting_category: "TacFeedbackGraphQLField" = TacFeedbackGraphQLField(
        "timeAccountingCategory"
    )
    "The time accounting category whose TAC provided the feedback."
    decision: "TacFeedbackGraphQLField" = TacFeedbackGraphQLField("decision")
    "The TAC's decision."
    ranking: "TacFeedbackGraphQLField" = TacFeedbackGraphQLField("ranking")
    "The TAC's ranking of the proposal."

    @classmethod
    def recommended_times(cls) -> "TacRecommendedTimeFields":
        """The time recommended by the TAC, at most one entry per science band, sorted
        by band.  Empty if the TAC recommends no time."""
        return TacRecommendedTimeFields("recommendedTimes")

    comments: "TacFeedbackGraphQLField" = TacFeedbackGraphQLField("comments")
    "The TAC's comments, if any."

    def fields(
        self, *subfields: Union[TacFeedbackGraphQLField, "TacRecommendedTimeFields"]
    ) -> "TacFeedbackFields":
        """Subfields should come from the TacFeedbackFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TacFeedbackFields":
        self._alias = alias
        return self


class TacFeedbackResultFields(GraphQLField):
    """The result of setting TAC feedback."""

    @classmethod
    def tac_feedback(cls) -> "TacFeedbackFields":
        """The TAC feedback, as updated."""
        return TacFeedbackFields("tacFeedback")

    def fields(
        self, *subfields: Union[TacFeedbackResultGraphQLField, "TacFeedbackFields"]
    ) -> "TacFeedbackResultFields":
        """Subfields should come from the TacFeedbackResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TacFeedbackResultFields":
        self._alias = alias
        return self


class TacRecommendedTimeFields(GraphQLField):
    """The time recommended by a TAC for a science band."""

    band: "TacRecommendedTimeGraphQLField" = TacRecommendedTimeGraphQLField("band")
    "The science band for which the time is recommended."

    @classmethod
    def time(cls) -> "TimeSpanFields":
        """The time recommended for this band, which is always positive."""
        return TimeSpanFields("time")

    def fields(
        self, *subfields: Union[TacRecommendedTimeGraphQLField, "TimeSpanFields"]
    ) -> "TacRecommendedTimeFields":
        """Subfields should come from the TacRecommendedTimeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TacRecommendedTimeFields":
        self._alias = alias
        return self


class TargetFields(GraphQLField):
    """Target description"""

    id: "TargetGraphQLField" = TargetGraphQLField("id")
    "Target ID"
    existence: "TargetGraphQLField" = TargetGraphQLField("existence")
    "DELETED or PRESENT"

    @classmethod
    def program(cls, include_deleted: bool) -> "ProgramFields":
        """Program that contains this target"""
        arguments: dict[str, dict[str, Any]] = {
            "includeDeleted": {"type": "Boolean!", "value": include_deleted}
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return ProgramFields("program", arguments=cleared_arguments)

    name: "TargetGraphQLField" = TargetGraphQLField("name")
    "Target name."
    disposition: "TargetGraphQLField" = TargetGraphQLField("disposition")
    "Target disposition. See TargetDisposition for more information."
    calibration_role: "TargetGraphQLField" = TargetGraphQLField("calibrationRole")
    "calibration role"

    @classmethod
    def source_profile(cls) -> "SourceProfileFields":
        """source profile"""
        return SourceProfileFields("sourceProfile")

    @classmethod
    def sidereal(cls) -> "SiderealFields":
        """Sidereal tracking information, if this is a sidereal target"""
        return SiderealFields("sidereal")

    @classmethod
    def nonsidereal(cls) -> "NonsiderealFields":
        """Nonsidereal tracking information, if this is a nonsidereal target"""
        return NonsiderealFields("nonsidereal")

    @classmethod
    def opportunity(cls) -> "OpportunityFields":
        """Target of opportunity range information, if this a TOO target"""
        return OpportunityFields("opportunity")

    def fields(
        self,
        *subfields: Union[
            TargetGraphQLField,
            "NonsiderealFields",
            "OpportunityFields",
            "ProgramFields",
            "SiderealFields",
            "SourceProfileFields",
        ],
    ) -> "TargetFields":
        """Subfields should come from the TargetFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TargetFields":
        self._alias = alias
        return self


class TargetEnvironmentFields(GraphQLField):
    @classmethod
    def asterism(cls, include_deleted: bool) -> "TargetFields":
        """All the observation's science targets, if any"""
        arguments: dict[str, dict[str, Any]] = {
            "includeDeleted": {"type": "Boolean!", "value": include_deleted}
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return TargetFields("asterism", arguments=cleared_arguments)

    @classmethod
    def first_science_target(cls, include_deleted: bool) -> "TargetFields":
        """First, perhaps only, science target in the asterism"""
        arguments: dict[str, dict[str, Any]] = {
            "includeDeleted": {"type": "Boolean!", "value": include_deleted}
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return TargetFields("firstScienceTarget", arguments=cleared_arguments)

    @classmethod
    def explicit_signal_to_noise_target(cls) -> "TargetFields":
        """The asterism target explicitly selected to drive the signal-to-noise (ITC)
        calculation, overriding the automatic choice. This is always one of the
        observation's asterism targets. When null, no explicit selection has been
        made and a representative target is chosen automatically; the target that will
        actually be used in that case is available via the `itc` field's `selected`
        result. It is set with `TargetEnvironmentInput.explicitSignalToNoiseTargetId`
        and is cleared automatically if the target is removed from the asterism."""
        return TargetFields("explicitSignalToNoiseTarget")

    @classmethod
    def base_position(cls) -> "BasePositionFields":
        """The base position used by navigate to slew and track the target.
        Uses the observation's stored observation time.
        Returns a GraphQL error when the observation time is required
        to compute the base but is not set on the observation."""
        return BasePositionFields("basePosition")

    @classmethod
    def guide_environment(cls) -> "GuideEnvironmentFields":
        """The guide target(s) and related information.
        If a guide target has been selected via `setGuideTarget`, that target will be
        returned. If it is not found or not usable, an error naming it will be
        returned; select another guide target or clear the selection to return to
        automatic selection. A selection is never discarded by observation or target
        changes. An observation target selected without a target id is an error if the
        observation has more than one science target. If no guide target has been
        selected, Gaia will be searched for the best guide target available and,
        behind Altair, the science targets are also considered. An observation target,
        sidereal or non-sidereal, is returned as the target it is, so the telescope
        follows it. An unguided observation has no guide targets and is not searched
        for any."""
        return GuideEnvironmentFields("guideEnvironment")

    @classmethod
    def guide_availability(
        cls, start: Any, end: Any
    ) -> "GuideAvailabilityPeriodFields":
        """Availability of guide stars during a specified time range.
        There can be multiple `GuideAvailabilityPeriod`s returned if availability changes over the time
        range. In this case, the `end` of one period will be the same as the `start` of the next period.
        An unguided observation has no periods."""
        arguments: dict[str, dict[str, Any]] = {
            "start": {"type": "Timestamp!", "value": start},
            "end": {"type": "Timestamp!", "value": end},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return GuideAvailabilityPeriodFields(
            "guideAvailability", arguments=cleared_arguments
        )

    @classmethod
    def explicit_base(cls) -> "CoordinatesFields":
        """When set, overrides the default base position of the target group"""
        return CoordinatesFields("explicitBase")

    guide_target_name: "TargetEnvironmentGraphQLField" = TargetEnvironmentGraphQLField(
        "guideTargetName"
    )
    "The name of the catalog guide star, if any, selected by `setGuideTarget`; null\nwhen the selection is automatic or an observation target.\nThe selection is returned until it is cleared or replaced, whether or not the\nstar is usable with the current observation settings."

    @classmethod
    def guide_target_selection(cls) -> "GuideTargetSelectionFields":
        """The guide target, if any, selected by hand with `setGuideTarget`; null when
        the selection is automatic. The selection is returned until it is cleared or
        replaced, whether or not the star is usable with the current observation
        settings."""
        return GuideTargetSelectionFields("guideTargetSelection")

    use_blind_offset: "TargetEnvironmentGraphQLField" = TargetEnvironmentGraphQLField(
        "useBlindOffset"
    )
    "Whether blind offset is enabled for this observation"

    @classmethod
    def blind_offset_target(cls) -> "TargetFields":
        """The target used for blind offset acquisition, if any"""
        return TargetFields("blindOffsetTarget")

    blind_offset_type: "TargetEnvironmentGraphQLField" = TargetEnvironmentGraphQLField(
        "blindOffsetType"
    )
    "The type of blind offset (automatic or manual) if a blind offset exists."
    guide_probe: "TargetEnvironmentGraphQLField" = TargetEnvironmentGraphQLField(
        "guideProbe"
    )
    "The guide probe the automatic guide star search uses: the explicit probe if\nset, otherwise the default. Null when no default can be determined."
    default_guide_probe: "TargetEnvironmentGraphQLField" = (
        TargetEnvironmentGraphQLField("defaultGuideProbe")
    )
    "The default guide probe for the observing mode and asterism track type. Null\nwhen the observation has no observing mode or targets, when the mode does not\nsupport guiding, or when the observation is a day calibration (twilights\nincluded), which is not guided.  GMOS nod & shuffle guides with the GMOS\nOIWFS only, so it has no default for a nonsidereal target."
    explicit_guide_probe: "TargetEnvironmentGraphQLField" = (
        TargetEnvironmentGraphQLField("explicitGuideProbe")
    )
    "The user selected guide probe, if any, set via\n`TargetEnvironmentInput.explicitGuideProbe`."
    cass_rotator: "TargetEnvironmentGraphQLField" = TargetEnvironmentGraphQLField(
        "cassRotator"
    )
    "The cassegrain rotator tracking mode: the value stored with the Altair\nconfiguration when the observation has one, otherwise derived from the\ninstrument."

    @classmethod
    def altair(cls) -> "AltairFields":
        """Altair adaptive optics configuration, only for GNIRS observations. Null when
        the observation does not observe behind Altair."""
        return AltairFields("altair")

    def fields(
        self,
        *subfields: Union[
            TargetEnvironmentGraphQLField,
            "AltairFields",
            "BasePositionFields",
            "CoordinatesFields",
            "GuideAvailabilityPeriodFields",
            "GuideEnvironmentFields",
            "GuideTargetSelectionFields",
            "TargetFields",
        ],
    ) -> "TargetEnvironmentFields":
        """Subfields should come from the TargetEnvironmentFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TargetEnvironmentFields":
        self._alias = alias
        return self


class TargetSelectResultFields(GraphQLField):
    """The matching target results, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "TargetFields":
        """Matching targets up to the return size limit of 1000"""
        return TargetFields("matches")

    has_more: "TargetSelectResultGraphQLField" = TargetSelectResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self, *subfields: Union[TargetSelectResultGraphQLField, "TargetFields"]
    ) -> "TargetSelectResultFields":
        """Subfields should come from the TargetSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TargetSelectResultFields":
        self._alias = alias
        return self


class TelescopeConfigFields(GraphQLField):
    @classmethod
    def offset(cls) -> "OffsetFields":
        """Offset"""
        return OffsetFields("offset")

    guiding: "TelescopeConfigGraphQLField" = TelescopeConfigGraphQLField("guiding")
    "Guide State (whether guiding is enabled for this step)"
    purpose: "TelescopeConfigGraphQLField" = TelescopeConfigGraphQLField("purpose")
    "What the position is for: observing the object or the sky.  Only object\npositions count toward the exposures an observation requests."

    def fields(
        self, *subfields: Union[TelescopeConfigGraphQLField, "OffsetFields"]
    ) -> "TelescopeConfigFields":
        """Subfields should come from the TelescopeConfigFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TelescopeConfigFields":
        self._alias = alias
        return self


class TelescopeConfigAlongSlitFields(GraphQLField):
    """Telescope configuration along the slit: a single `q` offset plus guide state."""

    @classmethod
    def q(cls) -> "OffsetQFields":
        return OffsetQFields("q")

    guiding: "TelescopeConfigAlongSlitGraphQLField" = (
        TelescopeConfigAlongSlitGraphQLField("guiding")
    )
    explicit_purpose: "TelescopeConfigAlongSlitGraphQLField" = (
        TelescopeConfigAlongSlitGraphQLField("explicitPurpose")
    )
    "The purpose, if specified explicitly.  Null when it is derived from the\nslit geometry."

    def fields(
        self, *subfields: Union[TelescopeConfigAlongSlitGraphQLField, "OffsetQFields"]
    ) -> "TelescopeConfigAlongSlitFields":
        """Subfields should come from the TelescopeConfigAlongSlitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TelescopeConfigAlongSlitFields":
        self._alias = alias
        return self


class TelescopeConfigGeneratorFields(GraphQLField):
    """An offset generator produces a series of offsets according to generator-specific
    parameters.  Only (at most) one of `enumerated`, `random`, `spiral` or `uniform`
    will be defined.  All others will be `null`.  The `generatorType` corresponds to
    the entry (if any) that is defined.  If the generator type of `NONE`, then none
    of the entries will be defined."""

    generator_type: "TelescopeConfigGeneratorGraphQLField" = (
        TelescopeConfigGeneratorGraphQLField("generatorType")
    )

    @classmethod
    def enumerated(cls) -> "EnumeratedTelescopeConfigGeneratorFields":
        return EnumeratedTelescopeConfigGeneratorFields("enumerated")

    @classmethod
    def random(cls) -> "RandomTelescopeConfigGeneratorFields":
        return RandomTelescopeConfigGeneratorFields("random")

    @classmethod
    def spiral(cls) -> "SpiralTelescopeConfigGeneratorFields":
        return SpiralTelescopeConfigGeneratorFields("spiral")

    @classmethod
    def uniform(cls) -> "UniformTelescopeConfigGeneratorFields":
        return UniformTelescopeConfigGeneratorFields("uniform")

    @classmethod
    def fixed_grid(cls) -> "FixedGridTelescopeConfigGeneratorFields":
        return FixedGridTelescopeConfigGeneratorFields("fixedGrid")

    def fields(
        self,
        *subfields: Union[
            TelescopeConfigGeneratorGraphQLField,
            "EnumeratedTelescopeConfigGeneratorFields",
            "FixedGridTelescopeConfigGeneratorFields",
            "RandomTelescopeConfigGeneratorFields",
            "SpiralTelescopeConfigGeneratorFields",
            "UniformTelescopeConfigGeneratorFields",
        ],
    ) -> "TelescopeConfigGeneratorFields":
        """Subfields should come from the TelescopeConfigGeneratorFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TelescopeConfigGeneratorFields":
        self._alias = alias
        return self


class TelescopeConfigSpecFields(GraphQLField):
    """A user-specified telescope position in an observation's offset pattern.  The
    purpose may be left unspecified, in which case it is derived from the
    instrument geometry: a position is on the object when the target falls inside
    (or on the edge of) the slit or IFU field.  This applies to IGRINS-2, GNIRS,
    Flamingos 2 and SCORPIO; other modes (e.g., GMOS, GHOST) treat a position with
    no explicit purpose as on the object."""

    @classmethod
    def offset(cls) -> "OffsetFields":
        """Offset"""
        return OffsetFields("offset")

    guiding: "TelescopeConfigSpecGraphQLField" = TelescopeConfigSpecGraphQLField(
        "guiding"
    )
    "Guide State (whether guiding is enabled at this position)"
    explicit_purpose: "TelescopeConfigSpecGraphQLField" = (
        TelescopeConfigSpecGraphQLField("explicitPurpose")
    )
    "The purpose, if specified explicitly.  Null when it is derived (see\n`TelescopeConfigSpec`)."

    def fields(
        self, *subfields: Union[TelescopeConfigSpecGraphQLField, "OffsetFields"]
    ) -> "TelescopeConfigSpecFields":
        """Subfields should come from the TelescopeConfigSpecFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TelescopeConfigSpecFields":
        self._alias = alias
        return self


class TelluricTypeFields(GraphQLField):
    """Telluric calibration type"""

    tag: "TelluricTypeGraphQLField" = TelluricTypeGraphQLField("tag")
    star_types: "TelluricTypeGraphQLField" = TelluricTypeGraphQLField("starTypes")
    count: "TelluricTypeGraphQLField" = TelluricTypeGraphQLField("count")

    def fields(self, *subfields: TelluricTypeGraphQLField) -> "TelluricTypeFields":
        """Subfields should come from the TelluricTypeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TelluricTypeFields":
        self._alias = alias
        return self


class TimeAndCountExposureTimeModeFields(GraphQLField):
    """Time and Count exposure time mode."""

    @classmethod
    def time(cls) -> "TimeSpanFields":
        """Exposure time of a single exposure (per coadd, for instruments with coadds)."""
        return TimeSpanFields("time")

    count: "TimeAndCountExposureTimeModeGraphQLField" = (
        TimeAndCountExposureTimeModeGraphQLField("count")
    )
    "Number of frames.  A frame is what the detector delivers: `coadds` exposures summed on chip."

    @classmethod
    def at(cls) -> "WavelengthFields":
        """S/N at Wavelength."""
        return WavelengthFields("at")

    def fields(
        self,
        *subfields: Union[
            TimeAndCountExposureTimeModeGraphQLField,
            "TimeSpanFields",
            "WavelengthFields",
        ],
    ) -> "TimeAndCountExposureTimeModeFields":
        """Subfields should come from the TimeAndCountExposureTimeModeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimeAndCountExposureTimeModeFields":
        self._alias = alias
        return self


class TimeChargeCorrectionFields(GraphQLField):
    """A manual correction to time accounting calculations.  Note that the
    application of a correction is bounded by a zero time span and the
    maximum time span."""

    created: "TimeChargeCorrectionGraphQLField" = TimeChargeCorrectionGraphQLField(
        "created"
    )
    "When the correction was made."
    charge_class: "TimeChargeCorrectionGraphQLField" = TimeChargeCorrectionGraphQLField(
        "chargeClass"
    )
    "The charge class to be corrected."
    op: "TimeChargeCorrectionGraphQLField" = TimeChargeCorrectionGraphQLField("op")
    "The operation (add or subtract) to perform."

    @classmethod
    def amount(cls) -> "TimeSpanFields":
        """The amount of time to add or subtract (respecting the min and max time span)."""
        return TimeSpanFields("amount")

    @classmethod
    def user(cls) -> "UserFields":
        """The user responsible for the change."""
        return UserFields("user")

    comment: "TimeChargeCorrectionGraphQLField" = TimeChargeCorrectionGraphQLField(
        "comment"
    )
    "Optional justification for the correction."

    def fields(
        self,
        *subfields: Union[
            TimeChargeCorrectionGraphQLField, "TimeSpanFields", "UserFields"
        ],
    ) -> "TimeChargeCorrectionFields":
        """Subfields should come from the TimeChargeCorrectionFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimeChargeCorrectionFields":
        self._alias = alias
        return self


class TimeChargeDaylightDiscountFields(GraphQLField):
    """A time charge discount that is applied when part of the observation is executed
    outside of nautical twilight boundaries.  The portion that occurs during day
    time is not charged."""

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """The interval during which this discount applies."""
        return TimestampIntervalFields("interval")

    @classmethod
    def amount(cls) -> "TimeSpanFields":
        """Time amount to discount from the program."""
        return TimeSpanFields("amount")

    comment: "TimeChargeDaylightDiscountGraphQLField" = (
        TimeChargeDaylightDiscountGraphQLField("comment")
    )
    "Additional detail."
    site: "TimeChargeDaylightDiscountGraphQLField" = (
        TimeChargeDaylightDiscountGraphQLField("site")
    )
    "The site where the observation was executed."

    def fields(
        self,
        *subfields: Union[
            TimeChargeDaylightDiscountGraphQLField,
            "TimeSpanFields",
            "TimestampIntervalFields",
        ],
    ) -> "TimeChargeDaylightDiscountFields":
        """Subfields should come from the TimeChargeDaylightDiscountFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimeChargeDaylightDiscountFields":
        self._alias = alias
        return self


class TimeChargeDiscountInterface(GraphQLField):
    """Describes a time charge discount, broken out by charge class.  For each class,
    the associated time is subtracted and then added to uncharged."""

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """The interval during which this discount applies."""
        return TimestampIntervalFields("interval")

    @classmethod
    def amount(cls) -> "TimeSpanFields":
        """Time amount to discount from the program."""
        return TimeSpanFields("amount")

    comment: "TimeChargeDiscountGraphQLField" = TimeChargeDiscountGraphQLField(
        "comment"
    )
    "Additional detail."

    def fields(
        self,
        *subfields: Union[
            TimeChargeDiscountGraphQLField, "TimeSpanFields", "TimestampIntervalFields"
        ],
    ) -> "TimeChargeDiscountInterface":
        """Subfields should come from the TimeChargeDiscountInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimeChargeDiscountInterface":
        self._alias = alias
        return self

    def on(
        self, type_name: str, *subfields: GraphQLField
    ) -> "TimeChargeDiscountInterface":
        self._inline_fragments[type_name] = subfields
        return self


class TimeChargeInvoiceFields(GraphQLField):
    """Detailed time accounting information for a visit, showing the raw execution
    time along with any automatically applied discounts (e.g., for bad weather)
    and manual adjustments made by staff."""

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """The interval over which the raw 'executionTime' was measured, before any
        discounts.  For most visits this is the same as the visit's own 'interval',
        from its first execution event to its last.  Visitor instrument visits,
        which record only slew events, are charged from the slew until the next
        chargeable visit at the site starts or, once the night is over, until
        nautical dawn, so for them it extends to that point.  Null if the visit has
        no events."""
        return TimestampIntervalFields("interval")

    @classmethod
    def execution_time(cls) -> "CategorizedTimeFields":
        """Raw execution time."""
        return CategorizedTimeFields("executionTime")

    @classmethod
    def discounts(cls) -> "TimeChargeDiscountInterface":
        """Automatic discounts for weather loss, fault reports, and non-passing datasets."""
        return TimeChargeDiscountInterface("discounts")

    @classmethod
    def corrections(cls) -> "TimeChargeCorrectionFields":
        """Any manual corrections to the execution time."""
        return TimeChargeCorrectionFields("corrections")

    @classmethod
    def final_charge(cls) -> "CategorizedTimeFields":
        """Final time charge once discounts and corrections have been applied to the
        initial 'executionTime'."""
        return CategorizedTimeFields("finalCharge")

    rules_version: "TimeChargeInvoiceGraphQLField" = TimeChargeInvoiceGraphQLField(
        "rulesVersion"
    )
    "The version of the time accounting rules that produced this charge.  Each\nchange to the rules gets a new version."
    frozen: "TimeChargeInvoiceGraphQLField" = TimeChargeInvoiceGraphQLField("frozen")
    "Whether the charge is frozen: worked out under earlier time accounting rules\nthan the ones in effect now.  A visit's charge follows the rules in effect\nwhile it was observed and reviewed, and a later change to the rules leaves it\nas it was.  A frozen charge isn't recomputed, so later changes to the visit,\nsuch as dataset QA updates, don't affect it.  Staff can still add\ncorrections, which apply right away, or recompute it under the current rules\nwith `unfreezeTimeAccounting`."

    def fields(
        self,
        *subfields: Union[
            TimeChargeInvoiceGraphQLField,
            "CategorizedTimeFields",
            "TimeChargeCorrectionFields",
            "TimeChargeDiscountInterface",
            "TimestampIntervalFields",
        ],
    ) -> "TimeChargeInvoiceFields":
        """Subfields should come from the TimeChargeInvoiceFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimeChargeInvoiceFields":
        self._alias = alias
        return self


class TimeChargeNoDataDiscountFields(GraphQLField):
    """A time charge discount that is applied when no data is collected during the
    entirety of the visit."""

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """The interval during which this discount applies."""
        return TimestampIntervalFields("interval")

    @classmethod
    def amount(cls) -> "TimeSpanFields":
        """Time amount to discount from the program."""
        return TimeSpanFields("amount")

    comment: "TimeChargeNoDataDiscountGraphQLField" = (
        TimeChargeNoDataDiscountGraphQLField("comment")
    )
    "Additional detail."

    def fields(
        self,
        *subfields: Union[
            TimeChargeNoDataDiscountGraphQLField,
            "TimeSpanFields",
            "TimestampIntervalFields",
        ],
    ) -> "TimeChargeNoDataDiscountFields":
        """Subfields should come from the TimeChargeNoDataDiscountFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimeChargeNoDataDiscountFields":
        self._alias = alias
        return self


class TimeChargeOverlapDiscountFields(GraphQLField):
    """A time charge discount that is applied when part of the observation is executed
    after an overlapping chargeable observation is started.  For example, when
    writing out datasets while slewing to a new target."""

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """The interval during which this discount applies."""
        return TimestampIntervalFields("interval")

    @classmethod
    def amount(cls) -> "TimeSpanFields":
        """Time amount to discount from the program."""
        return TimeSpanFields("amount")

    comment: "TimeChargeOverlapDiscountGraphQLField" = (
        TimeChargeOverlapDiscountGraphQLField("comment")
    )
    "Additional detail."

    @classmethod
    def observation(cls) -> "ObservationFields":
        """The overlapping observation."""
        return ObservationFields("observation")

    def fields(
        self,
        *subfields: Union[
            TimeChargeOverlapDiscountGraphQLField,
            "ObservationFields",
            "TimeSpanFields",
            "TimestampIntervalFields",
        ],
    ) -> "TimeChargeOverlapDiscountFields":
        """Subfields should come from the TimeChargeOverlapDiscountFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimeChargeOverlapDiscountFields":
        self._alias = alias
        return self


class TimeChargeQaDiscountFields(GraphQLField):
    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """The interval during which this discount applies."""
        return TimestampIntervalFields("interval")

    @classmethod
    def amount(cls) -> "TimeSpanFields":
        """Time amount to discount from the program."""
        return TimeSpanFields("amount")

    comment: "TimeChargeQaDiscountGraphQLField" = TimeChargeQaDiscountGraphQLField(
        "comment"
    )
    "Additional detail."

    @classmethod
    def datasets(cls) -> "DatasetFields":
        """Datasets associated with the discount."""
        return DatasetFields("datasets")

    def fields(
        self,
        *subfields: Union[
            TimeChargeQaDiscountGraphQLField,
            "DatasetFields",
            "TimeSpanFields",
            "TimestampIntervalFields",
        ],
    ) -> "TimeChargeQaDiscountFields":
        """Subfields should come from the TimeChargeQaDiscountFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimeChargeQaDiscountFields":
        self._alias = alias
        return self


class TimeSpanFields(GraphQLField):
    """Equivalent time amount in several unit options (e.g., 120 seconds or 2 minutes)"""

    microseconds: "TimeSpanGraphQLField" = TimeSpanGraphQLField("microseconds")
    "TimeSpan in µs"
    milliseconds: "TimeSpanGraphQLField" = TimeSpanGraphQLField("milliseconds")
    "TimeSpan in ms"
    seconds: "TimeSpanGraphQLField" = TimeSpanGraphQLField("seconds")
    "TimeSpan in seconds"
    minutes: "TimeSpanGraphQLField" = TimeSpanGraphQLField("minutes")
    "TimeSpan in minutes"
    hours: "TimeSpanGraphQLField" = TimeSpanGraphQLField("hours")
    "TimeSpan in hours"
    iso: "TimeSpanGraphQLField" = TimeSpanGraphQLField("iso")
    "TimeSpan as an ISO-8601 string"

    def fields(self, *subfields: TimeSpanGraphQLField) -> "TimeSpanFields":
        """Subfields should come from the TimeSpanFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimeSpanFields":
        self._alias = alias
        return self


class TimestampIntervalFields(GraphQLField):
    """Time interval marked by a start 'Timestamp' (inclusive) and an end 'Timestamp'
    (exclusive)."""

    start: "TimestampIntervalGraphQLField" = TimestampIntervalGraphQLField("start")
    "Start time of the interval (inclusive)."
    end: "TimestampIntervalGraphQLField" = TimestampIntervalGraphQLField("end")
    "End time of the interval (exclusive)."

    @classmethod
    def duration(cls) -> "TimeSpanFields":
        """Duration of the interval."""
        return TimeSpanFields("duration")

    def fields(
        self, *subfields: Union[TimestampIntervalGraphQLField, "TimeSpanFields"]
    ) -> "TimestampIntervalFields":
        """Subfields should come from the TimestampIntervalFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimestampIntervalFields":
        self._alias = alias
        return self


class TimingWindowFields(GraphQLField):
    inclusion: "TimingWindowGraphQLField" = TimingWindowGraphQLField("inclusion")
    "Whether this is an INCLUDE or EXCLUDE window."
    start_utc: "TimingWindowGraphQLField" = TimingWindowGraphQLField("startUtc")
    "Window start time, in UTC."
    end: "TimingWindowEndUnion" = TimingWindowEndUnion("end")
    "Window end. If absent, the window will never end."

    def fields(
        self, *subfields: Union[TimingWindowGraphQLField, "TimingWindowEndUnion"]
    ) -> "TimingWindowFields":
        """Subfields should come from the TimingWindowFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimingWindowFields":
        self._alias = alias
        return self


class TimingWindowEndAfterFields(GraphQLField):
    """Timing window end after a period of time."""

    @classmethod
    def after(cls) -> "TimeSpanFields":
        """Window duration."""
        return TimeSpanFields("after")

    @classmethod
    def repeat(cls) -> "TimingWindowRepeatFields":
        """Window repetetion. If absent, will not repeat."""
        return TimingWindowRepeatFields("repeat")

    def fields(
        self,
        *subfields: Union[
            TimingWindowEndAfterGraphQLField,
            "TimeSpanFields",
            "TimingWindowRepeatFields",
        ],
    ) -> "TimingWindowEndAfterFields":
        """Subfields should come from the TimingWindowEndAfterFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimingWindowEndAfterFields":
        self._alias = alias
        return self


class TimingWindowEndAtFields(GraphQLField):
    """Timing window end at a specified date and time."""

    at_utc: "TimingWindowEndAtGraphQLField" = TimingWindowEndAtGraphQLField("atUtc")
    "Window end date and time, in UTC."

    def fields(
        self, *subfields: TimingWindowEndAtGraphQLField
    ) -> "TimingWindowEndAtFields":
        """Subfields should come from the TimingWindowEndAtFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimingWindowEndAtFields":
        self._alias = alias
        return self


class TimingWindowRepeatFields(GraphQLField):
    """Timing window repetition"""

    @classmethod
    def period(cls) -> "TimeSpanFields":
        """Repeat period, counting from the start of the window."""
        return TimeSpanFields("period")

    times: "TimingWindowRepeatGraphQLField" = TimingWindowRepeatGraphQLField("times")
    "Repetition times. If absent, will repeat forever."

    def fields(
        self, *subfields: Union[TimingWindowRepeatGraphQLField, "TimeSpanFields"]
    ) -> "TimingWindowRepeatFields":
        """Subfields should come from the TimingWindowRepeatFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TimingWindowRepeatFields":
        self._alias = alias
        return self


class TooTriggerFields(GraphQLField):
    """A Target-of-Opportunity trigger: a per-attempt record of a request to activate a
    ToO observation, together with its lifecycle status."""

    id: "TooTriggerGraphQLField" = TooTriggerGraphQLField("id")
    "This trigger's unique id."

    @classmethod
    def observation(cls) -> "ObservationFields":
        """The observation this trigger is for."""
        return ObservationFields("observation")

    status: "TooTriggerGraphQLField" = TooTriggerGraphQLField("status")
    "The trigger's lifecycle status."
    too_activation: "TooTriggerGraphQLField" = TooTriggerGraphQLField("tooActivation")
    "The ToO activation this request was made at.  Fixed when the trigger is created\nand never changed: a request at a different activation is a different request,\nsince who is notified, how fast, and what they are expected to drop all differ.\nIf the observation's activation moves while this request is outstanding, this\ntrigger becomes SUPERSEDED and a successor carries the new value.  Never NONE."

    @classmethod
    def supersedes(cls) -> "TooTriggerFields":
        """The request this one replaced, null for a first request.  Following the chain
        back gives the moment the observation first went live at any activation, which
        `requestedAt` deliberately does not -- it is the age of this request, at this
        activation."""
        return TooTriggerFields("supersedes")

    resolution_reason: "TooTriggerGraphQLField" = TooTriggerGraphQLField(
        "resolutionReason"
    )
    "Reason accompanying a terminal transition (e.g. a denial or withdrawal), if any."
    requested_at: "TooTriggerGraphQLField" = TooTriggerGraphQLField("requestedAt")
    "When the trigger was requested (created)."

    @classmethod
    def requested_by(cls) -> "UserFields":
        """The user who requested the trigger, if known."""
        return UserFields("requestedBy")

    updated_at: "TooTriggerGraphQLField" = TooTriggerGraphQLField("updatedAt")
    "When the trigger was last modified."

    def fields(
        self,
        *subfields: Union[
            TooTriggerGraphQLField,
            "ObservationFields",
            "TooTriggerFields",
            "UserFields",
        ],
    ) -> "TooTriggerFields":
        """Subfields should come from the TooTriggerFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TooTriggerFields":
        self._alias = alias
        return self


class TooTriggerChronicleEntryFields(GraphQLField):
    """A single entry in the Target-of-Opportunity trigger chronicle: one transaction's
    worth of change to a trigger (its creation or a lifecycle transition)."""

    id: "TooTriggerChronicleEntryGraphQLField" = TooTriggerChronicleEntryGraphQLField(
        "id"
    )
    transaction_id: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("transactionId")
    )

    @classmethod
    def user(cls) -> "UserFields":
        """The user who performed the insertion or update, if known."""
        return UserFields("user")

    timestamp: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("timestamp")
    )
    "When the update happened."
    operation: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("operation")
    )
    "The database operation that was performed."

    @classmethod
    def too_trigger(cls) -> "TooTriggerFields":
        """The trigger that was inserted or updated."""
        return TooTriggerFields("tooTrigger")

    mod_observation_id: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("modObservationId")
    )
    mod_program_id: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("modProgramId")
    )
    mod_status: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("modStatus")
    )
    mod_resolution_reason: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("modResolutionReason")
    )
    mod_too_activation: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("modTooActivation")
    )
    "Always false on an update -- a trigger's activation never changes -- so this is\ntrue exactly on the row that recorded the trigger's creation."
    mod_supersedes: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("modSupersedes")
    )
    "As `modTooActivation`: only ever true on a creation."
    new_observation_id: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("newObservationId")
    )
    new_program_id: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("newProgramId")
    )
    new_status: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("newStatus")
    )
    new_resolution_reason: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("newResolutionReason")
    )
    new_too_activation: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("newTooActivation")
    )
    new_supersedes: "TooTriggerChronicleEntryGraphQLField" = (
        TooTriggerChronicleEntryGraphQLField("newSupersedes")
    )

    def fields(
        self,
        *subfields: Union[
            TooTriggerChronicleEntryGraphQLField, "TooTriggerFields", "UserFields"
        ],
    ) -> "TooTriggerChronicleEntryFields":
        """Subfields should come from the TooTriggerChronicleEntryFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TooTriggerChronicleEntryFields":
        self._alias = alias
        return self


class TooTriggerChronicleEntrySelectResultFields(GraphQLField):
    """The matching trigger chronicle entries, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "TooTriggerChronicleEntryFields":
        """Matching entries up to the return size limit of 1000."""
        return TooTriggerChronicleEntryFields("matches")

    has_more: "TooTriggerChronicleEntrySelectResultGraphQLField" = (
        TooTriggerChronicleEntrySelectResultGraphQLField("hasMore")
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self,
        *subfields: Union[
            TooTriggerChronicleEntrySelectResultGraphQLField,
            "TooTriggerChronicleEntryFields",
        ],
    ) -> "TooTriggerChronicleEntrySelectResultFields":
        """Subfields should come from the TooTriggerChronicleEntrySelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TooTriggerChronicleEntrySelectResultFields":
        self._alias = alias
        return self


class TooTriggerSelectResultFields(GraphQLField):
    """The matching triggers, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "TooTriggerFields":
        """Matching triggers up to the return size limit of 1000."""
        return TooTriggerFields("matches")

    has_more: "TooTriggerSelectResultGraphQLField" = TooTriggerSelectResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self, *subfields: Union[TooTriggerSelectResultGraphQLField, "TooTriggerFields"]
    ) -> "TooTriggerSelectResultFields":
        """Subfields should come from the TooTriggerSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "TooTriggerSelectResultFields":
        self._alias = alias
        return self


class UnattributedTimeFields(GraphQLField):
    """Time in a visit that was discounted or spent on steps that aren't charged, or a
    whole night without visits."""

    category: "UnattributedTimeGraphQLField" = UnattributedTimeGraphQLField("category")

    @classmethod
    def night(cls) -> "ObservingNightFields":
        """The night it belongs to."""
        return ObservingNightFields("night")

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """When it was.  Never overlaps any other uncharged time at the site."""
        return TimestampIntervalFields("interval")

    reason: "UnattributedTimeGraphQLField" = UnattributedTimeGraphQLField("reason")

    @classmethod
    def visit(cls) -> "VisitFields":
        """The visit, unless the reason is `NO_VISITS`."""
        return VisitFields("visit")

    def fields(
        self,
        *subfields: Union[
            UnattributedTimeGraphQLField,
            "ObservingNightFields",
            "TimestampIntervalFields",
            "VisitFields",
        ],
    ) -> "UnattributedTimeFields":
        """Subfields should come from the UnattributedTimeFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnattributedTimeFields":
        self._alias = alias
        return self


class UnchargedEndOfNightFields(GraphQLField):
    """Time between the end of the last visit's charge and nautical dawn."""

    category: "UnchargedEndOfNightGraphQLField" = UnchargedEndOfNightGraphQLField(
        "category"
    )

    @classmethod
    def night(cls) -> "ObservingNightFields":
        """The night it belongs to."""
        return ObservingNightFields("night")

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """When it was.  Never overlaps any other uncharged time at the site."""
        return TimestampIntervalFields("interval")

    @classmethod
    def preceding_event(cls) -> "ExecutionEventInterface":
        """The last event of the last visit."""
        return ExecutionEventInterface("precedingEvent")

    def fields(
        self,
        *subfields: Union[
            UnchargedEndOfNightGraphQLField,
            "ExecutionEventInterface",
            "ObservingNightFields",
            "TimestampIntervalFields",
        ],
    ) -> "UnchargedEndOfNightFields":
        """Subfields should come from the UnchargedEndOfNightFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnchargedEndOfNightFields":
        self._alias = alias
        return self


class UnchargedGapFields(GraphQLField):
    """Time between the end of one visit's charge and the start of the next visit.  A
    visit made with a visitor instrument is charged until the next one starts, so it
    is never followed by a gap."""

    category: "UnchargedGapGraphQLField" = UnchargedGapGraphQLField("category")

    @classmethod
    def night(cls) -> "ObservingNightFields":
        """The night it belongs to."""
        return ObservingNightFields("night")

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """When it was.  Never overlaps any other uncharged time at the site."""
        return TimestampIntervalFields("interval")

    @classmethod
    def preceding_event(cls) -> "ExecutionEventInterface":
        """The last event of the visit before the gap."""
        return ExecutionEventInterface("precedingEvent")

    @classmethod
    def following_event(cls) -> "ExecutionEventInterface":
        """The first event of the visit after the gap."""
        return ExecutionEventInterface("followingEvent")

    def fields(
        self,
        *subfields: Union[
            UnchargedGapGraphQLField,
            "ExecutionEventInterface",
            "ObservingNightFields",
            "TimestampIntervalFields",
        ],
    ) -> "UnchargedGapFields":
        """Subfields should come from the UnchargedGapFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnchargedGapFields":
        self._alias = alias
        return self


class UnchargedStartOfNightFields(GraphQLField):
    """Time between nautical dusk and the start of the first visit."""

    category: "UnchargedStartOfNightGraphQLField" = UnchargedStartOfNightGraphQLField(
        "category"
    )

    @classmethod
    def night(cls) -> "ObservingNightFields":
        """The night it belongs to."""
        return ObservingNightFields("night")

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """When it was.  Never overlaps any other uncharged time at the site."""
        return TimestampIntervalFields("interval")

    @classmethod
    def following_event(cls) -> "ExecutionEventInterface":
        """The first event of the first visit."""
        return ExecutionEventInterface("followingEvent")

    def fields(
        self,
        *subfields: Union[
            UnchargedStartOfNightGraphQLField,
            "ExecutionEventInterface",
            "ObservingNightFields",
            "TimestampIntervalFields",
        ],
    ) -> "UnchargedStartOfNightFields":
        """Subfields should come from the UnchargedStartOfNightFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnchargedStartOfNightFields":
        self._alias = alias
        return self


class UnchargedTimeInterface(GraphQLField):
    """Night time at a site that isn't charged to any program."""

    category: "UnchargedTimeGraphQLField" = UnchargedTimeGraphQLField("category")

    @classmethod
    def night(cls) -> "ObservingNightFields":
        """The night it belongs to."""
        return ObservingNightFields("night")

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """When it was.  Never overlaps any other uncharged time at the site."""
        return TimestampIntervalFields("interval")

    def fields(
        self,
        *subfields: Union[
            UnchargedTimeGraphQLField, "ObservingNightFields", "TimestampIntervalFields"
        ],
    ) -> "UnchargedTimeInterface":
        """Subfields should come from the UnchargedTimeInterface class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnchargedTimeInterface":
        self._alias = alias
        return self

    def on(self, type_name: str, *subfields: GraphQLField) -> "UnchargedTimeInterface":
        self._inline_fragments[type_name] = subfields
        return self


class UnchargedTimeSelectResultFields(GraphQLField):
    """The matching uncharged time entries, up to `LIMIT` or the maximum of 1000, and
    the totals of every match."""

    @classmethod
    def totals(cls) -> "UnchargedTimeTotalsFields":
        """Totals of everything that matches `WHERE`, including matches before
        `OFFSET_AT` or `OFFSET_AFTER` and beyond `LIMIT`.  They are worked out
        again for each request, so if time is reported or changes while a client
        pages through the matches, the totals of the later pages include it, even if
        it comes before their offset."""
        return UnchargedTimeTotalsFields("totals")

    @classmethod
    def matches(cls) -> "UnchargedTimeInterface":
        """Matching uncharged time entries, in time order, up to `LIMIT` or the maximum of 1000."""
        return UnchargedTimeInterface("matches")

    has_more: "UnchargedTimeSelectResultGraphQLField" = (
        UnchargedTimeSelectResultGraphQLField("hasMore")
    )
    "`true` when there were additional matches that were not returned."

    def fields(
        self,
        *subfields: Union[
            UnchargedTimeSelectResultGraphQLField,
            "UnchargedTimeInterface",
            "UnchargedTimeTotalsFields",
        ],
    ) -> "UnchargedTimeSelectResultFields":
        """Subfields should come from the UnchargedTimeSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnchargedTimeSelectResultFields":
        self._alias = alias
        return self


class UnchargedTimeTotalsFields(GraphQLField):
    """The total of each category of uncharged time."""

    @classmethod
    def gap(cls) -> "TimeSpanFields":
        return TimeSpanFields("gap")

    @classmethod
    def start_of_night(cls) -> "TimeSpanFields":
        return TimeSpanFields("startOfNight")

    @classmethod
    def end_of_night(cls) -> "TimeSpanFields":
        return TimeSpanFields("endOfNight")

    @classmethod
    def unattributed(cls) -> "TimeSpanFields":
        return TimeSpanFields("unattributed")

    def fields(
        self, *subfields: Union[UnchargedTimeTotalsGraphQLField, "TimeSpanFields"]
    ) -> "UnchargedTimeTotalsFields":
        """Subfields should come from the UnchargedTimeTotalsFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnchargedTimeTotalsFields":
        self._alias = alias
        return self


class UnfreezeTimeAccountingResultFields(GraphQLField):
    """The result of unfreezing time accounting."""

    @classmethod
    def observation(cls) -> "ObservationFields":
        """The observation whose time accounting was unfrozen, or the visit's observation."""
        return ObservationFields("observation")

    @classmethod
    def visits(cls) -> "VisitFields":
        """The visits that were moved to the current time accounting rules and
        recomputed, in visit id order.  A visit on a newer version of the rules than
        this service implements (as after a rollback) is left alone and doesn't
        appear, so this may be empty."""
        return VisitFields("visits")

    def fields(
        self,
        *subfields: Union[
            UnfreezeTimeAccountingResultGraphQLField, "ObservationFields", "VisitFields"
        ],
    ) -> "UnfreezeTimeAccountingResultFields":
        """Subfields should come from the UnfreezeTimeAccountingResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnfreezeTimeAccountingResultFields":
        self._alias = alias
        return self


class UniformTelescopeConfigGeneratorFields(GraphQLField):
    """Defines a region of the sky using two corners.  Exposures are
    then distributed across this region as evenly as possible."""

    @classmethod
    def corner_a(cls) -> "OffsetFields":
        return OffsetFields("cornerA")

    @classmethod
    def corner_b(cls) -> "OffsetFields":
        return OffsetFields("cornerB")

    def fields(
        self,
        *subfields: Union[UniformTelescopeConfigGeneratorGraphQLField, "OffsetFields"],
    ) -> "UniformTelescopeConfigGeneratorFields":
        """Subfields should come from the UniformTelescopeConfigGeneratorFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UniformTelescopeConfigGeneratorFields":
        self._alias = alias
        return self


class UnlinkUserResultFields(GraphQLField):
    result: "UnlinkUserResultGraphQLField" = UnlinkUserResultGraphQLField("result")
    "Returns true if the user was unlinked, false if no such link existed."

    def fields(
        self, *subfields: UnlinkUserResultGraphQLField
    ) -> "UnlinkUserResultFields":
        """Subfields should come from the UnlinkUserResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnlinkUserResultFields":
        self._alias = alias
        return self


class UnnormalizedSedFields(GraphQLField):
    """Un-normalized spectral energy distribution.  Exactly one of the definitions will be non-null."""

    stellar_library: "UnnormalizedSedGraphQLField" = UnnormalizedSedGraphQLField(
        "stellarLibrary"
    )
    cool_star: "UnnormalizedSedGraphQLField" = UnnormalizedSedGraphQLField("coolStar")
    galaxy: "UnnormalizedSedGraphQLField" = UnnormalizedSedGraphQLField("galaxy")
    planet: "UnnormalizedSedGraphQLField" = UnnormalizedSedGraphQLField("planet")
    quasar: "UnnormalizedSedGraphQLField" = UnnormalizedSedGraphQLField("quasar")
    hii_region: "UnnormalizedSedGraphQLField" = UnnormalizedSedGraphQLField("hiiRegion")
    planetary_nebula: "UnnormalizedSedGraphQLField" = UnnormalizedSedGraphQLField(
        "planetaryNebula"
    )
    power_law: "UnnormalizedSedGraphQLField" = UnnormalizedSedGraphQLField("powerLaw")
    black_body_temp_k: "UnnormalizedSedGraphQLField" = UnnormalizedSedGraphQLField(
        "blackBodyTempK"
    )

    @classmethod
    def flux_densities(cls) -> "FluxDensityEntryFields":
        return FluxDensityEntryFields("fluxDensities")

    flux_densities_attachment: "UnnormalizedSedGraphQLField" = (
        UnnormalizedSedGraphQLField("fluxDensitiesAttachment")
    )

    def fields(
        self, *subfields: Union[UnnormalizedSedGraphQLField, "FluxDensityEntryFields"]
    ) -> "UnnormalizedSedFields":
        """Subfields should come from the UnnormalizedSedFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UnnormalizedSedFields":
        self._alias = alias
        return self


class UpdateAsterismsResultFields(GraphQLField):
    """The result of updating the selected observations, up to `LIMIT` or the maximum
    of (1000).  If `hasMore` is true, additional observations were modified and not
    included here."""

    @classmethod
    def observations(cls) -> "ObservationFields":
        """The edited observations, up to the specified LIMIT or the default maximum of 1000."""
        return ObservationFields("observations")

    has_more: "UpdateAsterismsResultGraphQLField" = UpdateAsterismsResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self, *subfields: Union[UpdateAsterismsResultGraphQLField, "ObservationFields"]
    ) -> "UpdateAsterismsResultFields":
        """Subfields should come from the UpdateAsterismsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateAsterismsResultFields":
        self._alias = alias
        return self


class UpdateAttachmentsResultFields(GraphQLField):
    """The result of updating the selected attachments, up to `LIMIT` or the maximum of (1000).  If `hasMore` is true, additional attachments were modified and not included here."""

    @classmethod
    def attachments(cls) -> "AttachmentFields":
        """The edited attachments, up to the specified LIMIT or the default maximum of 1000."""
        return AttachmentFields("attachments")

    has_more: "UpdateAttachmentsResultGraphQLField" = (
        UpdateAttachmentsResultGraphQLField("hasMore")
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self, *subfields: Union[UpdateAttachmentsResultGraphQLField, "AttachmentFields"]
    ) -> "UpdateAttachmentsResultFields":
        """Subfields should come from the UpdateAttachmentsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateAttachmentsResultFields":
        self._alias = alias
        return self


class UpdateCallsForProposalsResultFields(GraphQLField):
    """The result of updating the selected calls for proposals, up to `LIMIT` or the
    maximum of 1000.  If `hasMore` is true, additional calls were modified and not
    included here."""

    @classmethod
    def calls_for_proposals(cls) -> "CallForProposalsFields":
        """The edited observations, up to the specified LIMIT or the default maximum of
        1000."""
        return CallForProposalsFields("callsForProposals")

    has_more: "UpdateCallsForProposalsResultGraphQLField" = (
        UpdateCallsForProposalsResultGraphQLField("hasMore")
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self,
        *subfields: Union[
            UpdateCallsForProposalsResultGraphQLField, "CallForProposalsFields"
        ],
    ) -> "UpdateCallsForProposalsResultFields":
        """Subfields should come from the UpdateCallsForProposalsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateCallsForProposalsResultFields":
        self._alias = alias
        return self


class UpdateConfigurationRequestsResultFields(GraphQLField):
    """The result of updating the selected observations, up to `LIMIT` or the maximum of (1000).  If `hasMore` is true, additional observations were modified and not included here."""

    @classmethod
    def requests(cls) -> "ConfigurationRequestFields":
        """The edited observations, up to the specified LIMIT or the default maximum of 1000."""
        return ConfigurationRequestFields("requests")

    has_more: "UpdateConfigurationRequestsResultGraphQLField" = (
        UpdateConfigurationRequestsResultGraphQLField("hasMore")
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self,
        *subfields: Union[
            UpdateConfigurationRequestsResultGraphQLField, "ConfigurationRequestFields"
        ],
    ) -> "UpdateConfigurationRequestsResultFields":
        """Subfields should come from the UpdateConfigurationRequestsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateConfigurationRequestsResultFields":
        self._alias = alias
        return self


class UpdateDatasetsResultFields(GraphQLField):
    """The result of updating the selected datasets, up to `LIMIT` or the maximum of (1000).  If `hasMore` is true, additional datasets were modified and not included here."""

    @classmethod
    def datasets(cls) -> "DatasetFields":
        """The edited datasets, up to the specified LIMIT or the default maximum of 1000."""
        return DatasetFields("datasets")

    has_more: "UpdateDatasetsResultGraphQLField" = UpdateDatasetsResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self, *subfields: Union[UpdateDatasetsResultGraphQLField, "DatasetFields"]
    ) -> "UpdateDatasetsResultFields":
        """Subfields should come from the UpdateDatasetsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateDatasetsResultFields":
        self._alias = alias
        return self


class UpdateGroupsResultFields(GraphQLField):
    @classmethod
    def groups(cls) -> "GroupFields":
        """The edited groups, up to the specified LIMIT or the default maximum of 1000."""
        return GroupFields("groups")

    has_more: "UpdateGroupsResultGraphQLField" = UpdateGroupsResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self, *subfields: Union[UpdateGroupsResultGraphQLField, "GroupFields"]
    ) -> "UpdateGroupsResultFields":
        """Subfields should come from the UpdateGroupsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateGroupsResultFields":
        self._alias = alias
        return self


class UpdateObservationsResultFields(GraphQLField):
    """The result of updating the selected observations, up to `LIMIT` or the maximum of (1000).  If `hasMore` is true, additional observations were modified and not included here."""

    @classmethod
    def observations(cls) -> "ObservationFields":
        """The edited observations, up to the specified LIMIT or the default maximum of 1000."""
        return ObservationFields("observations")

    has_more: "UpdateObservationsResultGraphQLField" = (
        UpdateObservationsResultGraphQLField("hasMore")
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self,
        *subfields: Union[UpdateObservationsResultGraphQLField, "ObservationFields"],
    ) -> "UpdateObservationsResultFields":
        """Subfields should come from the UpdateObservationsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateObservationsResultFields":
        self._alias = alias
        return self


class UpdateProgramNotesResultFields(GraphQLField):
    """The result of updating the selected notes, up to `LIMIT` or the maximum of
    (1000).  If `hasMore` is true, additional notes were modified and not included
    here."""

    @classmethod
    def program_notes(cls) -> "ProgramNoteFields":
        """The edited notes, up to the specified LIMIT or the default maximum of 1000."""
        return ProgramNoteFields("programNotes")

    has_more: "UpdateProgramNotesResultGraphQLField" = (
        UpdateProgramNotesResultGraphQLField("hasMore")
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self,
        *subfields: Union[UpdateProgramNotesResultGraphQLField, "ProgramNoteFields"],
    ) -> "UpdateProgramNotesResultFields":
        """Subfields should come from the UpdateProgramNotesResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateProgramNotesResultFields":
        self._alias = alias
        return self


class UpdateProgramUsersResultFields(GraphQLField):
    """The result of calling 'updateProgramUsers', up to 'LIMIT' or the maximum of
    1000.  If 'hasMore' is true, additional program users were modified but not
    included in the result."""

    @classmethod
    def program_users(cls) -> "ProgramUserFields":
        """The first program users that were updated (up to the LIMIT specified in the
        mutation)."""
        return ProgramUserFields("programUsers")

    has_more: "UpdateProgramUsersResultGraphQLField" = (
        UpdateProgramUsersResultGraphQLField("hasMore")
    )
    "Whether there were additional updated program users that were not returned."

    def fields(
        self,
        *subfields: Union[UpdateProgramUsersResultGraphQLField, "ProgramUserFields"],
    ) -> "UpdateProgramUsersResultFields":
        """Subfields should come from the UpdateProgramUsersResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateProgramUsersResultFields":
        self._alias = alias
        return self


class UpdateProgramsResultFields(GraphQLField):
    """The result of updating the selected programs, up to `LIMIT` or the maximum of (1000).  If `hasMore` is true, additional programs were modified and not included here."""

    @classmethod
    def programs(cls) -> "ProgramFields":
        """The edited programs, up to the specified LIMIT or the default maximum of 1000."""
        return ProgramFields("programs")

    has_more: "UpdateProgramsResultGraphQLField" = UpdateProgramsResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self, *subfields: Union[UpdateProgramsResultGraphQLField, "ProgramFields"]
    ) -> "UpdateProgramsResultFields":
        """Subfields should come from the UpdateProgramsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateProgramsResultFields":
        self._alias = alias
        return self


class UpdateProposalResultFields(GraphQLField):
    """The result of updating a proposal"""

    @classmethod
    def proposal(cls) -> "ProposalFields":
        """The updated proposal."""
        return ProposalFields("proposal")

    def fields(
        self, *subfields: Union[UpdateProposalResultGraphQLField, "ProposalFields"]
    ) -> "UpdateProposalResultFields":
        """Subfields should come from the UpdateProposalResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateProposalResultFields":
        self._alias = alias
        return self


class UpdateTargetsResultFields(GraphQLField):
    """The result of updating the selected targets, up to `LIMIT` or the maximum of (1000).  If `hasMore` is true, additional targets were modified and not included here."""

    @classmethod
    def targets(cls) -> "TargetFields":
        """The edited targets, up to the specified LIMIT or the default maximum of 1000."""
        return TargetFields("targets")

    has_more: "UpdateTargetsResultGraphQLField" = UpdateTargetsResultGraphQLField(
        "hasMore"
    )
    "`true` when there were additional edits that were not returned."

    def fields(
        self, *subfields: Union[UpdateTargetsResultGraphQLField, "TargetFields"]
    ) -> "UpdateTargetsResultFields":
        """Subfields should come from the UpdateTargetsResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UpdateTargetsResultFields":
        self._alias = alias
        return self


class UserFields(GraphQLField):
    id: "UserGraphQLField" = UserGraphQLField("id")
    type_: "UserGraphQLField" = UserGraphQLField("type")
    service_name: "UserGraphQLField" = UserGraphQLField("serviceName")
    orcid_id: "UserGraphQLField" = UserGraphQLField("orcidId")

    @classmethod
    def profile(cls) -> "UserProfileFields":
        return UserProfileFields("profile")

    def fields(
        self, *subfields: Union[UserGraphQLField, "UserProfileFields"]
    ) -> "UserFields":
        """Subfields should come from the UserFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UserFields":
        self._alias = alias
        return self


class UserInvitationFields(GraphQLField):
    """Invitation"""

    id: "UserInvitationGraphQLField" = UserInvitationGraphQLField("id")
    "Id"
    status: "UserInvitationGraphQLField" = UserInvitationGraphQLField("status")
    "Invitation status."

    @classmethod
    def issuer(cls) -> "UserFields":
        """User who issued the invitation."""
        return UserFields("issuer")

    recipient_email: "UserInvitationGraphQLField" = UserInvitationGraphQLField(
        "recipientEmail"
    )
    "Recipient email address."

    @classmethod
    def program_user(cls) -> "ProgramUserFields":
        """The ProgramUser associated with the invitation."""
        return ProgramUserFields("programUser")

    @classmethod
    def email(cls) -> "EmailFields":
        """The email sent for the invitation."""
        return EmailFields("email")

    def fields(
        self,
        *subfields: Union[
            UserInvitationGraphQLField, "EmailFields", "ProgramUserFields", "UserFields"
        ],
    ) -> "UserInvitationFields":
        """Subfields should come from the UserInvitationFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UserInvitationFields":
        self._alias = alias
        return self


class UserProfileFields(GraphQLField):
    given_name: "UserProfileGraphQLField" = UserProfileGraphQLField("givenName")
    family_name: "UserProfileGraphQLField" = UserProfileGraphQLField("familyName")
    credit_name: "UserProfileGraphQLField" = UserProfileGraphQLField("creditName")
    email: "UserProfileGraphQLField" = UserProfileGraphQLField("email")

    def fields(self, *subfields: UserProfileGraphQLField) -> "UserProfileFields":
        """Subfields should come from the UserProfileFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "UserProfileFields":
        self._alias = alias
        return self


class VisitFields(GraphQLField):
    """A visit is recorded whenever any part of an observation is attempted.  There
    is a specific static configuration for each instrument, only one of which is
    defined.  The same static configuration holds for the entire visit."""

    id: "VisitGraphQLField" = VisitGraphQLField("id")
    "Visit id."
    instrument: "VisitGraphQLField" = VisitGraphQLField("instrument")
    "Instrument in use for this visit.  This serves as a discriminator between the\nvarious specific static instrument configuration types (e.g.,\n`gmosNorth: GmosNorthStatic`.)"

    @classmethod
    def observation(cls) -> "ObservationFields":
        """Observation associated with this visit."""
        return ObservationFields("observation")

    recorded_time: "VisitGraphQLField" = VisitGraphQLField("recordedTime")
    "Time at which this visit was recorded in the database."
    created: "VisitGraphQLField" = VisitGraphQLField("created")
    "Deprecated alias for `recordedTime`."
    client_time: "VisitGraphQLField" = VisitGraphQLField("clientTime")
    "The client-suplied creation time, if one was supplied."
    effective_time: "VisitGraphQLField" = VisitGraphQLField("effectiveTime")
    "Time we associate with this visit.  This is the client-supplied creation time\nwhen one was provided (by the slew or recordVisit that opened the visit),\notherwise the time it was recorded in the database (see `recordedTime`)."
    site: "VisitGraphQLField" = VisitGraphQLField("site")
    "Site of the visit."

    @classmethod
    def interval(cls) -> "TimestampIntervalFields":
        """Time interval from the visit's first execution event to its last.  For the
        interval over which time is charged, which differs for visitor instrument
        visits, see 'timeChargeInvoice.interval'."""
        return TimestampIntervalFields("interval")

    @classmethod
    def atom_records(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "AtomRecordSelectResultFields":
        """Executed (or at least partially executed) atom records for this visit."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "PosInt", "value": offset},
            "OFFSET_AT": {"type": "PosInt", "value": offset_at},
            "OFFSET_AFTER": {"type": "PosInt", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return AtomRecordSelectResultFields("atomRecords", arguments=cleared_arguments)

    @classmethod
    def datasets(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "DatasetSelectResultFields":
        """Datasets associated with this visit."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "DatasetId", "value": offset},
            "OFFSET_AT": {"type": "DatasetId", "value": offset_at},
            "OFFSET_AFTER": {"type": "DatasetId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return DatasetSelectResultFields("datasets", arguments=cleared_arguments)

    @classmethod
    def events(
        cls,
        *,
        offset: Optional[Any] = None,
        offset_at: Optional[Any] = None,
        offset_after: Optional[Any] = None,
        limit: Optional[Any] = None,
    ) -> "ExecutionEventSelectResultFields":
        """Execution events associated with this visit."""
        arguments: dict[str, dict[str, Any]] = {
            "OFFSET": {"type": "ExecutionEventId", "value": offset},
            "OFFSET_AT": {"type": "ExecutionEventId", "value": offset_at},
            "OFFSET_AFTER": {"type": "ExecutionEventId", "value": offset_after},
            "LIMIT": {"type": "NonNegInt", "value": limit},
        }
        cleared_arguments = {
            key: value for key, value in arguments.items() if value["value"] is not None
        }
        return ExecutionEventSelectResultFields("events", arguments=cleared_arguments)

    @classmethod
    def time_charge_invoice(cls) -> "TimeChargeInvoiceFields":
        """Time accounting details for this visit."""
        return TimeChargeInvoiceFields("timeChargeInvoice")

    idempotency_key: "VisitGraphQLField" = VisitGraphQLField("idempotencyKey")
    "Idempotency key, if any.  The IdempotencyKey may be provided by clients when\nthe visit is created and is used to enable problem-free retry in the case of\nfailure."

    @classmethod
    def flamingos_2(cls) -> "Flamingos2StaticFields":
        """Flamingos 2 static instrument configuration, for Flamingos 2 visits.  See the
        `instrument` discriminator.  This will be null unless the instrument is
        `FLAMINGOS2`."""
        return Flamingos2StaticFields("flamingos2")

    @classmethod
    def gmos_north(cls) -> "GmosNorthStaticFields":
        """GmosNorth static instrument configuration, for GMOS North visits.  See the
        `instrument` discriminator.  This will be null unless the instrument is
        `GMOS_NORTH`."""
        return GmosNorthStaticFields("gmosNorth")

    @classmethod
    def gmos_south(cls) -> "GmosSouthStaticFields":
        """GmosSouth static instrument configuration, for GMOS South visits.  See the
        `instrument` discriminator.  This will be null unless the instrument is
        `GMOS_SOUTH`."""
        return GmosSouthStaticFields("gmosSouth")

    @classmethod
    def igrins_2(cls) -> "Igrins2StaticFields":
        """IGRINS-2 static instrument configuration, for IGRINS-2 visits.  See the
        `instrument` discriminator.  This will be null unless the instrument is
        `IGRINS2`."""
        return Igrins2StaticFields("igrins2")

    @classmethod
    def gnirs(cls) -> "GnirsStaticFields":
        """GNIRS static instrument configuration, for GNIRS visits.  See the
        `instrument` discriminator.  This will be null unless the instrument is
        `GNIRS`."""
        return GnirsStaticFields("gnirs")

    @classmethod
    def scorpio(cls) -> "ScorpioStaticFields":
        """SCORPIO static instrument configuration, for SCORPIO visits.  See the
        `instrument` discriminator.  This will be null unless the instrument is
        `SCORPIO`."""
        return ScorpioStaticFields("scorpio")

    def fields(
        self,
        *subfields: Union[
            VisitGraphQLField,
            "AtomRecordSelectResultFields",
            "DatasetSelectResultFields",
            "ExecutionEventSelectResultFields",
            "Flamingos2StaticFields",
            "GmosNorthStaticFields",
            "GmosSouthStaticFields",
            "GnirsStaticFields",
            "Igrins2StaticFields",
            "ObservationFields",
            "ScorpioStaticFields",
            "TimeChargeInvoiceFields",
            "TimestampIntervalFields",
        ],
    ) -> "VisitFields":
        """Subfields should come from the VisitFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "VisitFields":
        self._alias = alias
        return self


class VisitSelectResultFields(GraphQLField):
    """Matching visit results, limited to a maximum of 1000 entries."""

    @classmethod
    def matches(cls) -> "VisitFields":
        """Matching visits up to the return size limit of 1000."""
        return VisitFields("matches")

    has_more: "VisitSelectResultGraphQLField" = VisitSelectResultGraphQLField("hasMore")
    "`true` when there were additional matches that were not returned."

    def fields(
        self, *subfields: Union[VisitSelectResultGraphQLField, "VisitFields"]
    ) -> "VisitSelectResultFields":
        """Subfields should come from the VisitSelectResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "VisitSelectResultFields":
        self._alias = alias
        return self


class VisitorFields(GraphQLField):
    mode: "VisitorGraphQLField" = VisitorGraphQLField("mode")

    @classmethod
    def central_wavelength(cls) -> "WavelengthFields":
        return WavelengthFields("centralWavelength")

    @classmethod
    def ags_diameter(cls) -> "AngleFields":
        """AGS field of view, understood as the diameter of a circular area."""
        return AngleFields("agsDiameter")

    @classmethod
    def science_fov_diameter(cls) -> "AngleFields":
        """Science field of view, understood as the diameter of a circular area."""
        return AngleFields("scienceFovDiameter")

    name: "VisitorGraphQLField" = VisitorGraphQLField("name")
    "Optional descriptive name for this visitor mode selection."

    @classmethod
    def total_request_time(cls) -> "TimeSpanFields":
        """Optional total requested observing time."""
        return TimeSpanFields("totalRequestTime")

    def fields(
        self,
        *subfields: Union[
            VisitorGraphQLField, "AngleFields", "TimeSpanFields", "WavelengthFields"
        ],
    ) -> "VisitorFields":
        """Subfields should come from the VisitorFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "VisitorFields":
        self._alias = alias
        return self


class WaiveGroupConstraintResultFields(GraphQLField):
    @classmethod
    def waiver(cls) -> "GroupConstraintWaiverFields":
        """The new waiver."""
        return GroupConstraintWaiverFields("waiver")

    def fields(
        self,
        *subfields: Union[
            WaiveGroupConstraintResultGraphQLField, "GroupConstraintWaiverFields"
        ],
    ) -> "WaiveGroupConstraintResultFields":
        """Subfields should come from the WaiveGroupConstraintResultFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "WaiveGroupConstraintResultFields":
        self._alias = alias
        return self


class WavelengthFields(GraphQLField):
    picometers: "WavelengthGraphQLField" = WavelengthGraphQLField("picometers")
    "Wavelength in pm"
    angstroms: "WavelengthGraphQLField" = WavelengthGraphQLField("angstroms")
    "Wavelength in Å"
    nanometers: "WavelengthGraphQLField" = WavelengthGraphQLField("nanometers")
    "Wavelength in nm"
    micrometers: "WavelengthGraphQLField" = WavelengthGraphQLField("micrometers")
    "Wavelength in µm"

    def fields(self, *subfields: WavelengthGraphQLField) -> "WavelengthFields":
        """Subfields should come from the WavelengthFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "WavelengthFields":
        self._alias = alias
        return self


class WavelengthDitherFields(GraphQLField):
    """A WavelengthDither is expressed in the same units as Wavelength but
    constrained to positive values.  It expresses an "offset" to a given
    Wavelength."""

    picometers: "WavelengthDitherGraphQLField" = WavelengthDitherGraphQLField(
        "picometers"
    )
    "Wavelength dither in pm"
    angstroms: "WavelengthDitherGraphQLField" = WavelengthDitherGraphQLField(
        "angstroms"
    )
    "Wavelength dither in Å"
    nanometers: "WavelengthDitherGraphQLField" = WavelengthDitherGraphQLField(
        "nanometers"
    )
    "Wavelength dither in nm"
    micrometers: "WavelengthDitherGraphQLField" = WavelengthDitherGraphQLField(
        "micrometers"
    )
    "Wavelength dither in µm"

    def fields(
        self, *subfields: WavelengthDitherGraphQLField
    ) -> "WavelengthDitherFields":
        """Subfields should come from the WavelengthDitherFields class"""
        self._subfields.extend(subfields)
        return self

    def alias(self, alias: str) -> "WavelengthDitherFields":
        self._alias = alias
        return self
