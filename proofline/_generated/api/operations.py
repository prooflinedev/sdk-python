"""Typed methods generated from the public operations without custom adapters."""

from typing import Literal, cast
from uuid import UUID

from ... import _transport
from ..client import AuthenticatedClient
from ..models.active_security_policy import ActiveSecurityPolicy
from ..models.add_gate_requirement import AddGateRequirement
from ..models.agent_identities import AgentIdentities
from ..models.agent_vendor_connection_page import AgentVendorConnectionPage
from ..models.alarm_watch_request import AlarmWatchRequest
from ..models.alarm_watch_scope import AlarmWatchScope
from ..models.alarm_watch_view import AlarmWatchView
from ..models.approved_verification_type_0 import ApprovedVerificationType0
from ..models.approved_verification_type_1 import ApprovedVerificationType1
from ..models.approved_verification_type_2 import ApprovedVerificationType2
from ..models.archive_cluster import ArchiveCluster
from ..models.audit_cadence_config import AuditCadenceConfig
from ..models.audit_cadence_create import AuditCadenceCreate
from ..models.audit_cadence_deleted import AuditCadenceDeleted
from ..models.audit_cadence_mutation_view import AuditCadenceMutationView
from ..models.automatic_fix_rule_page import AutomaticFixRulePage
from ..models.aws_connection_rename import AwsConnectionRename
from ..models.aws_connection_rename_receipt import AwsConnectionRenameReceipt
from ..models.azure_monitor_intake_page import AzureMonitorIntakePage
from ..models.clerk_enterprise_connection_view import ClerkEnterpriseConnectionView
from ..models.cloud_monitoring_intake_page import CloudMonitoringIntakePage
from ..models.cluster_revision_ref import ClusterRevisionRef
from ..models.commit_deploy_verifications import CommitDeployVerifications
from ..models.configuration import Configuration
from ..models.configuration_apply_receipt import ConfigurationApplyReceipt
from ..models.configuration_approval import ConfigurationApproval
from ..models.configuration_change_proposal import ConfigurationChangeProposal
from ..models.configuration_operation_description import ConfigurationOperationDescription
from ..models.configuration_operation_list import ConfigurationOperationList
from ..models.configuration_patch import ConfigurationPatch
from ..models.configuration_plan import ConfigurationPlan
from ..models.configuration_plan_request import ConfigurationPlanRequest
from ..models.configuration_replacement import ConfigurationReplacement
from ..models.configuration_schema import ConfigurationSchema
from ..models.confirm_request import ConfirmRequest
from ..models.confirm_response import ConfirmResponse
from ..models.create_clerk_enterprise_connection import CreateClerkEnterpriseConnection
from ..models.create_cluster import CreateCluster
from ..models.create_review_rule import CreateReviewRule
from ..models.created_scim_token import CreatedScimToken
from ..models.custom_organization_role_page import CustomOrganizationRolePage
from ..models.customer_mcp_server_page import CustomerMcpServerPage
from ..models.delete_review_rule import DeleteReviewRule
from ..models.deleted_personal_subscription import DeletedPersonalSubscription
from ..models.deleted_scan_ticket_destination import DeletedScanTicketDestination
from ..models.deploy_signals_request import DeploySignalsRequest
from ..models.deploy_signals_response import DeploySignalsResponse
from ..models.describe_configuration_operation_map_of_string import (
    DescribeConfigurationOperationMapOfString,
)
from ..models.disconnect_connection_request_type_0 import DisconnectConnectionRequestType0
from ..models.disconnect_connection_request_type_1 import DisconnectConnectionRequestType1
from ..models.disconnect_connection_request_type_2 import DisconnectConnectionRequestType2
from ..models.disconnect_connection_request_type_3 import DisconnectConnectionRequestType3
from ..models.disconnect_connection_request_type_4 import DisconnectConnectionRequestType4
from ..models.disconnect_receipt_type_0 import DisconnectReceiptType0
from ..models.dismissed_schedule_confirmation import DismissedScheduleConfirmation
from ..models.effective_configuration import EffectiveConfiguration
from ..models.end_gate_requirement_exception import EndGateRequirementException
from ..models.enterprise_configuration import EnterpriseConfiguration
from ..models.enterprise_configuration_approval import EnterpriseConfigurationApproval
from ..models.enterprise_configuration_plan import EnterpriseConfigurationPlan
from ..models.enterprise_configuration_plan_request import EnterpriseConfigurationPlanRequest
from ..models.enterprise_organization_page import EnterpriseOrganizationPage
from ..models.enterprise_rule import EnterpriseRule
from ..models.enterprise_rule_page import EnterpriseRulePage
from ..models.environment_list_response import EnvironmentListResponse
from ..models.environment_sync_status_response import EnvironmentSyncStatusResponse
from ..models.existing_problem_channel_update import ExistingProblemChannelUpdate
from ..models.existing_problem_channel_view import ExistingProblemChannelView
from ..models.fix_rule import FixRule
from ..models.fix_rule_update import FixRuleUpdate
from ..models.found_reviews import FoundReviews
from ..models.gate_requirement_entry import GateRequirementEntry
from ..models.gate_requirement_exception import GateRequirementException
from ..models.gate_requirement_kind import GateRequirementKind
from ..models.gate_requirement_policy import GateRequirementPolicy
from ..models.grant_gate_requirement_exception import GrantGateRequirementException
from ..models.history_context_update import HistoryContextUpdate
from ..models.history_context_view import HistoryContextView
from ..models.inherited_rule_page import InheritedRulePage
from ..models.investigations_channel_update import InvestigationsChannelUpdate
from ..models.investigations_channel_view import InvestigationsChannelView
from ..models.issue_sso_domain_challenge import IssueSsoDomainChallenge
from ..models.latent_risk_schedule_deleted import LatentRiskScheduleDeleted
from ..models.learning_decision_handoff import LearningDecisionHandoff
from ..models.learning_decision_request import LearningDecisionRequest
from ..models.learning_page import LearningPage
from ..models.learning_review_md_move import LearningReviewMdMove
from ..models.memory_file_view import MemoryFileView
from ..models.memory_tree import MemoryTree
from ..models.new_ticket_destination import NewTicketDestination
from ..models.notification_default_patch import NotificationDefaultPatch
from ..models.notification_defaults import NotificationDefaults
from ..models.notification_email_domain_page import NotificationEmailDomainPage
from ..models.notification_google_consent import NotificationGoogleConsent
from ..models.notification_google_link_availability import NotificationGoogleLinkAvailability
from ..models.notification_google_status import NotificationGoogleStatus
from ..models.organization_api_key_page import OrganizationApiKeyPage
from ..models.organization_billing import OrganizationBilling
from ..models.organization_connections import OrganizationConnections
from ..models.organization_member_page import OrganizationMemberPage
from ..models.organization_rule import OrganizationRule
from ..models.organization_rule_page import OrganizationRulePage
from ..models.organization_setup_status import OrganizationSetupStatus
from ..models.organization_sso_status import OrganizationSsoStatus
from ..models.organization_summary import OrganizationSummary
from ..models.personal_notification_email_patch import PersonalNotificationEmailPatch
from ..models.personal_notification_patch_type_0 import PersonalNotificationPatchType0
from ..models.personal_notification_revision import PersonalNotificationRevision
from ..models.personal_notification_settings import PersonalNotificationSettings
from ..models.personal_notifications import PersonalNotifications
from ..models.personal_notifications_update import PersonalNotificationsUpdate
from ..models.personal_service_notices import PersonalServiceNotices
from ..models.personal_service_notices_update import PersonalServiceNoticesUpdate
from ..models.personal_subscription import PersonalSubscription
from ..models.personal_subscription_page import PersonalSubscriptionPage
from ..models.personal_subscription_update import PersonalSubscriptionUpdate
from ..models.postgres_catalog_binding_disabled import PostgresCatalogBindingDisabled
from ..models.postgres_catalog_binding_page import PostgresCatalogBindingPage
from ..models.postgres_catalog_binding_request import PostgresCatalogBindingRequest
from ..models.postgres_catalog_binding_settings import PostgresCatalogBindingSettings
from ..models.premerge_check import PremergeCheck
from ..models.propose_change import ProposeChange
from ..models.recheck_list import RecheckList
from ..models.recheck_request import RecheckRequest
from ..models.recheck_result import RecheckResult
from ..models.remove_request import RemoveRequest
from ..models.repository_address import RepositoryAddress
from ..models.repository_cluster_page import RepositoryClusterPage
from ..models.repository_configuration_overrides import RepositoryConfigurationOverrides
from ..models.repository_file_validation import RepositoryFileValidation
from ..models.repository_list_page import RepositoryListPage
from ..models.repository_scan_ticket_authorization import RepositoryScanTicketAuthorization
from ..models.resource_kind import ResourceKind
from ..models.resource_removed import ResourceRemoved
from ..models.review_candidates import ReviewCandidates
from ..models.review_focus import ReviewFocus
from ..models.review_preference_decision_request import ReviewPreferenceDecisionRequest
from ..models.review_preference_decision_response import ReviewPreferenceDecisionResponse
from ..models.review_rule_deleted import ReviewRuleDeleted
from ..models.review_rules_applied import ReviewRulesApplied
from ..models.revisioned_postgres_catalog_binding import RevisionedPostgresCatalogBinding
from ..models.revoked_automatic_fix_rule import RevokedAutomaticFixRule
from ..models.revoked_scan_ticket_authorization import RevokedScanTicketAuthorization
from ..models.rule_definition_view import RuleDefinitionView
from ..models.run_now_request import RunNowRequest
from ..models.run_now_response import RunNowResponse
from ..models.scan_request_body import ScanRequestBody
from ..models.scan_response import ScanResponse
from ..models.scan_schedule_deleted import ScanScheduleDeleted
from ..models.scan_ticket_destination_page import ScanTicketDestinationPage
from ..models.scim_token_page import ScimTokenPage
from ..models.scim_token_revoked import ScimTokenRevoked
from ..models.scorecard_preferences import ScorecardPreferences
from ..models.scorecard_preferences_update_type_1 import ScorecardPreferencesUpdateType1
from ..models.scorecard_preferences_update_type_2 import ScorecardPreferencesUpdateType2
from ..models.secret_value import SecretValue
from ..models.service_account_inventory_page import ServiceAccountInventoryPage
from ..models.set_gate_requirement_policy import SetGateRequirementPolicy
from ..models.source_provider import SourceProvider
from ..models.spend_limit_update import SpendLimitUpdate
from ..models.spend_limits_view import SpendLimitsView
from ..models.sso_connection_update import SsoConnectionUpdate
from ..models.sso_connection_view import SsoConnectionView
from ..models.sso_domain_challenge import SsoDomainChallenge
from ..models.sso_enforcement_disabled import SsoEnforcementDisabled
from ..models.sso_enforcement_update import SsoEnforcementUpdate
from ..models.stored_secret import StoredSecret
from ..models.ticket_destination import TicketDestination
from ..models.ticket_destination_settings import TicketDestinationSettings
from ..models.update_cluster import UpdateCluster
from ..models.update_premerge_check import UpdatePremergeCheck
from ..models.update_review_rule import UpdateReviewRule
from ..models.validate_repository_configuration import ValidateRepositoryConfiguration
from ..models.verify_connection_request import VerifyConnectionRequest
from ..types import UNSET, Unset
from .default import (
    add_delivery_target_gate_requirement as operation_add_delivery_target_gate_requirement,
)
from .default import archive_repository_cluster as operation_archive_repository_cluster
from .default import clear_alarm_watch as operation_clear_alarm_watch
from .default import clear_existing_problem_channel as operation_clear_existing_problem_channel
from .default import clear_investigations_channel as operation_clear_investigations_channel
from .default import configure_organization_sso as operation_configure_organization_sso
from .default import confirm_discovery as operation_confirm_discovery
from .default import create_audit_cadence as operation_create_audit_cadence
from .default import (
    create_organization_enterprise_sso_connection as operation_create_organization_enterprise_sso_connection,
)
from .default import create_postgres_catalog_binding as operation_create_postgres_catalog_binding
from .default import create_repository_cluster as operation_create_repository_cluster
from .default import create_review_rule as operation_create_review_rule
from .default import create_scan_ticket_destination as operation_create_scan_ticket_destination
from .default import create_scim_token as operation_create_scim_token
from .default import (
    decide_repository_review_preference as operation_decide_repository_review_preference,
)
from .default import delete_audit_cadence as operation_delete_audit_cadence
from .default import delete_latent_risk_schedule as operation_delete_latent_risk_schedule
from .default import (
    delete_my_notification_google_link as operation_delete_my_notification_google_link,
)
from .default import delete_my_subscription as operation_delete_my_subscription
from .default import delete_review_rule as operation_delete_review_rule
from .default import delete_scan_schedule as operation_delete_scan_schedule
from .default import delete_scan_ticket_destination as operation_delete_scan_ticket_destination
from .default import describe_configuration_operation as operation_describe_configuration_operation
from .default import (
    disable_organization_sso_enforcement as operation_disable_organization_sso_enforcement,
)
from .default import disable_postgres_catalog_binding as operation_disable_postgres_catalog_binding
from .default import disconnect_connection as operation_disconnect_connection
from .default import (
    dismiss_scheduled_review_confirmation as operation_dismiss_scheduled_review_confirmation,
)
from .default import (
    enable_organization_sso_enforcement as operation_enable_organization_sso_enforcement,
)
from .default import (
    end_delivery_target_gate_requirement_exception as operation_end_delivery_target_gate_requirement_exception,
)
from .default import find_repository_reviews as operation_find_repository_reviews
from .default import (
    get_active_security_policy_revision as operation_get_active_security_policy_revision,
)
from .default import get_commit_deploy_verifications as operation_get_commit_deploy_verifications
from .default import get_config as operation_get_config
from .default import get_configuration_approval as operation_get_configuration_approval
from .default import get_configuration_schema as operation_get_configuration_schema
from .default import get_effective_configuration as operation_get_effective_configuration
from .default import (
    get_enterprise_configuration_schema as operation_get_enterprise_configuration_schema,
)
from .default import get_environment_sync_status as operation_get_environment_sync_status
from .default import get_learning_review_md_move as operation_get_learning_review_md_move
from .default import get_notification_defaults as operation_get_notification_defaults
from .default import get_notification_google_link as operation_get_notification_google_link
from .default import get_organization as operation_get_organization
from .default import get_organization_billing as operation_get_organization_billing
from .default import get_organization_memory_file as operation_get_organization_memory_file
from .default import get_organization_sso_status as operation_get_organization_sso_status
from .default import get_personal_notifications as operation_get_personal_notifications
from .default import (
    get_personal_organization_notifications as operation_get_personal_organization_notifications,
)
from .default import get_personal_service_notices as operation_get_personal_service_notices
from .default import get_repo_config as operation_get_repo_config
from .default import get_repo_config_by_name as operation_get_repo_config_by_name
from .default import get_review_rules_applied as operation_get_review_rules_applied
from .default import get_scan_ticket_authorization as operation_get_scan_ticket_authorization
from .default import (
    grant_delivery_target_gate_requirement_exception as operation_grant_delivery_target_gate_requirement_exception,
)
from .default import issue_sso_domain_challenge as operation_issue_sso_domain_challenge
from .default import list_agent_identities as operation_list_agent_identities
from .default import list_agent_vendor_connections as operation_list_agent_vendor_connections
from .default import list_automatic_fix_rules as operation_list_automatic_fix_rules
from .default import list_azure_monitor_intakes as operation_list_azure_monitor_intakes
from .default import list_cloud_monitoring_intakes as operation_list_cloud_monitoring_intakes
from .default import list_configuration_operations as operation_list_configuration_operations
from .default import list_customer_mcp_servers as operation_list_customer_mcp_servers
from .default import list_enterprise_organizations as operation_list_enterprise_organizations
from .default import list_enterprise_rules as operation_list_enterprise_rules
from .default import list_environments as operation_list_environments
from .default import list_inherited_enterprise_rules as operation_list_inherited_enterprise_rules
from .default import list_learnings as operation_list_learnings
from .default import list_my_subscriptions as operation_list_my_subscriptions
from .default import list_notification_email_domains as operation_list_notification_email_domains
from .default import list_organization_api_keys as operation_list_organization_api_keys
from .default import (
    list_organization_configuration_repositories as operation_list_organization_configuration_repositories,
)
from .default import list_organization_connections as operation_list_organization_connections
from .default import list_organization_members as operation_list_organization_members
from .default import list_organization_memory as operation_list_organization_memory
from .default import list_organization_roles as operation_list_organization_roles
from .default import list_organization_rules as operation_list_organization_rules
from .default import list_postgres_catalog_bindings as operation_list_postgres_catalog_bindings
from .default import list_rechecks as operation_list_rechecks
from .default import list_repository_clusters as operation_list_repository_clusters
from .default import (
    list_repository_configuration_overrides as operation_list_repository_configuration_overrides,
)
from .default import list_review_candidates as operation_list_review_candidates
from .default import list_scan_ticket_destinations as operation_list_scan_ticket_destinations
from .default import list_scim_tokens as operation_list_scim_tokens
from .default import list_service_accounts as operation_list_service_accounts
from .default import patch_config as operation_patch_config
from .default import patch_notification_defaults as operation_patch_notification_defaults
from .default import patch_repo_config as operation_patch_repo_config
from .default import plan_configuration as operation_plan_configuration
from .default import plan_enterprise_configuration as operation_plan_enterprise_configuration
from .default import plan_organization_configuration as operation_plan_organization_configuration
from .default import plan_repository_configuration as operation_plan_repository_configuration
from .default import propose_configuration_change as operation_propose_configuration_change
from .default import put_my_subscription as operation_put_my_subscription
from .default import put_organization_premerge_check as operation_put_organization_premerge_check
from .default import put_organization_secret as operation_put_organization_secret
from .default import put_repository_premerge_check as operation_put_repository_premerge_check
from .default import read_enterprise_approval as operation_read_enterprise_approval
from .default import read_enterprise_config as operation_read_enterprise_config
from .default import read_enterprise_rule as operation_read_enterprise_rule
from .default import read_organization_rule as operation_read_organization_rule
from .default import read_organization_status as operation_read_organization_status
from .default import remove_organization_resource as operation_remove_organization_resource
from .default import rename_aws_connection as operation_rename_aws_connection
from .default import replace_alarm_watch as operation_replace_alarm_watch
from .default import replace_config as operation_replace_config
from .default import (
    replace_deploy_verification_signals as operation_replace_deploy_verification_signals,
)
from .default import replace_repo_config as operation_replace_repo_config
from .default import (
    request_learning_decision_handoff as operation_request_learning_decision_handoff,
)
from .default import request_pull_review as operation_request_pull_review
from .default import request_recheck as operation_request_recheck
from .default import request_scan as operation_request_scan
from .default import resolve_source_repository as operation_resolve_source_repository
from .default import revoke_automatic_fix_rule as operation_revoke_automatic_fix_rule
from .default import revoke_scan_ticket_authorization as operation_revoke_scan_ticket_authorization
from .default import revoke_scim_token as operation_revoke_scim_token
from .default import (
    set_delivery_target_gate_requirement_policy as operation_set_delivery_target_gate_requirement_policy,
)
from .default import set_existing_problem_channel as operation_set_existing_problem_channel
from .default import set_investigations_channel as operation_set_investigations_channel
from .default import set_organization_secret as operation_set_organization_secret
from .default import (
    start_my_notification_google_link as operation_start_my_notification_google_link,
)
from .default import update_audit_cadence as operation_update_audit_cadence
from .default import update_automatic_fix_rule as operation_update_automatic_fix_rule
from .default import update_environment_review_focus as operation_update_environment_review_focus
from .default import update_personal_notifications as operation_update_personal_notifications
from .default import (
    update_personal_organization_notifications as operation_update_personal_organization_notifications,
)
from .default import update_personal_service_notices as operation_update_personal_service_notices
from .default import update_postgres_catalog_binding as operation_update_postgres_catalog_binding
from .default import update_repository_cluster as operation_update_repository_cluster
from .default import (
    update_repository_history_context as operation_update_repository_history_context,
)
from .default import (
    update_repository_scorecard_preferences as operation_update_repository_scorecard_preferences,
)
from .default import update_review_rule as operation_update_review_rule
from .default import update_scan_ticket_destination as operation_update_scan_ticket_destination
from .default import update_spend_limit as operation_update_spend_limit
from .default import validate_named_repo_config as operation_validate_named_repo_config
from .default import validate_repo_config as operation_validate_repo_config
from .default import verify_connection as operation_verify_connection
from .default import (
    withdraw_delivery_target_gate_requirement as operation_withdraw_delivery_target_gate_requirement,
)


