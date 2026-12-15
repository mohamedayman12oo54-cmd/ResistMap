import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Activity, BookOpen, BrainCircuit, ChartColumn, ChevronDown, Cpu, Database, FileText, History, Info, LayoutGrid, Lightbulb, Play, ShieldCheck } from 'lucide-react'
import chip from '../../assets/lab/chip.webp'
import emptyArt from '../../assets/lab/empty.webp'
import { docs, type Folder } from './model'
import './ai-lab.css'

const tabs = [
  [ChartColumn, 'Overview', 'No analysis results yet', 'Approved research results and their supporting evidence will appear here when an analysis is available.'],
  [Activity, 'Predictions', 'No predictions yet', 'Predictions need an approved model. No model is active.'],
  [FileText, 'Scientific Evidence', 'No scientific evidence yet', 'Evidence that supports an approved result will appear here.'],
  [Lightbulb, 'Explainability', 'Nothing to explain yet', 'Model explanations will appear here after an approved analysis.'],
  [History, 'Analysis History', 'No research analyses yet', 'Completed research analyses will be listed here.'],
] as const

const readiness = [
  ['Model Registry', 'No active model', 'warn'],
  ['Genomic Evidence', 'Not available', 'warn'],
  ['Scientific Validation', 'Pending', 'idle'],
  ['Explainability', 'Awaiting analysis', 'idle'],
] as const

function Field({ icon: Icon, label, placeholder, value, onChange, options = [], none }: {
  icon: typeof FileText; label: string; placeholder: string; value?: string
  onChange?: (value: string) => void; options?: string[][]; none: string
}) {
  return <label className="ail-field">
    <Icon aria-hidden="true" />
    <span>{label}
      <span className="ail-select">
        <select value={value ?? ''} onChange={e => onChange?.(e.target.value)}>
          <option value="">{placeholder}</option>
          {options.map(([id, text]) => <option key={id} value={id}>{text}</option>)}
          {!options.length && <option disabled value="none">{none}</option>}
        </select>
        <ChevronDown aria-hidden="true" />
      </span>
    </span>
  </label>
}

export function AiLab({ folders }: { folders: Folder[] }) {
  const [caseId, setCase] = useState('')
  const [scope, setScope] = useState('')
  const [tab, setTab] = useState(0)
  const files = folders.find(f => f.id === caseId)?.files ?? []
  const evidence = docs.filter(d => files.includes(d[0])).map(d => [d[0], d[1] + ' (sample document)'])
  const checks = [
    [BookOpen, 'Research Context', !!caseId],
    [Cpu, 'Model Availability', false],
    [Database, 'Evidence Availability', !!scope],
    [ShieldCheck, 'Scientific Validation', false],
  ] as const
  const [, , heading, text] = tabs[tab]

  return <div className="ailab">
    <div className="ail-top">
      <section className="sheet ail-config" aria-labelledby="ail-config-title">
        <header>
          <BrainCircuit aria-hidden="true" />
          <div>
            <h2 id="ail-config-title">Configure AI Analysis</h2>
            <p>Select your research context and an approved model to begin an investigation.</p>
          </div>
        </header>
        <div className="ail-fields">
          <Field icon={FileText} label="Research Case" placeholder="Select a research case" value={caseId}
            onChange={v => { setCase(v); setScope('') }} options={folders.map(f => [f.id, f.title])} none="No active cases" />
          <Field icon={LayoutGrid} label="Analysis Type" placeholder="Select an approved analysis type" none="No approved analysis types" />
          <Field icon={Cpu} label="AI Model" placeholder="Select an available model" none="No models available" />
          <Field icon={ShieldCheck} label="Evidence Scope" placeholder="Select authorized research evidence" value={scope}
            onChange={setScope} options={evidence} none={caseId ? 'No documents in this case' : 'Select a research case first'} />
        </div>
        <ul className="ail-checks">
          {checks.map(([Icon, label, done]) => <li key={label} data-done={done}>
            <Icon aria-hidden="true" /><span>{label}<span className="ail-sr">: {done ? 'selected' : 'not ready'}</span></span>
          </li>)}
        </ul>
        <button className="ail-run" disabled aria-describedby="ail-requirements"><Play aria-hidden="true" />Run AI Analysis</button>
      </section>

      <section className="sheet ail-ready" aria-labelledby="ail-ready-title">
        <h2 id="ail-ready-title"><ShieldCheck aria-hidden="true" />Model Readiness</h2>
        <img src={chip} alt="" />
        <ul>
          {readiness.map(([label, state, tone]) => <li key={label} data-tone={tone}><b>{label}</b><span>{state}</span></li>)}
        </ul>
        <p id="ail-requirements"><Info aria-hidden="true" />AI analysis requires approved models, authorized evidence, and scientific validation.</p>
      </section>
    </div>

    <section className="sheet ail-results" aria-labelledby="ail-results-title">
      <h2 id="ail-results-title"><ChartColumn aria-hidden="true" />Research Results</h2>
      <div className="ail-tabs" role="group" aria-label="Result views">
        {tabs.map(([Icon, label], i) => <button key={label} aria-pressed={i === tab} onClick={() => setTab(i)}><Icon aria-hidden="true" />{label}</button>)}
      </div>
      <div className="ail-empty">
        <img src={emptyArt} alt="" />
        <div aria-live="polite">
          <h3>{heading}</h3>
          <p>{text}</p>
          {tab === tabs.length - 1 && <Link to="/ai-lab/history">View saved document classifications</Link>}
        </div>
      </div>
    </section>
  </div>
}
