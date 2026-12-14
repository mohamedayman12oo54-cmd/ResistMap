export const layerLabels = [
  { text: 'Source Records', top: 18.7 },
  { text: 'Laboratory Observations', top: 44.7 },
  { text: 'Research Context', top: 70.2 },
]
export const workflow = [
  { key: 'explore', title: 'Explore', text: 'Discover relevant research records and laboratory observations.' },
  { key: 'investigate', title: 'Investigate', text: 'Examine reported identifiers, provenance, and potential relationships.' },
  { key: 'organize', title: 'Organize', text: 'Bring relevant evidence together around a research question.' },
  { key: 'review', title: 'Review', text: 'Document observations, interpretations, and scientific uncertainty.' },
  { key: 'report', title: 'Report', text: 'Structure traceable research findings and their limitations.' },
] as const
export const principlePanels = [
  { label: 'Original Evidence', left: 15.4, top: 74.4 },
  { label: 'Research Context', left: 37.4, top: 72.6 },
  { label: 'Scientific Uncertainty', left: 59.8, top: 72.6 },
  { label: 'Accountable Review', left: 82.8, top: 72.6 },
]
