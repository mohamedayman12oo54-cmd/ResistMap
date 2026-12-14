import { ClipboardCheck, Clipboard, Database, FileText, Fingerprint, FlaskConical, Folder, Network, Scale, Search, ShieldCheck, UserCheck } from 'lucide-react'
import micro from '../../../assets/audience/microbiology.webp'
import bio from '../../../assets/audience/bioinformatics.webp'
import amr from '../../../assets/audience/amr.webp'
import academic from '../../../assets/audience/academic.webp'
export const capabilities = [
  [Database, 'Evidence Explorer', 'Explore source-reported laboratory observations, research records, and their original context.'],
  [Fingerprint, 'Identity Investigation', 'Examine reported identifiers and potential relationships while preserving ambiguity.'],
  [Folder, 'Research Cases', 'Organize relevant evidence around defined research questions.'],
  [FlaskConical, 'AST Evidence', 'Inspect antimicrobial susceptibility observations with their reported measurements and context.'],
  [ClipboardCheck, 'Research Review', 'Document interpretations, disagreements, and unresolved research findings.'],
  [FileText, 'Research Reporting', 'Structure research findings with traceable references and clearly stated limitations.'],
] as const
export const steps = [
  [Search, 'Explore', 'Discover relevant research records and laboratory observations.'],
  [Fingerprint, 'Investigate', 'Examine source identifiers, provenance, and potential relationships.'],
  [Folder, 'Organize', 'Bring relevant evidence together within a research case.'],
  [Clipboard, 'Review', 'Document observations, interpretations, and scientific uncertainty.'],
  [FileText, 'Report', 'Structure traceable research findings and their limitations.'],
] as const
export const principles = [
  [ShieldCheck, 'Source Fidelity', 'Original evidence remains distinguishable from derived information and interpretations.'],
  [Network, 'Evidence Traceability', 'Research information remains connected to its documented source context.'],
  [Scale, 'Scientific Uncertainty', 'Missing, conflicting, and ambiguous evidence is not treated as certainty.'],
  [UserCheck, 'Human Review', 'Scientific interpretations remain subject to appropriate human expertise.'],
] as const
export const audiences = [
  [micro, 'Microbiologists', 'Explore laboratory observations and investigate evidence context.'],
  [bio, 'Bioinformatics Researchers', 'Investigate genomic information and reported identifier relationships.'],
  [amr, 'AMR Researchers', 'Organize and review evidence around antimicrobial resistance research questions.'],
  [academic, 'Academic Research Teams', 'Support structured investigation and evidence-based research discussion.'],
] as const
export const faqs = [
  ['What is ResistMap?', 'ResistMap is a research-oriented platform designed to support the exploration, organization, and review of antimicrobial resistance evidence.'],
  ['What is antimicrobial resistance (AMR)?', 'Antimicrobial resistance occurs when microorganisms no longer respond effectively to antimicrobial medicines.'],
  ['Who is ResistMap designed for?', 'ResistMap is designed to support microbiologists, bioinformatics researchers, AMR researchers, and academic research teams.'],
  ['Can ResistMap recommend antibiotics?', 'No. ResistMap is not intended to recommend antibiotics, diagnose patients, or support treatment decisions.'],
  ['How does ResistMap handle conflicting evidence?', 'Its research approach preserves conflicting and ambiguous observations for investigation and appropriate human review rather than automatically forcing a scientific conclusion.'],
  ['Can I access all research data?', 'Access to research resources depends on authentication, applicable permissions, and source-data usage rights.'],
  ['Does ResistMap replace laboratory testing?', 'No. Research evidence and computational analysis do not replace laboratory testing or qualified scientific judgment.'],
]