class Operations:
    _api: AuthenticatedClient

    def add_delivery_target_gate_requirement(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        *,
        body: AddGateRequirement,
    ) -> GateRequirementEntry:
        with _transport.operation_errors():
            response = operation_add_delivery_target_gate_requirement.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                target_id=target_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementEntry, response.parsed)

    def archive_repository_cluster(
        self,
        org_id: UUID,
        cluster_id: UUID,
        *,
        body: ArchiveCluster,
    ) -> ClusterRevisionRef:
        with _transport.operation_errors():
            response = operation_archive_repository_cluster.sync_detailed(
                client=self._api,
                org_id=org_id,
                cluster_id=cluster_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ClusterRevisionRef, response.parsed)

    def clear_alarm_watch(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: AlarmWatchScope,
    ) -> AlarmWatchView:
        with _transport.operation_errors():
            response = operation_clear_alarm_watch.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AlarmWatchView, response.parsed)

    def clear_existing_problem_channel(
        self,
        org_id: UUID,
    ) -> ExistingProblemChannelView:
        with _transport.operation_errors():
            response = operation_clear_existing_problem_channel.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ExistingProblemChannelView, response.parsed)

    def clear_investigations_channel(
        self,
        org_id: UUID,
        env_id: UUID,
    ) -> InvestigationsChannelView:
        with _transport.operation_errors():
            response = operation_clear_investigations_channel.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(InvestigationsChannelView, response.parsed)

    def configure_organization_sso(
        self,
        org_id: UUID,
        *,
        body: SsoConnectionUpdate,
    ) -> SsoConnectionView:
        with _transport.operation_errors():
            response = operation_configure_organization_sso.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SsoConnectionView, response.parsed)

    def confirm_discovery(
        self,
        org_id: UUID,
        *,
        body: ConfirmRequest,
    ) -> ConfirmResponse:
        with _transport.operation_errors():
            response = operation_confirm_discovery.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfirmResponse, response.parsed)

    def create_audit_cadence(
        self,
        org_id: UUID,
        *,
        body: AuditCadenceCreate,
    ) -> AuditCadenceMutationView:
        with _transport.operation_errors():
            response = operation_create_audit_cadence.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(AuditCadenceMutationView, response.parsed)

    def create_organization_enterprise_sso_connection(
        self,
        org_id: UUID,
        *,
        body: CreateClerkEnterpriseConnection,
    ) -> ClerkEnterpriseConnectionView:
        with _transport.operation_errors():
            response = operation_create_organization_enterprise_sso_connection.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ClerkEnterpriseConnectionView, response.parsed)

    def create_postgres_catalog_binding(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: PostgresCatalogBindingRequest,
        idempotency_key: UUID,
    ) -> RevisionedPostgresCatalogBinding:
        with _transport.operation_errors():
            response = operation_create_postgres_catalog_binding.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(RevisionedPostgresCatalogBinding, response.parsed)

    def create_repository_cluster(
        self,
        org_id: UUID,
        *,
        body: CreateCluster,
    ) -> ClusterRevisionRef:
        with _transport.operation_errors():
            response = operation_create_repository_cluster.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(ClusterRevisionRef, response.parsed)

    def create_review_rule(
        self,
        org_id: UUID,
        *,
        body: CreateReviewRule,
    ) -> RuleDefinitionView:
        with _transport.operation_errors():
            response = operation_create_review_rule.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(RuleDefinitionView, response.parsed)

    def create_scan_ticket_destination(
        self,
        org_id: UUID,
        *,
        body: NewTicketDestination,
    ) -> TicketDestination:
        with _transport.operation_errors():
            response = operation_create_scan_ticket_destination.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(TicketDestination, response.parsed)

    def create_scim_token(
        self,
        org_id: UUID,
    ) -> CreatedScimToken:
        with _transport.operation_errors():
            response = operation_create_scim_token.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CreatedScimToken, response.parsed)

    def decide_repository_review_preference(
        self,
        org_id: UUID,
        repo_id: UUID,
        proposal_id: UUID,
        *,
        body: ReviewPreferenceDecisionRequest,
    ) -> ReviewPreferenceDecisionResponse:
        with _transport.operation_errors():
            response = operation_decide_repository_review_preference.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                proposal_id=proposal_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewPreferenceDecisionResponse, response.parsed)

    def delete_audit_cadence(
        self,
        org_id: UUID,
        cadence_id: UUID,
    ) -> AuditCadenceDeleted:
        with _transport.operation_errors():
            response = operation_delete_audit_cadence.sync_detailed(
                client=self._api,
                org_id=org_id,
                cadence_id=cadence_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AuditCadenceDeleted, response.parsed)

    def delete_latent_risk_schedule(
        self,
        org_id: UUID,
        schedule_id: UUID,
    ) -> LatentRiskScheduleDeleted:
        with _transport.operation_errors():
            response = operation_delete_latent_risk_schedule.sync_detailed(
                client=self._api,
                org_id=org_id,
                schedule_id=schedule_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(LatentRiskScheduleDeleted, response.parsed)

    def delete_my_notification_google_link(
        self,
        org_id: UUID,
    ) -> NotificationGoogleStatus:
        with _transport.operation_errors():
            response = operation_delete_my_notification_google_link.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(NotificationGoogleStatus, response.parsed)

    def delete_my_subscription(
        self,
        org_id: UUID,
        subject: str,
        *,
        if_match: str,
    ) -> DeletedPersonalSubscription:
        with _transport.operation_errors():
            response = operation_delete_my_subscription.sync_detailed(
                client=self._api,
                org_id=org_id,
                subject=subject,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DeletedPersonalSubscription, response.parsed)

    def delete_review_rule(
        self,
        org_id: UUID,
        rule_id: UUID,
        *,
        body: DeleteReviewRule,
    ) -> ReviewRuleDeleted:
        with _transport.operation_errors():
            response = operation_delete_review_rule.sync_detailed(
                client=self._api,
                org_id=org_id,
                rule_id=rule_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewRuleDeleted, response.parsed)

    def delete_scan_schedule(
        self,
        org_id: UUID,
        schedule_id: UUID,
    ) -> ScanScheduleDeleted:
        with _transport.operation_errors():
            response = operation_delete_scan_schedule.sync_detailed(
                client=self._api,
                org_id=org_id,
                schedule_id=schedule_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScanScheduleDeleted, response.parsed)

    def delete_scan_ticket_destination(
        self,
        org_id: UUID,
        destination_id: UUID,
    ) -> DeletedScanTicketDestination:
        with _transport.operation_errors():
            response = operation_delete_scan_ticket_destination.sync_detailed(
                client=self._api,
                org_id=org_id,
                destination_id=destination_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DeletedScanTicketDestination, response.parsed)

    def describe_configuration_operation(
        self,
        org_id: UUID,
        operation: str,
        *,
        parameters: DescribeConfigurationOperationMapOfString | Unset = UNSET,
    ) -> ConfigurationOperationDescription:
        with _transport.operation_errors():
            response = operation_describe_configuration_operation.sync_detailed(
                client=self._api,
                org_id=org_id,
                operation=operation,
                parameters=parameters,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationOperationDescription, response.parsed)

    def disable_organization_sso_enforcement(
        self,
        org_id: UUID,
    ) -> SsoEnforcementDisabled:
        with _transport.operation_errors():
            response = operation_disable_organization_sso_enforcement.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SsoEnforcementDisabled, response.parsed)

    def disable_postgres_catalog_binding(
        self,
        org_id: UUID,
        env_id: UUID,
        binding_id: UUID,
        *,
        if_match: str,
    ) -> PostgresCatalogBindingDisabled:
        with _transport.operation_errors():
            response = operation_disable_postgres_catalog_binding.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                binding_id=binding_id,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PostgresCatalogBindingDisabled, response.parsed)

    def disconnect_connection(
        self,
        org_id: UUID,
        connection_id: UUID,
        *,
        body: DisconnectConnectionRequestType0
        | DisconnectConnectionRequestType1
        | DisconnectConnectionRequestType2
        | DisconnectConnectionRequestType3
        | DisconnectConnectionRequestType4,
        idempotency_key: UUID,
    ) -> DisconnectReceiptType0:
        with _transport.operation_errors():
            response = operation_disconnect_connection.sync_detailed(
                client=self._api,
                org_id=org_id,
                connection_id=connection_id,
                body=body,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DisconnectReceiptType0, response.parsed)

    def dismiss_scheduled_review_confirmation(
        self,
        org_id: UUID,
        id: UUID,
    ) -> DismissedScheduleConfirmation:
        with _transport.operation_errors():
            response = operation_dismiss_scheduled_review_confirmation.sync_detailed(
                client=self._api,
                org_id=org_id,
                id=id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DismissedScheduleConfirmation, response.parsed)

    def enable_organization_sso_enforcement(
        self,
        org_id: UUID,
        *,
        body: SsoEnforcementUpdate,
    ) -> SsoConnectionView:
        with _transport.operation_errors():
            response = operation_enable_organization_sso_enforcement.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SsoConnectionView, response.parsed)

    def end_delivery_target_gate_requirement_exception(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        entry_id: UUID,
        exception_id: UUID,
        *,
        body: EndGateRequirementException,
    ) -> GateRequirementException:
        with _transport.operation_errors():
            response = operation_end_delivery_target_gate_requirement_exception.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                target_id=target_id,
                entry_id=entry_id,
                exception_id=exception_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementException, response.parsed)

    def find_repository_reviews(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        head_sha: None | str | Unset = UNSET,
        pull_request_number: int | None | Unset = UNSET,
    ) -> FoundReviews:
        with _transport.operation_errors():
            response = operation_find_repository_reviews.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                head_sha=head_sha,
                pull_request_number=pull_request_number,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(FoundReviews, response.parsed)

    def get_active_security_policy_revision(
        self,
        org_id: UUID,
    ) -> ActiveSecurityPolicy:
        with _transport.operation_errors():
            response = operation_get_active_security_policy_revision.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ActiveSecurityPolicy, response.parsed)

    def get_commit_deploy_verifications(
        self,
        org_id: UUID,
        repo_id: UUID,
        commit_sha: str,
    ) -> CommitDeployVerifications:
        with _transport.operation_errors():
            response = operation_get_commit_deploy_verifications.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                commit_sha=commit_sha,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CommitDeployVerifications, response.parsed)

    def get_config(
        self,
        org_id: UUID,
        *,
        explain: bool | Unset = False,
    ) -> Configuration:
        with _transport.operation_errors():
            response = operation_get_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(Configuration, response.parsed)

    def get_config_with_revision(
        self,
        org_id: UUID,
        *,
        explain: bool | Unset = False,
    ) -> _transport.RevisionResponse[Configuration]:
        with _transport.operation_errors():
            response = operation_get_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(Configuration, response.parsed), response.headers.get("ETag")
            )

    def get_configuration_approval(
        self,
        org_id: UUID,
        approval_id: UUID,
    ) -> ConfigurationApproval:
        with _transport.operation_errors():
            response = operation_get_configuration_approval.sync_detailed(
                client=self._api,
                org_id=org_id,
                approval_id=approval_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationApproval, response.parsed)

    def get_configuration_schema(
        self,
        org_id: UUID,
    ) -> ConfigurationSchema:
        with _transport.operation_errors():
            response = operation_get_configuration_schema.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationSchema, response.parsed)

    def get_effective_configuration(
        self,
        org_id: UUID,
        *,
        repository_id: None | Unset | UUID = UNSET,
    ) -> EffectiveConfiguration:
        with _transport.operation_errors():
            response = operation_get_effective_configuration.sync_detailed(
                client=self._api,
                org_id=org_id,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EffectiveConfiguration, response.parsed)

    def get_enterprise_configuration_schema(
        self,
        enterprise: UUID,
    ) -> ConfigurationSchema:
        with _transport.operation_errors():
            response = operation_get_enterprise_configuration_schema.sync_detailed(
                client=self._api,
                enterprise=enterprise,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationSchema, response.parsed)

    def get_environment_sync_status(
        self,
        org_id: UUID,
        env_id: UUID,
    ) -> EnvironmentSyncStatusResponse:
        with _transport.operation_errors():
            response = operation_get_environment_sync_status.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnvironmentSyncStatusResponse, response.parsed)

    def get_learning_review_md_move(
        self,
        org_id: UUID,
        learning_id: UUID,
        move_id: UUID,
    ) -> LearningReviewMdMove:
        with _transport.operation_errors():
            response = operation_get_learning_review_md_move.sync_detailed(
                client=self._api,
                org_id=org_id,
                learning_id=learning_id,
                move_id=move_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(LearningReviewMdMove, response.parsed)

    def get_notification_defaults(
        self,
        org_id: UUID,
    ) -> _transport.RevisionResponse[NotificationDefaults]:
        with _transport.operation_errors():
            response = operation_get_notification_defaults.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(NotificationDefaults, response.parsed), response.headers.get("ETag")
            )

    def get_notification_google_link(
        self,
        org_id: UUID,
    ) -> NotificationGoogleLinkAvailability:
        with _transport.operation_errors():
            response = operation_get_notification_google_link.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(NotificationGoogleLinkAvailability, response.parsed)

    def get_organization(
        self,
        org_id: UUID,
    ) -> OrganizationSummary:
        with _transport.operation_errors():
            response = operation_get_organization.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationSummary, response.parsed)

    def get_organization_billing(
        self,
        org_id: UUID,
    ) -> OrganizationBilling:
        with _transport.operation_errors():
            response = operation_get_organization_billing.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationBilling, response.parsed)

    def get_organization_memory_file(
        self,
        org_id: UUID,
        *,
        change_sha: None | str | Unset = UNSET,
        history_cursor: None | str | Unset = UNSET,
        path: str,
    ) -> MemoryFileView:
        with _transport.operation_errors():
            response = operation_get_organization_memory_file.sync_detailed(
                client=self._api,
                org_id=org_id,
                change_sha=change_sha,
                history_cursor=history_cursor,
                path=path,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(MemoryFileView, response.parsed)

    def get_organization_sso_status(
        self,
        org_id: UUID,
    ) -> OrganizationSsoStatus:
        with _transport.operation_errors():
            response = operation_get_organization_sso_status.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationSsoStatus, response.parsed)

    def get_personal_notifications(
        self,
    ) -> _transport.RevisionResponse[PersonalNotifications]:
        with _transport.operation_errors():
            response = operation_get_personal_notifications.sync_detailed(
                client=self._api,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalNotifications, response.parsed), response.headers.get("ETag")
            )

    def get_personal_organization_notifications(
        self,
        org_id: UUID,
    ) -> _transport.RevisionResponse[PersonalNotificationSettings]:
        with _transport.operation_errors():
            response = operation_get_personal_organization_notifications.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalNotificationSettings, response.parsed), response.headers.get("ETag")
            )

    def get_personal_service_notices(
        self,
    ) -> _transport.RevisionResponse[PersonalServiceNotices]:
        with _transport.operation_errors():
            response = operation_get_personal_service_notices.sync_detailed(
                client=self._api,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalServiceNotices, response.parsed), response.headers.get("ETag")
            )

    def get_repo_config(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        explain: bool | Unset = False,
    ) -> Configuration:
        with _transport.operation_errors():
            response = operation_get_repo_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(Configuration, response.parsed)

    def get_repo_config_with_revision(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        explain: bool | Unset = False,
    ) -> _transport.RevisionResponse[Configuration]:
        with _transport.operation_errors():
            response = operation_get_repo_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(Configuration, response.parsed), response.headers.get("ETag")
            )

    def get_repo_config_by_name(
        self,
        org_id: UUID,
        *,
        explain: bool | Unset = False,
        repository: str,
    ) -> _transport.RevisionResponse[Configuration]:
        with _transport.operation_errors():
            response = operation_get_repo_config_by_name.sync_detailed(
                client=self._api,
                org_id=org_id,
                explain=explain,
                repository=repository,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(Configuration, response.parsed), response.headers.get("ETag")
            )

    def get_review_rules_applied(
        self,
        org_id: UUID,
        review_id: UUID,
    ) -> ReviewRulesApplied:
        with _transport.operation_errors():
            response = operation_get_review_rules_applied.sync_detailed(
                client=self._api,
                org_id=org_id,
                review_id=review_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewRulesApplied, response.parsed)

    def get_scan_ticket_authorization(
        self,
        org_id: UUID,
        repo_id: UUID,
    ) -> RepositoryScanTicketAuthorization:
        with _transport.operation_errors():
            response = operation_get_scan_ticket_authorization.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryScanTicketAuthorization, response.parsed)

    def grant_delivery_target_gate_requirement_exception(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        entry_id: UUID,
        *,
        body: GrantGateRequirementException,
    ) -> GateRequirementException:
        with _transport.operation_errors():
            response = operation_grant_delivery_target_gate_requirement_exception.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                target_id=target_id,
                entry_id=entry_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementException, response.parsed)

    def issue_sso_domain_challenge(
        self,
        org_id: UUID,
        *,
        body: IssueSsoDomainChallenge,
    ) -> SsoDomainChallenge:
        with _transport.operation_errors():
            response = operation_issue_sso_domain_challenge.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SsoDomainChallenge, response.parsed)

    def list_agent_identities(
        self,
        org_id: UUID,
    ) -> AgentIdentities:
        with _transport.operation_errors():
            response = operation_list_agent_identities.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AgentIdentities, response.parsed)

    def list_agent_vendor_connections(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> AgentVendorConnectionPage:
        with _transport.operation_errors():
            response = operation_list_agent_vendor_connections.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AgentVendorConnectionPage, response.parsed)

    def list_automatic_fix_rules(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> AutomaticFixRulePage:
        with _transport.operation_errors():
            response = operation_list_automatic_fix_rules.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AutomaticFixRulePage, response.parsed)

    def list_azure_monitor_intakes(
        self,
        org_id: UUID,
        connection_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> AzureMonitorIntakePage:
        with _transport.operation_errors():
            response = operation_list_azure_monitor_intakes.sync_detailed(
                client=self._api,
                org_id=org_id,
                connection_id=connection_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AzureMonitorIntakePage, response.parsed)

    def list_cloud_monitoring_intakes(
        self,
        org_id: UUID,
        connection_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> CloudMonitoringIntakePage:
        with _transport.operation_errors():
            response = operation_list_cloud_monitoring_intakes.sync_detailed(
                client=self._api,
                org_id=org_id,
                connection_id=connection_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CloudMonitoringIntakePage, response.parsed)

    def list_configuration_operations(
        self,
        org_id: UUID,
        *,
        agent_access: Literal["apply"]
        | Literal["approval"]
        | Literal["console_only"]
        | None
        | Unset = UNSET,
        area: None | str | Unset = UNSET,
        subject: None | str | Unset = UNSET,
    ) -> ConfigurationOperationList:
        with _transport.operation_errors():
            response = operation_list_configuration_operations.sync_detailed(
                client=self._api,
                org_id=org_id,
                agent_access=agent_access,
                area=area,
                subject=subject,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationOperationList, response.parsed)

    def list_customer_mcp_servers(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> CustomerMcpServerPage:
        with _transport.operation_errors():
            response = operation_list_customer_mcp_servers.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CustomerMcpServerPage, response.parsed)

    def list_enterprise_organizations(
        self,
        enterprise_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> EnterpriseOrganizationPage:
        with _transport.operation_errors():
            response = operation_list_enterprise_organizations.sync_detailed(
                client=self._api,
                enterprise_id=enterprise_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseOrganizationPage, response.parsed)

    def list_enterprise_rules(
        self,
        enterprise: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> EnterpriseRulePage:
        with _transport.operation_errors():
            response = operation_list_enterprise_rules.sync_detailed(
                client=self._api,
                enterprise=enterprise,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseRulePage, response.parsed)

    def list_environments(
        self,
        org_id: UUID,
    ) -> EnvironmentListResponse:
        with _transport.operation_errors():
            response = operation_list_environments.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnvironmentListResponse, response.parsed)

    def list_inherited_enterprise_rules(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> InheritedRulePage:
        with _transport.operation_errors():
            response = operation_list_inherited_enterprise_rules.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(InheritedRulePage, response.parsed)

    def list_learnings(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
        repository_id: None | Unset | UUID = UNSET,
        status: Literal["proposed"] | None | Unset = UNSET,
    ) -> LearningPage:
        with _transport.operation_errors():
            response = operation_list_learnings.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
                repository_id=repository_id,
                status=status,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(LearningPage, response.parsed)

    def list_my_subscriptions(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> PersonalSubscriptionPage:
        with _transport.operation_errors():
            response = operation_list_my_subscriptions.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PersonalSubscriptionPage, response.parsed)

    def list_notification_email_domains(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> NotificationEmailDomainPage:
        with _transport.operation_errors():
            response = operation_list_notification_email_domains.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(NotificationEmailDomainPage, response.parsed)

    def list_organization_api_keys(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> OrganizationApiKeyPage:
        with _transport.operation_errors():
            response = operation_list_organization_api_keys.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationApiKeyPage, response.parsed)

    def list_organization_configuration_repositories(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
        reviewed: bool | None | Unset = UNSET,
        search: None | str | Unset = UNSET,
    ) -> RepositoryListPage:
        with _transport.operation_errors():
            response = operation_list_organization_configuration_repositories.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
                reviewed=reviewed,
                search=search,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryListPage, response.parsed)

    def list_organization_connections(
        self,
        org_id: UUID,
    ) -> OrganizationConnections:
        with _transport.operation_errors():
            response = operation_list_organization_connections.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationConnections, response.parsed)

    def list_organization_members(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> OrganizationMemberPage:
        with _transport.operation_errors():
            response = operation_list_organization_members.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationMemberPage, response.parsed)

    def list_organization_memory(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        repository_id: None | Unset | UUID = UNSET,
    ) -> MemoryTree:
        with _transport.operation_errors():
            response = operation_list_organization_memory.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(MemoryTree, response.parsed)

    def list_organization_roles(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> CustomOrganizationRolePage:
        with _transport.operation_errors():
            response = operation_list_organization_roles.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CustomOrganizationRolePage, response.parsed)

    def list_organization_rules(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> OrganizationRulePage:
        with _transport.operation_errors():
            response = operation_list_organization_rules.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationRulePage, response.parsed)

    def list_postgres_catalog_bindings(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> PostgresCatalogBindingPage:
        with _transport.operation_errors():
            response = operation_list_postgres_catalog_bindings.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PostgresCatalogBindingPage, response.parsed)

    def list_rechecks(
        self,
        org_id: UUID,
        *,
        id: UUID,
        subject: Literal["evidence"] | Literal["finding"] | Literal["fix"],
    ) -> RecheckList:
        with _transport.operation_errors():
            response = operation_list_rechecks.sync_detailed(
                client=self._api,
                org_id=org_id,
                id=id,
                subject=subject,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RecheckList, response.parsed)

    def list_repository_clusters(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> RepositoryClusterPage:
        with _transport.operation_errors():
            response = operation_list_repository_clusters.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryClusterPage, response.parsed)

    def list_repository_configuration_overrides(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        key: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> RepositoryConfigurationOverrides:
        with _transport.operation_errors():
            response = operation_list_repository_configuration_overrides.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                key=key,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryConfigurationOverrides, response.parsed)

    def list_review_candidates(
        self,
        org_id: UUID,
        *,
        search: None | str | Unset = UNSET,
    ) -> ReviewCandidates:
        with _transport.operation_errors():
            response = operation_list_review_candidates.sync_detailed(
                client=self._api,
                org_id=org_id,
                search=search,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewCandidates, response.parsed)

    def list_scan_ticket_destinations(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> ScanTicketDestinationPage:
        with _transport.operation_errors():
            response = operation_list_scan_ticket_destinations.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScanTicketDestinationPage, response.parsed)

    def list_scim_tokens(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> ScimTokenPage:
        with _transport.operation_errors():
            response = operation_list_scim_tokens.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScimTokenPage, response.parsed)

    def list_service_accounts(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> ServiceAccountInventoryPage:
        with _transport.operation_errors():
            response = operation_list_service_accounts.sync_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ServiceAccountInventoryPage, response.parsed)

    def patch_config(
        self,
        org_id: UUID,
        *,
        body: ConfigurationPatch,
        idempotency_key: UUID,
        if_match: str,
    ) -> _transport.RevisionResponse[ConfigurationApplyReceipt]:
        with _transport.operation_errors():
            response = operation_patch_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                idempotency_key=idempotency_key,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(ConfigurationApplyReceipt, response.parsed), response.headers.get("ETag")
            )

    def patch_notification_defaults(
        self,
        org_id: UUID,
        *,
        body: NotificationDefaultPatch,
        if_match: str,
        idempotency_key: str,
    ) -> _transport.RevisionResponse[NotificationDefaults]:
        with _transport.operation_errors():
            response = operation_patch_notification_defaults.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                if_match=if_match,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(NotificationDefaults, response.parsed), response.headers.get("ETag")
            )

    def patch_repo_config(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ConfigurationPatch,
        idempotency_key: UUID,
        if_match: str,
    ) -> _transport.RevisionResponse[ConfigurationApplyReceipt]:
        with _transport.operation_errors():
            response = operation_patch_repo_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
                idempotency_key=idempotency_key,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(ConfigurationApplyReceipt, response.parsed), response.headers.get("ETag")
            )

    def plan_configuration(
        self,
        org_id: UUID,
        *,
        body: ConfigurationPlanRequest,
        repository_id: None | Unset | UUID = UNSET,
    ) -> ConfigurationPlan:
        with _transport.operation_errors():
            response = operation_plan_configuration.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationPlan, response.parsed)

    def plan_enterprise_configuration(
        self,
        enterprise_id: UUID,
        *,
        body: EnterpriseConfigurationPlanRequest,
    ) -> EnterpriseConfigurationPlan:
        with _transport.operation_errors():
            response = operation_plan_enterprise_configuration.sync_detailed(
                client=self._api,
                enterprise_id=enterprise_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseConfigurationPlan, response.parsed)

    def plan_organization_configuration(
        self,
        org_id: UUID,
        *,
        body: ConfigurationPlanRequest,
    ) -> ConfigurationPlan:
        with _transport.operation_errors():
            response = operation_plan_organization_configuration.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationPlan, response.parsed)

    def plan_repository_configuration(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ConfigurationPlanRequest,
    ) -> ConfigurationPlan:
        with _transport.operation_errors():
            response = operation_plan_repository_configuration.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationPlan, response.parsed)

    def propose_configuration_change(
        self,
        org_id: UUID,
        *,
        body: ProposeChange,
    ) -> ConfigurationChangeProposal:
        with _transport.operation_errors():
            response = operation_propose_configuration_change.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationChangeProposal, response.parsed)

    def put_my_subscription(
        self,
        org_id: UUID,
        subject: str,
        *,
        body: PersonalSubscriptionUpdate,
        if_match: str | Unset = UNSET,
        if_none_match: str | Unset = UNSET,
    ) -> _transport.RevisionResponse[PersonalSubscription]:
        with _transport.operation_errors():
            response = operation_put_my_subscription.sync_detailed(
                client=self._api,
                org_id=org_id,
                subject=subject,
                body=body,
                if_match=if_match,
                if_none_match=if_none_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalSubscription, response.parsed), response.headers.get("ETag")
            )

    def put_organization_premerge_check(
        self,
        org_id: UUID,
        slug: str,
        *,
        body: UpdatePremergeCheck,
    ) -> PremergeCheck:
        with _transport.operation_errors():
            response = operation_put_organization_premerge_check.sync_detailed(
                client=self._api,
                org_id=org_id,
                slug=slug,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PremergeCheck, response.parsed)

    def put_organization_secret(
        self,
        org_id: UUID,
        name: str,
        *,
        body: SecretValue,
    ) -> StoredSecret:
        with _transport.operation_errors():
            response = operation_put_organization_secret.sync_detailed(
                client=self._api,
                org_id=org_id,
                name=name,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(StoredSecret, response.parsed)

    def put_repository_premerge_check(
        self,
        org_id: UUID,
        repo_id: UUID,
        slug: str,
        *,
        body: UpdatePremergeCheck,
    ) -> PremergeCheck:
        with _transport.operation_errors():
            response = operation_put_repository_premerge_check.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                slug=slug,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PremergeCheck, response.parsed)

    def read_enterprise_approval(
        self,
        enterprise: UUID,
        approval_id: UUID,
    ) -> EnterpriseConfigurationApproval:
        with _transport.operation_errors():
            response = operation_read_enterprise_approval.sync_detailed(
                client=self._api,
                enterprise=enterprise,
                approval_id=approval_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseConfigurationApproval, response.parsed)

    def read_enterprise_config(
        self,
        enterprise: UUID,
        *,
        explain: bool | Unset = False,
    ) -> _transport.RevisionResponse[EnterpriseConfiguration]:
        with _transport.operation_errors():
            response = operation_read_enterprise_config.sync_detailed(
                client=self._api,
                enterprise=enterprise,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(EnterpriseConfiguration, response.parsed), response.headers.get("ETag")
            )

    def read_enterprise_rule(
        self,
        enterprise: UUID,
        name: str,
    ) -> _transport.RevisionResponse[EnterpriseRule]:
        with _transport.operation_errors():
            response = operation_read_enterprise_rule.sync_detailed(
                client=self._api,
                enterprise=enterprise,
                name=name,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(EnterpriseRule, response.parsed), response.headers.get("ETag")
            )

    def read_organization_rule(
        self,
        org_id: UUID,
        name: str,
    ) -> _transport.RevisionResponse[OrganizationRule]:
        with _transport.operation_errors():
            response = operation_read_organization_rule.sync_detailed(
                client=self._api,
                org_id=org_id,
                name=name,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(OrganizationRule, response.parsed), response.headers.get("ETag")
            )

    def read_organization_status(
        self,
        org_id: UUID,
    ) -> OrganizationSetupStatus:
        with _transport.operation_errors():
            response = operation_read_organization_status.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationSetupStatus, response.parsed)

    def remove_organization_resource(
        self,
        org_id: UUID,
        kind: ResourceKind,
        resource_id: UUID,
        *,
        body: RemoveRequest,
    ) -> ResourceRemoved:
        with _transport.operation_errors():
            response = operation_remove_organization_resource.sync_detailed(
                client=self._api,
                org_id=org_id,
                kind=kind,
                resource_id=resource_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ResourceRemoved, response.parsed)

    def rename_aws_connection(
        self,
        org_id: UUID,
        connection_id: UUID,
        *,
        body: AwsConnectionRename,
        if_match: str,
        idempotency_key: UUID,
    ) -> _transport.RevisionResponse[AwsConnectionRenameReceipt]:
        with _transport.operation_errors():
            response = operation_rename_aws_connection.sync_detailed(
                client=self._api,
                org_id=org_id,
                connection_id=connection_id,
                body=body,
                if_match=if_match,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(AwsConnectionRenameReceipt, response.parsed), response.headers.get("ETag")
            )

    def replace_alarm_watch(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: AlarmWatchRequest,
    ) -> AlarmWatchView:
        with _transport.operation_errors():
            response = operation_replace_alarm_watch.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AlarmWatchView, response.parsed)

    def replace_config(
        self,
        org_id: UUID,
        *,
        body: ConfigurationReplacement,
        idempotency_key: UUID,
        if_match: str,
    ) -> _transport.RevisionResponse[ConfigurationApplyReceipt]:
        with _transport.operation_errors():
            response = operation_replace_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                idempotency_key=idempotency_key,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(ConfigurationApplyReceipt, response.parsed), response.headers.get("ETag")
            )

    def replace_deploy_verification_signals(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: DeploySignalsRequest,
    ) -> DeploySignalsResponse:
        with _transport.operation_errors():
            response = operation_replace_deploy_verification_signals.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DeploySignalsResponse, response.parsed)

    def replace_repo_config(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ConfigurationReplacement,
        idempotency_key: UUID,
        if_match: str,
    ) -> _transport.RevisionResponse[ConfigurationApplyReceipt]:
        with _transport.operation_errors():
            response = operation_replace_repo_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
                idempotency_key=idempotency_key,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(ConfigurationApplyReceipt, response.parsed), response.headers.get("ETag")
            )

    def request_learning_decision_handoff(
        self,
        org_id: UUID,
        learning_id: UUID,
        *,
        body: LearningDecisionRequest,
    ) -> LearningDecisionHandoff:
        with _transport.operation_errors():
            response = operation_request_learning_decision_handoff.sync_detailed(
                client=self._api,
                org_id=org_id,
                learning_id=learning_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(LearningDecisionHandoff, response.parsed)

    def request_pull_review(
        self,
        org_id: UUID,
        repo_id: UUID,
        number: int,
        *,
        body: RunNowRequest | Unset = UNSET,
    ) -> RunNowResponse:
        with _transport.operation_errors():
            response = operation_request_pull_review.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                number=number,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RunNowResponse, response.parsed)

    def request_recheck(
        self,
        org_id: UUID,
        *,
        body: RecheckRequest,
    ) -> RecheckResult:
        with _transport.operation_errors():
            response = operation_request_recheck.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RecheckResult, response.parsed)

    def request_scan(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ScanRequestBody,
    ) -> ScanResponse:
        with _transport.operation_errors():
            response = operation_request_scan.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScanResponse, response.parsed)

    def resolve_source_repository(
        self,
        org_id: UUID,
        *,
        full_name: None | str | Unset = UNSET,
        host: None | str | Unset = UNSET,
        object_id: None | str | Unset = UNSET,
        provider: None | SourceProvider | Unset = UNSET,
        repository_id: None | Unset | UUID = UNSET,
    ) -> RepositoryAddress:
        with _transport.operation_errors():
            response = operation_resolve_source_repository.sync_detailed(
                client=self._api,
                org_id=org_id,
                full_name=full_name,
                host=host,
                object_id=object_id,
                provider=provider,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryAddress, response.parsed)

    def revoke_automatic_fix_rule(
        self,
        org_id: UUID,
        rule_id: UUID,
    ) -> RevokedAutomaticFixRule:
        with _transport.operation_errors():
            response = operation_revoke_automatic_fix_rule.sync_detailed(
                client=self._api,
                org_id=org_id,
                rule_id=rule_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RevokedAutomaticFixRule, response.parsed)

    def revoke_scan_ticket_authorization(
        self,
        org_id: UUID,
        repo_id: UUID,
    ) -> RevokedScanTicketAuthorization:
        with _transport.operation_errors():
            response = operation_revoke_scan_ticket_authorization.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RevokedScanTicketAuthorization, response.parsed)

    def revoke_scim_token(
        self,
        org_id: UUID,
        token_id: UUID,
    ) -> ScimTokenRevoked:
        with _transport.operation_errors():
            response = operation_revoke_scim_token.sync_detailed(
                client=self._api,
                org_id=org_id,
                token_id=token_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScimTokenRevoked, response.parsed)

    def set_delivery_target_gate_requirement_policy(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        kind: GateRequirementKind,
        *,
        body: SetGateRequirementPolicy,
    ) -> GateRequirementPolicy:
        with _transport.operation_errors():
            response = operation_set_delivery_target_gate_requirement_policy.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                target_id=target_id,
                kind=kind,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementPolicy, response.parsed)

    def set_existing_problem_channel(
        self,
        org_id: UUID,
        *,
        body: ExistingProblemChannelUpdate,
    ) -> ExistingProblemChannelView:
        with _transport.operation_errors():
            response = operation_set_existing_problem_channel.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ExistingProblemChannelView, response.parsed)

    def set_investigations_channel(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: InvestigationsChannelUpdate,
    ) -> InvestigationsChannelView:
        with _transport.operation_errors():
            response = operation_set_investigations_channel.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(InvestigationsChannelView, response.parsed)

    def set_organization_secret(
        self,
        org_id: UUID,
        name: str,
        *,
        body: SecretValue,
    ) -> StoredSecret:
        with _transport.operation_errors():
            response = operation_set_organization_secret.sync_detailed(
                client=self._api,
                org_id=org_id,
                name=name,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(StoredSecret, response.parsed)

    def start_my_notification_google_link(
        self,
        org_id: UUID,
    ) -> NotificationGoogleConsent:
        with _transport.operation_errors():
            response = operation_start_my_notification_google_link.sync_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(NotificationGoogleConsent, response.parsed)

    def update_audit_cadence(
        self,
        org_id: UUID,
        cadence_id: UUID,
        *,
        body: AuditCadenceConfig,
    ) -> AuditCadenceMutationView:
        with _transport.operation_errors():
            response = operation_update_audit_cadence.sync_detailed(
                client=self._api,
                org_id=org_id,
                cadence_id=cadence_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AuditCadenceMutationView, response.parsed)

    def update_automatic_fix_rule(
        self,
        org_id: UUID,
        *,
        body: FixRuleUpdate,
    ) -> FixRule:
        with _transport.operation_errors():
            response = operation_update_automatic_fix_rule.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(FixRule, response.parsed)

    def update_environment_review_focus(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: ReviewFocus,
    ) -> ReviewFocus:
        with _transport.operation_errors():
            response = operation_update_environment_review_focus.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewFocus, response.parsed)

    def update_personal_notifications(
        self,
        *,
        body: PersonalNotificationsUpdate,
        if_match: str,
    ) -> _transport.RevisionResponse[PersonalNotifications]:
        with _transport.operation_errors():
            response = operation_update_personal_notifications.sync_detailed(
                client=self._api,
                body=body,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalNotifications, response.parsed), response.headers.get("ETag")
            )

    def update_personal_organization_notifications(
        self,
        org_id: UUID,
        *,
        body: PersonalNotificationEmailPatch | PersonalNotificationPatchType0,
        if_match: str,
        idempotency_key: UUID,
    ) -> _transport.RevisionResponse[PersonalNotificationRevision]:
        with _transport.operation_errors():
            response = operation_update_personal_organization_notifications.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                if_match=if_match,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalNotificationRevision, response.parsed), response.headers.get("ETag")
            )

    def update_personal_service_notices(
        self,
        *,
        body: PersonalServiceNoticesUpdate,
        if_match: str,
    ) -> _transport.RevisionResponse[PersonalServiceNotices]:
        with _transport.operation_errors():
            response = operation_update_personal_service_notices.sync_detailed(
                client=self._api,
                body=body,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalServiceNotices, response.parsed), response.headers.get("ETag")
            )

    def update_postgres_catalog_binding(
        self,
        org_id: UUID,
        env_id: UUID,
        binding_id: UUID,
        *,
        body: PostgresCatalogBindingSettings,
        if_match: str,
    ) -> RevisionedPostgresCatalogBinding:
        with _transport.operation_errors():
            response = operation_update_postgres_catalog_binding.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                binding_id=binding_id,
                body=body,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RevisionedPostgresCatalogBinding, response.parsed)

    def update_repository_cluster(
        self,
        org_id: UUID,
        cluster_id: UUID,
        *,
        body: UpdateCluster,
    ) -> ClusterRevisionRef:
        with _transport.operation_errors():
            response = operation_update_repository_cluster.sync_detailed(
                client=self._api,
                org_id=org_id,
                cluster_id=cluster_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ClusterRevisionRef, response.parsed)

    def update_repository_history_context(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: HistoryContextUpdate,
    ) -> HistoryContextView:
        with _transport.operation_errors():
            response = operation_update_repository_history_context.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(HistoryContextView, response.parsed)

    def update_repository_scorecard_preferences(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ScorecardPreferences
        | ScorecardPreferencesUpdateType1
        | ScorecardPreferencesUpdateType2,
    ) -> ScorecardPreferences:
        with _transport.operation_errors():
            response = operation_update_repository_scorecard_preferences.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScorecardPreferences, response.parsed)

    def update_review_rule(
        self,
        org_id: UUID,
        rule_id: UUID,
        *,
        body: UpdateReviewRule,
    ) -> RuleDefinitionView:
        with _transport.operation_errors():
            response = operation_update_review_rule.sync_detailed(
                client=self._api,
                org_id=org_id,
                rule_id=rule_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RuleDefinitionView, response.parsed)

    def update_scan_ticket_destination(
        self,
        org_id: UUID,
        destination_id: UUID,
        *,
        body: TicketDestinationSettings,
    ) -> TicketDestination:
        with _transport.operation_errors():
            response = operation_update_scan_ticket_destination.sync_detailed(
                client=self._api,
                org_id=org_id,
                destination_id=destination_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(TicketDestination, response.parsed)

    def update_spend_limit(
        self,
        org_id: UUID,
        *,
        body: SpendLimitUpdate,
    ) -> SpendLimitsView:
        with _transport.operation_errors():
            response = operation_update_spend_limit.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SpendLimitsView, response.parsed)

    def validate_named_repo_config(
        self,
        org_id: UUID,
        *,
        body: ValidateRepositoryConfiguration,
        full_name: str,
        host: None | str | Unset = UNSET,
        provider: None | SourceProvider | Unset = UNSET,
    ) -> RepositoryFileValidation:
        with _transport.operation_errors():
            response = operation_validate_named_repo_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                full_name=full_name,
                host=host,
                provider=provider,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryFileValidation, response.parsed)

    def validate_repo_config(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ValidateRepositoryConfiguration,
    ) -> RepositoryFileValidation:
        with _transport.operation_errors():
            response = operation_validate_repo_config.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryFileValidation, response.parsed)

    def verify_connection(
        self,
        org_id: UUID,
        *,
        body: VerifyConnectionRequest,
        idempotency_key: UUID,
    ) -> ApprovedVerificationType0 | ApprovedVerificationType1 | ApprovedVerificationType2:
        with _transport.operation_errors():
            response = operation_verify_connection.sync_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(
                ApprovedVerificationType0 | ApprovedVerificationType1 | ApprovedVerificationType2,
                response.parsed,
            )

    def withdraw_delivery_target_gate_requirement(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        entry_id: UUID,
    ) -> GateRequirementEntry:
        with _transport.operation_errors():
            response = operation_withdraw_delivery_target_gate_requirement.sync_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                target_id=target_id,
                entry_id=entry_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementEntry, response.parsed)


