import { SessionGate } from '../features/auth/SessionGate';
import { Navigate, Route, Routes } from 'react-router-dom';

// Public marketing site
import PublicLayout from '../layouts/PublicLayout';
import HomePage from '../features/public-site/pages/HomePage';
import PlatformPage from '../features/platform/pages/PlatformPage';
import ResearchPage from '../features/research/ResearchPage';
import PrivacyPage from '../features/privacy/PrivacyPage';

// Auth + account-request flow
import SignInPage from '../features/auth/pages/SignInPage';
import NoticePage from '../features/auth/pages/NoticePage';
import { AccountHelpPage, ForgotPasswordPage } from '../features/auth/pages/ForgotPasswordPage';
import RequestAccessPage from '../features/onboarding/RequestAccessPage';
import RequestSubmittedPage from '../features/onboarding/RequestSubmittedPage';
import PendingApprovalPage from '../features/onboarding/PendingApprovalPage';
import AccessApprovedPage from '../features/onboarding/AccessApprovedPage';
import SetPasswordPage from '../features/onboarding/SetPasswordPage';
import EmailVerificationPage from '../features/onboarding/EmailVerificationPage';

// Onboarding tour (pixel-exact screenshot walkthrough)
import { OnboardingPage } from '../features/onboarding/pages/OnboardingPage';

// Platform workspace (pixel-exact screenshot pages)
import { DashboardPage } from '../features/platform/pages/DashboardPage';
import { EvidenceSourcesPage } from '../features/platform/pages/EvidenceSourcesPage';
import { EvidenceSourceReleasesPage } from '../features/platform/pages/EvidenceSourceReleasesPage';
import { EvidenceSourceRecordDetailPage } from '../features/platform/pages/EvidenceSourceRecordDetailPage';
import { EvidenceAstObservationsPage } from '../features/platform/pages/EvidenceAstObservationsPage';
import { EvidenceAstObservationDetailPage } from '../features/platform/pages/EvidenceAstObservationDetailPage';
import { GenomeExplorerPage } from '../features/platform/pages/GenomeExplorerPage';
import { GenomeDetailsPage } from '../features/platform/pages/GenomeDetailsPage';
import { IdentityInvestigationPage } from '../features/platform/pages/IdentityInvestigationPage';
import { IdentityInvestigationWorkspacePage } from '../features/platform/pages/IdentityInvestigationWorkspacePage';
import { ResearchAnalyticsOverviewPage } from '../features/platform/pages/ResearchAnalyticsOverviewPage';
import { ResearchAnalyticsAstDistributionPage } from '../features/platform/pages/ResearchAnalyticsAstDistributionPage';
import { ResearchAnalyticsDataQualityPage } from '../features/platform/pages/ResearchAnalyticsDataQualityPage';
import { ResearchCasesListPage } from '../features/platform/pages/ResearchCasesListPage';
import { ResearchCaseNewPage } from '../features/platform/pages/ResearchCaseNewPage';
import { ResearchCaseOverviewPage } from '../features/platform/pages/ResearchCaseOverviewPage';
import { ResearchCaseEvidencePage } from '../features/platform/pages/ResearchCaseEvidencePage';
import { ResearchCaseEligibilityPage } from '../features/platform/pages/ResearchCaseEligibilityPage';
import { ResearchCaseComparisonPage } from '../features/platform/pages/ResearchCaseComparisonPage';
import { ResearchCaseMembersPage } from '../features/platform/pages/ResearchCaseMembersPage';
import { ResearchCaseArchivePage } from '../features/platform/pages/ResearchCaseArchivePage';
import { ResearchCaseEditPage } from '../features/platform/pages/ResearchCaseEditPage';
import { ResearchDisputesListPage } from '../features/platform/pages/ResearchDisputesListPage';
import { ResearchDisputeNewPage } from '../features/platform/pages/ResearchDisputeNewPage';
import { ResearchNotesEmptyPage } from '../features/platform/pages/ResearchNotesEmptyPage';
import { ResearchNotesSamplePage } from '../features/platform/pages/ResearchNotesSamplePage';
import { ResearchNoteNewPage } from '../features/platform/pages/ResearchNoteNewPage';
import { ResearchNoteDetailPage } from '../features/platform/pages/ResearchNoteDetailPage';
import { ResearchNoteRevisePage } from '../features/platform/pages/ResearchNoteRevisePage';
import { ResearchReportsListPage } from '../features/platform/pages/ResearchReportsListPage';
import { ResearchReportDetailPage } from '../features/platform/pages/ResearchReportDetailPage';
import { ResearchReportCreatePage } from '../features/platform/pages/ResearchReportCreatePage';
import { ResearchReportDisclosureAssessmentPage } from '../features/platform/pages/ResearchReportDisclosureAssessmentPage';
import { EvidenceDetachPage } from '../features/platform/pages/EvidenceDetachPage';
import { MemberRemovePage } from '../features/platform/pages/MemberRemovePage';
import { MemberManageRolePage } from '../features/platform/pages/MemberManageRolePage';
import { MemberAddPage } from '../features/platform/pages/MemberAddPage';
import { AuditEventsPage } from '../features/platform/pages/AuditEventsPage';
import { AccountProfilePage } from '../features/platform/pages/AccountProfilePage';

