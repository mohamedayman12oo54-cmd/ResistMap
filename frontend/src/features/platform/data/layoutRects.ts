import type { Rect } from '../../onboarding/components/HotspotLayer';

/**
 * All of these pages share one consistent app shell (sidebar, header, breadcrumb,
 * workspace tab bar) baked into every screenshot. The rects below were measured
 * directly against the 1670x941 reference canvas and are reused across every page
 * that shares that piece of the layout.
 */

export const SIDEBAR_RECTS: Record<string, Rect> = {
  dashboard: { left: 15, top: 135, width: 290, height: 55 },
  evidenceExplorer: { left: 15, top: 205, width: 290, height: 60 },
  genomeExplorer: { left: 15, top: 280, width: 290, height: 55 },
  identityInvestigation: { left: 15, top: 348, width: 290, height: 55 },
  researchCases: { left: 15, top: 415, width: 290, height: 55 },
  researchAnalytics: { left: 15, top: 488, width: 290, height: 55 },
  auditEvents: { left: 15, top: 553, width: 290, height: 55 },
  signOut: { left: 15, top: 808, width: 275, height: 58 },
};

// Top-right "Research User / Admin User" account menu — identical position on
// every screenshot in the project.
export const ACCOUNT_MENU_RECT: Rect = { left: 1390, top: 18, width: 225, height: 50 };

export const BACK_BUTTON_RECT: Rect = { left: 330, top: 283, width: 335, height: 62 };

// The smaller "Back to X" pill used on single-page screens without the
// 8-tab workspace bar (e.g. Genome Details).
export const SMALL_BACK_BUTTON_RECT: Rect = { left: 340, top: 303, width: 290, height: 42 };

// Research Analytics top tab bar (Overview / AST Distribution / Data Quality
// Distribution), measured per-page since the active tab's pill width differs
// slightly across the three screenshots — rects below are generous enough to
// cover all three.
export const RESEARCH_ANALYTICS_TAB_RECTS: Rect[] = [
  { left: 340, top: 305, width: 165, height: 45 }, // Overview
  { left: 565, top: 305, width: 260, height: 45 }, // AST Distribution
  { left: 905, top: 305, width: 310, height: 45 }, // Data Quality Distribution
];

// Research Cases workspace tab bar (Overview / Evidence / Members / Eligibility /
// Comparison / Notes / Disputes / Reports) — identical position on every
// workspace page, only the active tab's fill differs (already baked into image).
export const WORKSPACE_TAB_RECTS: Rect[] = [
  { left: 340, top: 355, width: 165, height: 55 }, // Overview
  { left: 510, top: 355, width: 150, height: 55 }, // Evidence
  { left: 665, top: 355, width: 150, height: 55 }, // Members
  { left: 820, top: 355, width: 170, height: 55 }, // Eligibility
  { left: 995, top: 355, width: 180, height: 55 }, // Comparison
  { left: 1180, top: 355, width: 145, height: 55 }, // Notes
  { left: 1330, top: 355, width: 165, height: 55 }, // Disputes
  { left: 1500, top: 355, width: 150, height: 55 }, // Reports
];

export const EVIDENCE_TAB_RECTS: Rect[] = [
  { left: 340, top: 340, width: 230, height: 55 }, // Sources
  { left: 605, top: 340, width: 315, height: 55 }, // Source Releases
  { left: 975, top: 340, width: 300, height: 55 }, // Source Records
  { left: 1305, top: 340, width: 340, height: 55 }, // AST Observations
];

// The right-aligned primary action button ("Add Dispute", "Add Note",
// "Create Report Draft") sits in roughly the same place on every list page.
export const PRIMARY_ACTION_RECT: Rect = { left: 935, top: 440, width: 260, height: 50 };

// A later batch of workspace screenshots (modals, Notes/Members detail pages,
// Edit Case) renders the "Back to X" link and the 8-tab workspace bar on one
// combined row near the top, instead of the two stacked rows used by the
// earlier workspace screenshots above. Same tab x-positions, shifted up.
export const WORKSPACE_TAB_RECTS_TOPROW: Rect[] = WORKSPACE_TAB_RECTS.map((r) => ({
  ...r,
  top: 288,
  height: 40,
}));

// Generous rect for the "Back to ..." link on that same combined row —
// wide enough to cover every label length used ("Back to Case Overview",
// "Back to Research Note Details", etc).
export const TOPROW_BACK_RECT: Rect = { left: 330, top: 288, width: 300, height: 40 };

// X / Close controls shared by every modal screenshot in this batch.
export const MODAL_CLOSE_X_RECT: Rect = { left: 1213, top: 347, width: 40, height: 40 };