class AsyncOperations:
    _api: AuthenticatedClient

    async def add_delivery_target_gate_requirement(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        *,
        body: AddGateRequirement,
    ) -> GateRequirementEntry:
        with _transport.operation_errors():
            response = await operation_add_delivery_target_gate_requirement.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                target_id=target_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementEntry, response.parsed)

    async def archive_repository_cluster(
        self,
        org_id: UUID,
        cluster_id: UUID,
        *,
        body: ArchiveCluster,
    ) -> ClusterRevisionRef:
        with _transport.operation_errors():
            response = await operation_archive_repository_cluster.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cluster_id=cluster_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ClusterRevisionRef, response.parsed)

    async def clear_alarm_watch(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: AlarmWatchScope,
    ) -> AlarmWatchView:
        with _transport.operation_errors():
            response = await operation_clear_alarm_watch.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AlarmWatchView, response.parsed)

    async def clear_existing_problem_channel(
        self,
        org_id: UUID,
    ) -> ExistingProblemChannelView:
        with _transport.operation_errors():
            response = await operation_clear_existing_problem_channel.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ExistingProblemChannelView, response.parsed)

    async def clear_investigations_channel(
        self,
        org_id: UUID,
        env_id: UUID,
    ) -> InvestigationsChannelView:
        with _transport.operation_errors():
            response = await operation_clear_investigations_channel.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(InvestigationsChannelView, response.parsed)

    async def configure_organization_sso(
        self,
        org_id: UUID,
        *,
        body: SsoConnectionUpdate,
    ) -> SsoConnectionView:
        with _transport.operation_errors():
            response = await operation_configure_organization_sso.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SsoConnectionView, response.parsed)

    async def confirm_discovery(
        self,
        org_id: UUID,
        *,
        body: ConfirmRequest,
    ) -> ConfirmResponse:
        with _transport.operation_errors():
            response = await operation_confirm_discovery.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfirmResponse, response.parsed)

    async def create_audit_cadence(
        self,
        org_id: UUID,
        *,
        body: AuditCadenceCreate,
    ) -> AuditCadenceMutationView:
        with _transport.operation_errors():
            response = await operation_create_audit_cadence.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(AuditCadenceMutationView, response.parsed)

    async def create_organization_enterprise_sso_connection(
        self,
        org_id: UUID,
        *,
        body: CreateClerkEnterpriseConnection,
    ) -> ClerkEnterpriseConnectionView:
        with _transport.operation_errors():
            response = (
                await operation_create_organization_enterprise_sso_connection.asyncio_detailed(
                    client=self._api,
                    org_id=org_id,
                    body=body,
                )
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ClerkEnterpriseConnectionView, response.parsed)

    async def create_postgres_catalog_binding(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: PostgresCatalogBindingRequest,
        idempotency_key: UUID,
    ) -> RevisionedPostgresCatalogBinding:
        with _transport.operation_errors():
            response = await operation_create_postgres_catalog_binding.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(RevisionedPostgresCatalogBinding, response.parsed)

    async def create_repository_cluster(
        self,
        org_id: UUID,
        *,
        body: CreateCluster,
    ) -> ClusterRevisionRef:
        with _transport.operation_errors():
            response = await operation_create_repository_cluster.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(ClusterRevisionRef, response.parsed)

    async def create_review_rule(
        self,
        org_id: UUID,
        *,
        body: CreateReviewRule,
    ) -> RuleDefinitionView:
        with _transport.operation_errors():
            response = await operation_create_review_rule.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(RuleDefinitionView, response.parsed)

    async def create_scan_ticket_destination(
        self,
        org_id: UUID,
        *,
        body: NewTicketDestination,
    ) -> TicketDestination:
        with _transport.operation_errors():
            response = await operation_create_scan_ticket_destination.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 201):
                raise _transport.invalid_response()
            return cast(TicketDestination, response.parsed)

    async def create_scim_token(
        self,
        org_id: UUID,
    ) -> CreatedScimToken:
        with _transport.operation_errors():
            response = await operation_create_scim_token.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CreatedScimToken, response.parsed)

    async def decide_repository_review_preference(
        self,
        org_id: UUID,
        repo_id: UUID,
        proposal_id: UUID,
        *,
        body: ReviewPreferenceDecisionRequest,
    ) -> ReviewPreferenceDecisionResponse:
        with _transport.operation_errors():
            response = await operation_decide_repository_review_preference.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                proposal_id=proposal_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewPreferenceDecisionResponse, response.parsed)

    async def delete_audit_cadence(
        self,
        org_id: UUID,
        cadence_id: UUID,
    ) -> AuditCadenceDeleted:
        with _transport.operation_errors():
            response = await operation_delete_audit_cadence.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cadence_id=cadence_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AuditCadenceDeleted, response.parsed)

    async def delete_latent_risk_schedule(
        self,
        org_id: UUID,
        schedule_id: UUID,
    ) -> LatentRiskScheduleDeleted:
        with _transport.operation_errors():
            response = await operation_delete_latent_risk_schedule.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                schedule_id=schedule_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(LatentRiskScheduleDeleted, response.parsed)

    async def delete_my_notification_google_link(
        self,
        org_id: UUID,
    ) -> NotificationGoogleStatus:
        with _transport.operation_errors():
            response = await operation_delete_my_notification_google_link.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(NotificationGoogleStatus, response.parsed)

    async def delete_my_subscription(
        self,
        org_id: UUID,
        subject: str,
        *,
        if_match: str,
    ) -> DeletedPersonalSubscription:
        with _transport.operation_errors():
            response = await operation_delete_my_subscription.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                subject=subject,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DeletedPersonalSubscription, response.parsed)

    async def delete_review_rule(
        self,
        org_id: UUID,
        rule_id: UUID,
        *,
        body: DeleteReviewRule,
    ) -> ReviewRuleDeleted:
        with _transport.operation_errors():
            response = await operation_delete_review_rule.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                rule_id=rule_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewRuleDeleted, response.parsed)

    async def delete_scan_schedule(
        self,
        org_id: UUID,
        schedule_id: UUID,
    ) -> ScanScheduleDeleted:
        with _transport.operation_errors():
            response = await operation_delete_scan_schedule.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                schedule_id=schedule_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScanScheduleDeleted, response.parsed)

    async def delete_scan_ticket_destination(
        self,
        org_id: UUID,
        destination_id: UUID,
    ) -> DeletedScanTicketDestination:
        with _transport.operation_errors():
            response = await operation_delete_scan_ticket_destination.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                destination_id=destination_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DeletedScanTicketDestination, response.parsed)

    async def describe_configuration_operation(
        self,
        org_id: UUID,
        operation: str,
        *,
        parameters: DescribeConfigurationOperationMapOfString | Unset = UNSET,
    ) -> ConfigurationOperationDescription:
        with _transport.operation_errors():
            response = await operation_describe_configuration_operation.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                operation=operation,
                parameters=parameters,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationOperationDescription, response.parsed)

    async def disable_organization_sso_enforcement(
        self,
        org_id: UUID,
    ) -> SsoEnforcementDisabled:
        with _transport.operation_errors():
            response = await operation_disable_organization_sso_enforcement.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SsoEnforcementDisabled, response.parsed)

    async def disable_postgres_catalog_binding(
        self,
        org_id: UUID,
        env_id: UUID,
        binding_id: UUID,
        *,
        if_match: str,
    ) -> PostgresCatalogBindingDisabled:
        with _transport.operation_errors():
            response = await operation_disable_postgres_catalog_binding.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                binding_id=binding_id,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PostgresCatalogBindingDisabled, response.parsed)

    async def disconnect_connection(
        self,
        org_id: UUID,
        connection_id: UUID,
        *,
        body: DisconnectConnectionRequestType0
        | DisconnectConnectionRequestType1
        | DisconnectConnectionRequestType2
        | DisconnectConnectionRequestType3
        | DisconnectConnectionRequestType4,
        idempotency_key: UUID,
    ) -> DisconnectReceiptType0:
        with _transport.operation_errors():
            response = await operation_disconnect_connection.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                connection_id=connection_id,
                body=body,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DisconnectReceiptType0, response.parsed)

    async def dismiss_scheduled_review_confirmation(
        self,
        org_id: UUID,
        id: UUID,
    ) -> DismissedScheduleConfirmation:
        with _transport.operation_errors():
            response = await operation_dismiss_scheduled_review_confirmation.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                id=id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DismissedScheduleConfirmation, response.parsed)

    async def enable_organization_sso_enforcement(
        self,
        org_id: UUID,
        *,
        body: SsoEnforcementUpdate,
    ) -> SsoConnectionView:
        with _transport.operation_errors():
            response = await operation_enable_organization_sso_enforcement.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SsoConnectionView, response.parsed)

    async def end_delivery_target_gate_requirement_exception(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        entry_id: UUID,
        exception_id: UUID,
        *,
        body: EndGateRequirementException,
    ) -> GateRequirementException:
        with _transport.operation_errors():
            response = (
                await operation_end_delivery_target_gate_requirement_exception.asyncio_detailed(
                    client=self._api,
                    org_id=org_id,
                    env_id=env_id,
                    target_id=target_id,
                    entry_id=entry_id,
                    exception_id=exception_id,
                    body=body,
                )
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementException, response.parsed)

    async def find_repository_reviews(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        head_sha: None | str | Unset = UNSET,
        pull_request_number: int | None | Unset = UNSET,
    ) -> FoundReviews:
        with _transport.operation_errors():
            response = await operation_find_repository_reviews.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                head_sha=head_sha,
                pull_request_number=pull_request_number,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(FoundReviews, response.parsed)

    async def get_active_security_policy_revision(
        self,
        org_id: UUID,
    ) -> ActiveSecurityPolicy:
        with _transport.operation_errors():
            response = await operation_get_active_security_policy_revision.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ActiveSecurityPolicy, response.parsed)

    async def get_commit_deploy_verifications(
        self,
        org_id: UUID,
        repo_id: UUID,
        commit_sha: str,
    ) -> CommitDeployVerifications:
        with _transport.operation_errors():
            response = await operation_get_commit_deploy_verifications.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                commit_sha=commit_sha,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CommitDeployVerifications, response.parsed)

    async def get_config(
        self,
        org_id: UUID,
        *,
        explain: bool | Unset = False,
    ) -> Configuration:
        with _transport.operation_errors():
            response = await operation_get_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(Configuration, response.parsed)

    async def get_config_with_revision(
        self,
        org_id: UUID,
        *,
        explain: bool | Unset = False,
    ) -> _transport.RevisionResponse[Configuration]:
        with _transport.operation_errors():
            response = await operation_get_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(Configuration, response.parsed), response.headers.get("ETag")
            )

    async def get_configuration_approval(
        self,
        org_id: UUID,
        approval_id: UUID,
    ) -> ConfigurationApproval:
        with _transport.operation_errors():
            response = await operation_get_configuration_approval.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                approval_id=approval_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationApproval, response.parsed)

    async def get_configuration_schema(
        self,
        org_id: UUID,
    ) -> ConfigurationSchema:
        with _transport.operation_errors():
            response = await operation_get_configuration_schema.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationSchema, response.parsed)

    async def get_effective_configuration(
        self,
        org_id: UUID,
        *,
        repository_id: None | Unset | UUID = UNSET,
    ) -> EffectiveConfiguration:
        with _transport.operation_errors():
            response = await operation_get_effective_configuration.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EffectiveConfiguration, response.parsed)

    async def get_enterprise_configuration_schema(
        self,
        enterprise: UUID,
    ) -> ConfigurationSchema:
        with _transport.operation_errors():
            response = await operation_get_enterprise_configuration_schema.asyncio_detailed(
                client=self._api,
                enterprise=enterprise,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationSchema, response.parsed)

    async def get_environment_sync_status(
        self,
        org_id: UUID,
        env_id: UUID,
    ) -> EnvironmentSyncStatusResponse:
        with _transport.operation_errors():
            response = await operation_get_environment_sync_status.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnvironmentSyncStatusResponse, response.parsed)

    async def get_learning_review_md_move(
        self,
        org_id: UUID,
        learning_id: UUID,
        move_id: UUID,
    ) -> LearningReviewMdMove:
        with _transport.operation_errors():
            response = await operation_get_learning_review_md_move.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                learning_id=learning_id,
                move_id=move_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(LearningReviewMdMove, response.parsed)

    async def get_notification_defaults(
        self,
        org_id: UUID,
    ) -> _transport.RevisionResponse[NotificationDefaults]:
        with _transport.operation_errors():
            response = await operation_get_notification_defaults.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(NotificationDefaults, response.parsed), response.headers.get("ETag")
            )

    async def get_notification_google_link(
        self,
        org_id: UUID,
    ) -> NotificationGoogleLinkAvailability:
        with _transport.operation_errors():
            response = await operation_get_notification_google_link.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(NotificationGoogleLinkAvailability, response.parsed)

    async def get_organization(
        self,
        org_id: UUID,
    ) -> OrganizationSummary:
        with _transport.operation_errors():
            response = await operation_get_organization.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationSummary, response.parsed)

    async def get_organization_billing(
        self,
        org_id: UUID,
    ) -> OrganizationBilling:
        with _transport.operation_errors():
            response = await operation_get_organization_billing.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationBilling, response.parsed)

    async def get_organization_memory_file(
        self,
        org_id: UUID,
        *,
        change_sha: None | str | Unset = UNSET,
        history_cursor: None | str | Unset = UNSET,
        path: str,
    ) -> MemoryFileView:
        with _transport.operation_errors():
            response = await operation_get_organization_memory_file.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                change_sha=change_sha,
                history_cursor=history_cursor,
                path=path,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(MemoryFileView, response.parsed)

    async def get_organization_sso_status(
        self,
        org_id: UUID,
    ) -> OrganizationSsoStatus:
        with _transport.operation_errors():
            response = await operation_get_organization_sso_status.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationSsoStatus, response.parsed)

    async def get_personal_notifications(
        self,
    ) -> _transport.RevisionResponse[PersonalNotifications]:
        with _transport.operation_errors():
            response = await operation_get_personal_notifications.asyncio_detailed(
                client=self._api,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalNotifications, response.parsed), response.headers.get("ETag")
            )

    async def get_personal_organization_notifications(
        self,
        org_id: UUID,
    ) -> _transport.RevisionResponse[PersonalNotificationSettings]:
        with _transport.operation_errors():
            response = await operation_get_personal_organization_notifications.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalNotificationSettings, response.parsed), response.headers.get("ETag")
            )

    async def get_personal_service_notices(
        self,
    ) -> _transport.RevisionResponse[PersonalServiceNotices]:
        with _transport.operation_errors():
            response = await operation_get_personal_service_notices.asyncio_detailed(
                client=self._api,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalServiceNotices, response.parsed), response.headers.get("ETag")
            )

    async def get_repo_config(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        explain: bool | Unset = False,
    ) -> Configuration:
        with _transport.operation_errors():
            response = await operation_get_repo_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(Configuration, response.parsed)

    async def get_repo_config_with_revision(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        explain: bool | Unset = False,
    ) -> _transport.RevisionResponse[Configuration]:
        with _transport.operation_errors():
            response = await operation_get_repo_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(Configuration, response.parsed), response.headers.get("ETag")
            )

    async def get_repo_config_by_name(
        self,
        org_id: UUID,
        *,
        explain: bool | Unset = False,
        repository: str,
    ) -> _transport.RevisionResponse[Configuration]:
        with _transport.operation_errors():
            response = await operation_get_repo_config_by_name.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                explain=explain,
                repository=repository,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(Configuration, response.parsed), response.headers.get("ETag")
            )

    async def get_review_rules_applied(
        self,
        org_id: UUID,
        review_id: UUID,
    ) -> ReviewRulesApplied:
        with _transport.operation_errors():
            response = await operation_get_review_rules_applied.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                review_id=review_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewRulesApplied, response.parsed)

    async def get_scan_ticket_authorization(
        self,
        org_id: UUID,
        repo_id: UUID,
    ) -> RepositoryScanTicketAuthorization:
        with _transport.operation_errors():
            response = await operation_get_scan_ticket_authorization.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryScanTicketAuthorization, response.parsed)

    async def grant_delivery_target_gate_requirement_exception(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        entry_id: UUID,
        *,
        body: GrantGateRequirementException,
    ) -> GateRequirementException:
        with _transport.operation_errors():
            response = (
                await operation_grant_delivery_target_gate_requirement_exception.asyncio_detailed(
                    client=self._api,
                    org_id=org_id,
                    env_id=env_id,
                    target_id=target_id,
                    entry_id=entry_id,
                    body=body,
                )
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementException, response.parsed)

    async def issue_sso_domain_challenge(
        self,
        org_id: UUID,
        *,
        body: IssueSsoDomainChallenge,
    ) -> SsoDomainChallenge:
        with _transport.operation_errors():
            response = await operation_issue_sso_domain_challenge.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SsoDomainChallenge, response.parsed)

    async def list_agent_identities(
        self,
        org_id: UUID,
    ) -> AgentIdentities:
        with _transport.operation_errors():
            response = await operation_list_agent_identities.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AgentIdentities, response.parsed)

    async def list_agent_vendor_connections(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> AgentVendorConnectionPage:
        with _transport.operation_errors():
            response = await operation_list_agent_vendor_connections.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AgentVendorConnectionPage, response.parsed)

    async def list_automatic_fix_rules(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> AutomaticFixRulePage:
        with _transport.operation_errors():
            response = await operation_list_automatic_fix_rules.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AutomaticFixRulePage, response.parsed)

    async def list_azure_monitor_intakes(
        self,
        org_id: UUID,
        connection_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> AzureMonitorIntakePage:
        with _transport.operation_errors():
            response = await operation_list_azure_monitor_intakes.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                connection_id=connection_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AzureMonitorIntakePage, response.parsed)

    async def list_cloud_monitoring_intakes(
        self,
        org_id: UUID,
        connection_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> CloudMonitoringIntakePage:
        with _transport.operation_errors():
            response = await operation_list_cloud_monitoring_intakes.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                connection_id=connection_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CloudMonitoringIntakePage, response.parsed)

    async def list_configuration_operations(
        self,
        org_id: UUID,
        *,
        agent_access: Literal["apply"]
        | Literal["approval"]
        | Literal["console_only"]
        | None
        | Unset = UNSET,
        area: None | str | Unset = UNSET,
        subject: None | str | Unset = UNSET,
    ) -> ConfigurationOperationList:
        with _transport.operation_errors():
            response = await operation_list_configuration_operations.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                agent_access=agent_access,
                area=area,
                subject=subject,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationOperationList, response.parsed)

    async def list_customer_mcp_servers(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> CustomerMcpServerPage:
        with _transport.operation_errors():
            response = await operation_list_customer_mcp_servers.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CustomerMcpServerPage, response.parsed)

    async def list_enterprise_organizations(
        self,
        enterprise_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> EnterpriseOrganizationPage:
        with _transport.operation_errors():
            response = await operation_list_enterprise_organizations.asyncio_detailed(
                client=self._api,
                enterprise_id=enterprise_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseOrganizationPage, response.parsed)

    async def list_enterprise_rules(
        self,
        enterprise: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> EnterpriseRulePage:
        with _transport.operation_errors():
            response = await operation_list_enterprise_rules.asyncio_detailed(
                client=self._api,
                enterprise=enterprise,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseRulePage, response.parsed)

    async def list_environments(
        self,
        org_id: UUID,
    ) -> EnvironmentListResponse:
        with _transport.operation_errors():
            response = await operation_list_environments.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnvironmentListResponse, response.parsed)

    async def list_inherited_enterprise_rules(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> InheritedRulePage:
        with _transport.operation_errors():
            response = await operation_list_inherited_enterprise_rules.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(InheritedRulePage, response.parsed)

    async def list_learnings(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
        repository_id: None | Unset | UUID = UNSET,
        status: Literal["proposed"] | None | Unset = UNSET,
    ) -> LearningPage:
        with _transport.operation_errors():
            response = await operation_list_learnings.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
                repository_id=repository_id,
                status=status,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(LearningPage, response.parsed)

    async def list_my_subscriptions(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> PersonalSubscriptionPage:
        with _transport.operation_errors():
            response = await operation_list_my_subscriptions.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PersonalSubscriptionPage, response.parsed)

    async def list_notification_email_domains(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> NotificationEmailDomainPage:
        with _transport.operation_errors():
            response = await operation_list_notification_email_domains.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(NotificationEmailDomainPage, response.parsed)

    async def list_organization_api_keys(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> OrganizationApiKeyPage:
        with _transport.operation_errors():
            response = await operation_list_organization_api_keys.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationApiKeyPage, response.parsed)

    async def list_organization_configuration_repositories(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
        reviewed: bool | None | Unset = UNSET,
        search: None | str | Unset = UNSET,
    ) -> RepositoryListPage:
        with _transport.operation_errors():
            response = (
                await operation_list_organization_configuration_repositories.asyncio_detailed(
                    client=self._api,
                    org_id=org_id,
                    cursor=cursor,
                    limit=limit,
                    reviewed=reviewed,
                    search=search,
                )
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryListPage, response.parsed)

    async def list_organization_connections(
        self,
        org_id: UUID,
    ) -> OrganizationConnections:
        with _transport.operation_errors():
            response = await operation_list_organization_connections.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationConnections, response.parsed)

    async def list_organization_members(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> OrganizationMemberPage:
        with _transport.operation_errors():
            response = await operation_list_organization_members.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationMemberPage, response.parsed)

    async def list_organization_memory(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        repository_id: None | Unset | UUID = UNSET,
    ) -> MemoryTree:
        with _transport.operation_errors():
            response = await operation_list_organization_memory.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(MemoryTree, response.parsed)

    async def list_organization_roles(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> CustomOrganizationRolePage:
        with _transport.operation_errors():
            response = await operation_list_organization_roles.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CustomOrganizationRolePage, response.parsed)

    async def list_organization_rules(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> OrganizationRulePage:
        with _transport.operation_errors():
            response = await operation_list_organization_rules.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationRulePage, response.parsed)

    async def list_postgres_catalog_bindings(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> PostgresCatalogBindingPage:
        with _transport.operation_errors():
            response = await operation_list_postgres_catalog_bindings.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PostgresCatalogBindingPage, response.parsed)

    async def list_rechecks(
        self,
        org_id: UUID,
        *,
        id: UUID,
        subject: Literal["evidence"] | Literal["finding"] | Literal["fix"],
    ) -> RecheckList:
        with _transport.operation_errors():
            response = await operation_list_rechecks.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                id=id,
                subject=subject,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RecheckList, response.parsed)

    async def list_repository_clusters(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> RepositoryClusterPage:
        with _transport.operation_errors():
            response = await operation_list_repository_clusters.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryClusterPage, response.parsed)

    async def list_repository_configuration_overrides(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        key: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> RepositoryConfigurationOverrides:
        with _transport.operation_errors():
            response = await operation_list_repository_configuration_overrides.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                key=key,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryConfigurationOverrides, response.parsed)

    async def list_review_candidates(
        self,
        org_id: UUID,
        *,
        search: None | str | Unset = UNSET,
    ) -> ReviewCandidates:
        with _transport.operation_errors():
            response = await operation_list_review_candidates.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                search=search,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewCandidates, response.parsed)

    async def list_scan_ticket_destinations(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> ScanTicketDestinationPage:
        with _transport.operation_errors():
            response = await operation_list_scan_ticket_destinations.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScanTicketDestinationPage, response.parsed)

    async def list_scim_tokens(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> ScimTokenPage:
        with _transport.operation_errors():
            response = await operation_list_scim_tokens.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScimTokenPage, response.parsed)

    async def list_service_accounts(
        self,
        org_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> ServiceAccountInventoryPage:
        with _transport.operation_errors():
            response = await operation_list_service_accounts.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ServiceAccountInventoryPage, response.parsed)

    async def patch_config(
        self,
        org_id: UUID,
        *,
        body: ConfigurationPatch,
        idempotency_key: UUID,
        if_match: str,
    ) -> _transport.RevisionResponse[ConfigurationApplyReceipt]:
        with _transport.operation_errors():
            response = await operation_patch_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                idempotency_key=idempotency_key,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(ConfigurationApplyReceipt, response.parsed), response.headers.get("ETag")
            )

    async def patch_notification_defaults(
        self,
        org_id: UUID,
        *,
        body: NotificationDefaultPatch,
        if_match: str,
        idempotency_key: str,
    ) -> _transport.RevisionResponse[NotificationDefaults]:
        with _transport.operation_errors():
            response = await operation_patch_notification_defaults.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                if_match=if_match,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(NotificationDefaults, response.parsed), response.headers.get("ETag")
            )

    async def patch_repo_config(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ConfigurationPatch,
        idempotency_key: UUID,
        if_match: str,
    ) -> _transport.RevisionResponse[ConfigurationApplyReceipt]:
        with _transport.operation_errors():
            response = await operation_patch_repo_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
                idempotency_key=idempotency_key,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(ConfigurationApplyReceipt, response.parsed), response.headers.get("ETag")
            )

    async def plan_configuration(
        self,
        org_id: UUID,
        *,
        body: ConfigurationPlanRequest,
        repository_id: None | Unset | UUID = UNSET,
    ) -> ConfigurationPlan:
        with _transport.operation_errors():
            response = await operation_plan_configuration.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationPlan, response.parsed)

    async def plan_enterprise_configuration(
        self,
        enterprise_id: UUID,
        *,
        body: EnterpriseConfigurationPlanRequest,
    ) -> EnterpriseConfigurationPlan:
        with _transport.operation_errors():
            response = await operation_plan_enterprise_configuration.asyncio_detailed(
                client=self._api,
                enterprise_id=enterprise_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseConfigurationPlan, response.parsed)

    async def plan_organization_configuration(
        self,
        org_id: UUID,
        *,
        body: ConfigurationPlanRequest,
    ) -> ConfigurationPlan:
        with _transport.operation_errors():
            response = await operation_plan_organization_configuration.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationPlan, response.parsed)

    async def plan_repository_configuration(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ConfigurationPlanRequest,
    ) -> ConfigurationPlan:
        with _transport.operation_errors():
            response = await operation_plan_repository_configuration.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationPlan, response.parsed)

    async def propose_configuration_change(
        self,
        org_id: UUID,
        *,
        body: ProposeChange,
    ) -> ConfigurationChangeProposal:
        with _transport.operation_errors():
            response = await operation_propose_configuration_change.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationChangeProposal, response.parsed)

    async def put_my_subscription(
        self,
        org_id: UUID,
        subject: str,
        *,
        body: PersonalSubscriptionUpdate,
        if_match: str | Unset = UNSET,
        if_none_match: str | Unset = UNSET,
    ) -> _transport.RevisionResponse[PersonalSubscription]:
        with _transport.operation_errors():
            response = await operation_put_my_subscription.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                subject=subject,
                body=body,
                if_match=if_match,
                if_none_match=if_none_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalSubscription, response.parsed), response.headers.get("ETag")
            )

    async def put_organization_premerge_check(
        self,
        org_id: UUID,
        slug: str,
        *,
        body: UpdatePremergeCheck,
    ) -> PremergeCheck:
        with _transport.operation_errors():
            response = await operation_put_organization_premerge_check.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                slug=slug,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PremergeCheck, response.parsed)

    async def put_organization_secret(
        self,
        org_id: UUID,
        name: str,
        *,
        body: SecretValue,
    ) -> StoredSecret:
        with _transport.operation_errors():
            response = await operation_put_organization_secret.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                name=name,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(StoredSecret, response.parsed)

    async def put_repository_premerge_check(
        self,
        org_id: UUID,
        repo_id: UUID,
        slug: str,
        *,
        body: UpdatePremergeCheck,
    ) -> PremergeCheck:
        with _transport.operation_errors():
            response = await operation_put_repository_premerge_check.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                slug=slug,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(PremergeCheck, response.parsed)

    async def read_enterprise_approval(
        self,
        enterprise: UUID,
        approval_id: UUID,
    ) -> EnterpriseConfigurationApproval:
        with _transport.operation_errors():
            response = await operation_read_enterprise_approval.asyncio_detailed(
                client=self._api,
                enterprise=enterprise,
                approval_id=approval_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseConfigurationApproval, response.parsed)

    async def read_enterprise_config(
        self,
        enterprise: UUID,
        *,
        explain: bool | Unset = False,
    ) -> _transport.RevisionResponse[EnterpriseConfiguration]:
        with _transport.operation_errors():
            response = await operation_read_enterprise_config.asyncio_detailed(
                client=self._api,
                enterprise=enterprise,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(EnterpriseConfiguration, response.parsed), response.headers.get("ETag")
            )

    async def read_enterprise_rule(
        self,
        enterprise: UUID,
        name: str,
    ) -> _transport.RevisionResponse[EnterpriseRule]:
        with _transport.operation_errors():
            response = await operation_read_enterprise_rule.asyncio_detailed(
                client=self._api,
                enterprise=enterprise,
                name=name,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(EnterpriseRule, response.parsed), response.headers.get("ETag")
            )

    async def read_organization_rule(
        self,
        org_id: UUID,
        name: str,
    ) -> _transport.RevisionResponse[OrganizationRule]:
        with _transport.operation_errors():
            response = await operation_read_organization_rule.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                name=name,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(OrganizationRule, response.parsed), response.headers.get("ETag")
            )

    async def read_organization_status(
        self,
        org_id: UUID,
    ) -> OrganizationSetupStatus:
        with _transport.operation_errors():
            response = await operation_read_organization_status.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(OrganizationSetupStatus, response.parsed)

    async def remove_organization_resource(
        self,
        org_id: UUID,
        kind: ResourceKind,
        resource_id: UUID,
        *,
        body: RemoveRequest,
    ) -> ResourceRemoved:
        with _transport.operation_errors():
            response = await operation_remove_organization_resource.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                kind=kind,
                resource_id=resource_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ResourceRemoved, response.parsed)

    async def rename_aws_connection(
        self,
        org_id: UUID,
        connection_id: UUID,
        *,
        body: AwsConnectionRename,
        if_match: str,
        idempotency_key: UUID,
    ) -> _transport.RevisionResponse[AwsConnectionRenameReceipt]:
        with _transport.operation_errors():
            response = await operation_rename_aws_connection.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                connection_id=connection_id,
                body=body,
                if_match=if_match,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(AwsConnectionRenameReceipt, response.parsed), response.headers.get("ETag")
            )

    async def replace_alarm_watch(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: AlarmWatchRequest,
    ) -> AlarmWatchView:
        with _transport.operation_errors():
            response = await operation_replace_alarm_watch.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AlarmWatchView, response.parsed)

    async def replace_config(
        self,
        org_id: UUID,
        *,
        body: ConfigurationReplacement,
        idempotency_key: UUID,
        if_match: str,
    ) -> _transport.RevisionResponse[ConfigurationApplyReceipt]:
        with _transport.operation_errors():
            response = await operation_replace_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                idempotency_key=idempotency_key,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(ConfigurationApplyReceipt, response.parsed), response.headers.get("ETag")
            )

    async def replace_deploy_verification_signals(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: DeploySignalsRequest,
    ) -> DeploySignalsResponse:
        with _transport.operation_errors():
            response = await operation_replace_deploy_verification_signals.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(DeploySignalsResponse, response.parsed)

    async def replace_repo_config(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ConfigurationReplacement,
        idempotency_key: UUID,
        if_match: str,
    ) -> _transport.RevisionResponse[ConfigurationApplyReceipt]:
        with _transport.operation_errors():
            response = await operation_replace_repo_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
                idempotency_key=idempotency_key,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(ConfigurationApplyReceipt, response.parsed), response.headers.get("ETag")
            )

    async def request_learning_decision_handoff(
        self,
        org_id: UUID,
        learning_id: UUID,
        *,
        body: LearningDecisionRequest,
    ) -> LearningDecisionHandoff:
        with _transport.operation_errors():
            response = await operation_request_learning_decision_handoff.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                learning_id=learning_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(LearningDecisionHandoff, response.parsed)

    async def request_pull_review(
        self,
        org_id: UUID,
        repo_id: UUID,
        number: int,
        *,
        body: RunNowRequest | Unset = UNSET,
    ) -> RunNowResponse:
        with _transport.operation_errors():
            response = await operation_request_pull_review.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                number=number,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RunNowResponse, response.parsed)

    async def request_recheck(
        self,
        org_id: UUID,
        *,
        body: RecheckRequest,
    ) -> RecheckResult:
        with _transport.operation_errors():
            response = await operation_request_recheck.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RecheckResult, response.parsed)

    async def request_scan(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ScanRequestBody,
    ) -> ScanResponse:
        with _transport.operation_errors():
            response = await operation_request_scan.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScanResponse, response.parsed)

    async def resolve_source_repository(
        self,
        org_id: UUID,
        *,
        full_name: None | str | Unset = UNSET,
        host: None | str | Unset = UNSET,
        object_id: None | str | Unset = UNSET,
        provider: None | SourceProvider | Unset = UNSET,
        repository_id: None | Unset | UUID = UNSET,
    ) -> RepositoryAddress:
        with _transport.operation_errors():
            response = await operation_resolve_source_repository.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                full_name=full_name,
                host=host,
                object_id=object_id,
                provider=provider,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryAddress, response.parsed)

    async def revoke_automatic_fix_rule(
        self,
        org_id: UUID,
        rule_id: UUID,
    ) -> RevokedAutomaticFixRule:
        with _transport.operation_errors():
            response = await operation_revoke_automatic_fix_rule.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                rule_id=rule_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RevokedAutomaticFixRule, response.parsed)

    async def revoke_scan_ticket_authorization(
        self,
        org_id: UUID,
        repo_id: UUID,
    ) -> RevokedScanTicketAuthorization:
        with _transport.operation_errors():
            response = await operation_revoke_scan_ticket_authorization.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RevokedScanTicketAuthorization, response.parsed)

    async def revoke_scim_token(
        self,
        org_id: UUID,
        token_id: UUID,
    ) -> ScimTokenRevoked:
        with _transport.operation_errors():
            response = await operation_revoke_scim_token.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                token_id=token_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScimTokenRevoked, response.parsed)

    async def set_delivery_target_gate_requirement_policy(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        kind: GateRequirementKind,
        *,
        body: SetGateRequirementPolicy,
    ) -> GateRequirementPolicy:
        with _transport.operation_errors():
            response = await operation_set_delivery_target_gate_requirement_policy.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                target_id=target_id,
                kind=kind,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementPolicy, response.parsed)

    async def set_existing_problem_channel(
        self,
        org_id: UUID,
        *,
        body: ExistingProblemChannelUpdate,
    ) -> ExistingProblemChannelView:
        with _transport.operation_errors():
            response = await operation_set_existing_problem_channel.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ExistingProblemChannelView, response.parsed)

    async def set_investigations_channel(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: InvestigationsChannelUpdate,
    ) -> InvestigationsChannelView:
        with _transport.operation_errors():
            response = await operation_set_investigations_channel.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(InvestigationsChannelView, response.parsed)

    async def set_organization_secret(
        self,
        org_id: UUID,
        name: str,
        *,
        body: SecretValue,
    ) -> StoredSecret:
        with _transport.operation_errors():
            response = await operation_set_organization_secret.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                name=name,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(StoredSecret, response.parsed)

    async def start_my_notification_google_link(
        self,
        org_id: UUID,
    ) -> NotificationGoogleConsent:
        with _transport.operation_errors():
            response = await operation_start_my_notification_google_link.asyncio_detailed(
                client=self._api,
                org_id=org_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(NotificationGoogleConsent, response.parsed)

    async def update_audit_cadence(
        self,
        org_id: UUID,
        cadence_id: UUID,
        *,
        body: AuditCadenceConfig,
    ) -> AuditCadenceMutationView:
        with _transport.operation_errors():
            response = await operation_update_audit_cadence.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cadence_id=cadence_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(AuditCadenceMutationView, response.parsed)

    async def update_automatic_fix_rule(
        self,
        org_id: UUID,
        *,
        body: FixRuleUpdate,
    ) -> FixRule:
        with _transport.operation_errors():
            response = await operation_update_automatic_fix_rule.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(FixRule, response.parsed)

    async def update_environment_review_focus(
        self,
        org_id: UUID,
        env_id: UUID,
        *,
        body: ReviewFocus,
    ) -> ReviewFocus:
        with _transport.operation_errors():
            response = await operation_update_environment_review_focus.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ReviewFocus, response.parsed)

    async def update_personal_notifications(
        self,
        *,
        body: PersonalNotificationsUpdate,
        if_match: str,
    ) -> _transport.RevisionResponse[PersonalNotifications]:
        with _transport.operation_errors():
            response = await operation_update_personal_notifications.asyncio_detailed(
                client=self._api,
                body=body,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalNotifications, response.parsed), response.headers.get("ETag")
            )

    async def update_personal_organization_notifications(
        self,
        org_id: UUID,
        *,
        body: PersonalNotificationEmailPatch | PersonalNotificationPatchType0,
        if_match: str,
        idempotency_key: UUID,
    ) -> _transport.RevisionResponse[PersonalNotificationRevision]:
        with _transport.operation_errors():
            response = await operation_update_personal_organization_notifications.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                if_match=if_match,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalNotificationRevision, response.parsed), response.headers.get("ETag")
            )

    async def update_personal_service_notices(
        self,
        *,
        body: PersonalServiceNoticesUpdate,
        if_match: str,
    ) -> _transport.RevisionResponse[PersonalServiceNotices]:
        with _transport.operation_errors():
            response = await operation_update_personal_service_notices.asyncio_detailed(
                client=self._api,
                body=body,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(PersonalServiceNotices, response.parsed), response.headers.get("ETag")
            )

    async def update_postgres_catalog_binding(
        self,
        org_id: UUID,
        env_id: UUID,
        binding_id: UUID,
        *,
        body: PostgresCatalogBindingSettings,
        if_match: str,
    ) -> RevisionedPostgresCatalogBinding:
        with _transport.operation_errors():
            response = await operation_update_postgres_catalog_binding.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                binding_id=binding_id,
                body=body,
                if_match=if_match,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RevisionedPostgresCatalogBinding, response.parsed)

    async def update_repository_cluster(
        self,
        org_id: UUID,
        cluster_id: UUID,
        *,
        body: UpdateCluster,
    ) -> ClusterRevisionRef:
        with _transport.operation_errors():
            response = await operation_update_repository_cluster.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                cluster_id=cluster_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ClusterRevisionRef, response.parsed)

    async def update_repository_history_context(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: HistoryContextUpdate,
    ) -> HistoryContextView:
        with _transport.operation_errors():
            response = await operation_update_repository_history_context.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(HistoryContextView, response.parsed)

    async def update_repository_scorecard_preferences(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ScorecardPreferences
        | ScorecardPreferencesUpdateType1
        | ScorecardPreferencesUpdateType2,
    ) -> ScorecardPreferences:
        with _transport.operation_errors():
            response = await operation_update_repository_scorecard_preferences.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScorecardPreferences, response.parsed)

    async def update_review_rule(
        self,
        org_id: UUID,
        rule_id: UUID,
        *,
        body: UpdateReviewRule,
    ) -> RuleDefinitionView:
        with _transport.operation_errors():
            response = await operation_update_review_rule.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                rule_id=rule_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RuleDefinitionView, response.parsed)

    async def update_scan_ticket_destination(
        self,
        org_id: UUID,
        destination_id: UUID,
        *,
        body: TicketDestinationSettings,
    ) -> TicketDestination:
        with _transport.operation_errors():
            response = await operation_update_scan_ticket_destination.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                destination_id=destination_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(TicketDestination, response.parsed)

    async def update_spend_limit(
        self,
        org_id: UUID,
        *,
        body: SpendLimitUpdate,
    ) -> SpendLimitsView:
        with _transport.operation_errors():
            response = await operation_update_spend_limit.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(SpendLimitsView, response.parsed)

    async def validate_named_repo_config(
        self,
        org_id: UUID,
        *,
        body: ValidateRepositoryConfiguration,
        full_name: str,
        host: None | str | Unset = UNSET,
        provider: None | SourceProvider | Unset = UNSET,
    ) -> RepositoryFileValidation:
        with _transport.operation_errors():
            response = await operation_validate_named_repo_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                full_name=full_name,
                host=host,
                provider=provider,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryFileValidation, response.parsed)

    async def validate_repo_config(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ValidateRepositoryConfiguration,
    ) -> RepositoryFileValidation:
        with _transport.operation_errors():
            response = await operation_validate_repo_config.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryFileValidation, response.parsed)

    async def verify_connection(
        self,
        org_id: UUID,
        *,
        body: VerifyConnectionRequest,
        idempotency_key: UUID,
    ) -> ApprovedVerificationType0 | ApprovedVerificationType1 | ApprovedVerificationType2:
        with _transport.operation_errors():
            response = await operation_verify_connection.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                body=body,
                idempotency_key=idempotency_key,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(
                ApprovedVerificationType0 | ApprovedVerificationType1 | ApprovedVerificationType2,
                response.parsed,
            )

    async def withdraw_delivery_target_gate_requirement(
        self,
        org_id: UUID,
        env_id: UUID,
        target_id: UUID,
        entry_id: UUID,
    ) -> GateRequirementEntry:
        with _transport.operation_errors():
            response = await operation_withdraw_delivery_target_gate_requirement.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                env_id=env_id,
                target_id=target_id,
                entry_id=entry_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(GateRequirementEntry, response.parsed)