export function App() {
  return (
    <Routes>
      {/* Public marketing site */}
      <Route element={<PublicLayout />}>
        <Route path="/" element={<HomePage />} />
        <Route path="/platform" element={<PlatformPage />} />
        <Route path="/research" element={<ResearchPage />} />
        <Route path="/privacy-security" element={<PrivacyPage />} />
      </Route>

      {/* Authentication + request-access flow */}
      <Route path="/login" element={<SignInPage />} />
      <Route path="/sign-in" element={<Navigate to="/login" replace />} />
      <Route path="/account-help" element={<AccountHelpPage />} />
      <Route path="/forgot-password" element={<ForgotPasswordPage />} />
      <Route path="/request-access" element={<RequestAccessPage />} />
      <Route path="/request-access/submitted" element={<RequestSubmittedPage />} />
      <Route path="/request-access/pending" element={<PendingApprovalPage />} />
      <Route path="/request-access/approved" element={<AccessApprovedPage />} />
      <Route path="/set-password" element={<SetPasswordPage />} />
      <Route path="/verify-email" element={<EmailVerificationPage />} />

      {/* Onboarding tour (pixel-exact screenshot walkthrough) */}
      <Route path="/onboarding" element={<Navigate to="/onboarding/1" replace />} />
      <Route path="/onboarding/:stepIndex" element={<OnboardingPage />} />

      {/* Research platform workspace (pixel-exact screenshot pages) */}
      <Route element={<SessionGate />}>
      <Route path="/dashboard" element={<DashboardPage />} />

      <Route path="/evidence/sources" element={<EvidenceSourcesPage />} />
      <Route path="/evidence/source-releases" element={<EvidenceSourceReleasesPage />} />
      <Route path="/evidence/source-records" element={<EvidenceSourceRecordDetailPage />} />
      <Route path="/evidence/ast-observations" element={<EvidenceAstObservationsPage />} />
      <Route path="/evidence/ast-observations/detail" element={<EvidenceAstObservationDetailPage />} />

      <Route path="/genome-explorer" element={<GenomeExplorerPage />} />
      <Route path="/genome-explorer/details" element={<GenomeDetailsPage />} />

      <Route path="/identity-investigation" element={<IdentityInvestigationPage />} />
      <Route path="/identity-investigation/workspace" element={<IdentityInvestigationWorkspacePage />} />

      <Route path="/research-analytics" element={<ResearchAnalyticsOverviewPage />} />
      <Route path="/research-analytics/ast-distribution" element={<ResearchAnalyticsAstDistributionPage />} />
      <Route path="/research-analytics/data-quality" element={<ResearchAnalyticsDataQualityPage />} />

      <Route path="/research-cases" element={<ResearchCasesListPage />} />
      <Route path="/research-cases/new" element={<ResearchCaseNewPage />} />
      <Route path="/research-cases/overview" element={<ResearchCaseOverviewPage />} />
      <Route path="/research-cases/evidence" element={<ResearchCaseEvidencePage />} />
      <Route path="/research-cases/evidence/detach" element={<EvidenceDetachPage />} />
      <Route path="/research-cases/eligibility" element={<ResearchCaseEligibilityPage />} />
      <Route path="/research-cases/comparison" element={<ResearchCaseComparisonPage />} />
      <Route path="/research-cases/members" element={<ResearchCaseMembersPage />} />
      <Route path="/research-cases/members/remove" element={<MemberRemovePage />} />
      <Route path="/research-cases/members/manage" element={<MemberManageRolePage />} />
      <Route path="/research-cases/members/add" element={<MemberAddPage />} />
      <Route path="/research-cases/disputes" element={<ResearchDisputesListPage />} />
      <Route path="/research-cases/disputes/new" element={<ResearchDisputeNewPage />} />
      <Route path="/research-cases/notes" element={<ResearchNotesEmptyPage />} />
      <Route path="/research-cases/notes/sample" element={<ResearchNotesSamplePage />} />
      <Route path="/research-cases/notes/new" element={<ResearchNoteNewPage />} />
      <Route path="/research-cases/notes/detail" element={<ResearchNoteDetailPage />} />
      <Route path="/research-cases/notes/revise" element={<ResearchNoteRevisePage />} />
      <Route path="/research-cases/reports" element={<ResearchReportsListPage />} />
      <Route path="/research-cases/reports/sample" element={<ResearchReportDetailPage />} />
      <Route path="/research-cases/reports/create" element={<ResearchReportCreatePage />} />
      <Route path="/research-cases/reports/disclosure" element={<ResearchReportDisclosureAssessmentPage />} />
      <Route path="/research-cases/archive" element={<ResearchCaseArchivePage />} />
      <Route path="/research-cases/edit" element={<ResearchCaseEditPage />} />

      <Route path="/audit-events" element={<AuditEventsPage />} />
      <Route path="/account-profile" element={<AccountProfilePage />} />

      </Route>
      {/* Real 404 for everything else */}
      <Route path="*" element={<NoticePage kind="notFound" />} />
    </Routes>
  );
}

