import { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import { Play, Loader2, CheckCircle2, XCircle, Clock, Database, Brain, Shield, FileText, AlertTriangle } from 'lucide-react'
import { api } from '../lib/api'

type FieldConfig = {
  key: string
  label: string
  placeholder: string
  type?: 'textarea' | 'select'
  options?: string[]
  fetchOptions?: 'workItems' | 'pullRequests' | 'iterations' | 'flows' | 'environments' | 'incidents'
}

const agentInputConfig: Record<string, { fields: FieldConfig[] }> = {
  WIConstructor: {
    fields: [
      { key: 'mode', label: 'Mode', placeholder: 'Select mode', type: 'select', options: ['description', 'transcript', 'security_issue', 'flow_remediation'] },
      { key: 'description', label: 'Feature Description / Transcript', placeholder: 'Describe the feature or paste meeting transcript...', type: 'textarea' },
      { key: 'findingId', label: 'Security Finding ID (security_issue mode)', placeholder: 'e.g., SQL_INJECTION_001' },
      { key: 'flowName', label: 'Flow Name (flow_remediation mode)', placeholder: 'Select flow', type: 'select', fetchOptions: 'flows' },
    ],
  },
  PromptEngineer: {
    fields: [
      { key: 'mode', label: 'Mode', placeholder: 'Select mode', type: 'select', options: ['implementation', 'remediation'] },
      { key: 'workItemId', label: 'Work Item ID (implementation mode)', placeholder: 'Select work item', type: 'select', fetchOptions: 'workItems' },
      { key: 'prId', label: 'PR ID (remediation mode)', placeholder: 'Select PR', type: 'select', fetchOptions: 'pullRequests' },
    ],
  },
  FunctionalReviewer: {
    fields: [
      { key: 'workItemId', label: 'Work Item ID', placeholder: 'Select work item', type: 'select', fetchOptions: 'workItems' },
      { key: 'prId', label: 'Pull Request ID', placeholder: 'Select PR', type: 'select', fetchOptions: 'pullRequests' },
    ],
  },
  SecurityReviewer: {
    fields: [{ key: 'prId', label: 'Pull Request ID', placeholder: 'Select PR', type: 'select', fetchOptions: 'pullRequests' }],
  },
  TestCaseConstructor: {
    fields: [{ key: 'workItemId', label: 'Work Item ID', placeholder: 'Select work item', type: 'select', fetchOptions: 'workItems' }],
  },
  Documentor: {
    fields: [
      { key: 'iteration', label: 'Iteration', placeholder: 'Select iteration', type: 'select', fetchOptions: 'iterations' },
      { key: 'reportType', label: 'Report Type', placeholder: 'Select report type', type: 'select', options: ['sprint_report', 'release_notes'] },
    ],
  },
  ReleasePlanner: {
    fields: [{ key: 'iteration', label: 'Iteration', placeholder: 'Select iteration', type: 'select', fetchOptions: 'iterations' }],
  },
  LogAnalyzer: {
    fields: [
      { key: 'analysisType', label: 'Analysis Type', placeholder: 'Select analysis type', type: 'select', options: ['fragility', 'anomaly', 'correlation'] },
      { key: 'limit', label: 'Flow Limit', placeholder: '20' },
    ],
  },
  SupportAgent: {
    fields: [{ key: 'incidentId', label: 'Incident ID', placeholder: 'Select incident', type: 'select', fetchOptions: 'incidents' }],
  },

}

export default function AgentExecute() {
  const { agentName } = useParams<{ agentName: string }>()
  const [inputs, setInputs] = useState<Record<string, string>>({})
  const [result, setResult] = useState<any>(null)
  const [loading, setLoading] = useState(false)
  const [dynamicOptions, setDynamicOptions] = useState<Record<string, string[]>>({})

  const config = agentInputConfig[agentName || ''] || { fields: [] }

  // Fetch dynamic options for select fields
  useEffect(() => {
    const fetchers: Record<string, () => Promise<string[]>> = {
      workItems: () => api.getWorkItems().then((d) => d.map((w: any) => w.id)),
      pullRequests: () => api.getPullRequests().then((d) => d.map((p: any) => p.id)),
      iterations: () => api.getIterations().then((d) => d.map((i: any) => i.name)),
      flows: () => api.getFlows().then((d) => d.map((f: any) => f.flow_id)),
      environments: () => api.getEnvironments().then((d) => d.map((e: any) => e.name)),
      incidents: () => api.getIncidents().then((d) => d.map((i: any) => i.incident_id)),
    }
    const needed = new Set(config.fields.filter((f) => f.fetchOptions).map((f) => f.fetchOptions!))
    needed.forEach((key) => {
      fetchers[key]?.().then((opts) => setDynamicOptions((prev) => ({ ...prev, [key]: opts }))).catch(() => {})
    })
  }, [agentName])

  const handleExecute = async () => {
    if (!agentName) return
    setLoading(true)
    setResult(null)
    try {
      const response = await api.executeAgent(agentName, inputs)
      setResult(response)
    } catch (e: any) {
      setResult({ success: false, error: e.message })
    }
    setLoading(false)
  }

  const getFieldOptions = (field: FieldConfig): string[] => {
    if (field.options) return field.options
    if (field.fetchOptions) return dynamicOptions[field.fetchOptions] || []
    return []
  }

  // Parse structured output for better display
  const renderOutput = (output: any): React.ReactNode => {
    if (typeof output === 'string') {
      // Try to render markdown-like numbered lists nicely
      const lines = output.split('\n')
      return (
        <div className="space-y-1">
          {lines.map((line, i) => {
            const trimmed = line.trim()
            if (!trimmed) return <div key={i} className="h-2" />
            // Numbered items
            if (/^\d+\./.test(trimmed)) {
              return (
                <div key={i} className="pl-2 border-l-2 border-omnibus-border/40 py-1">
                  <span className="text-xs text-omnibus-text leading-relaxed">{trimmed}</span>
                </div>
              )
            }
            // Key-value lines (e.g., "candidate_type: Feature")
            const kvMatch = trimmed.match(/^(\w[\w_]+):\s*(.+)$/)
            if (kvMatch) {
              return (
                <div key={i} className="flex gap-2 text-xs py-0.5 pl-6">
                  <span className="text-cyan-400 font-mono min-w-[140px]">{kvMatch[1]}:</span>
                  <span className="text-omnibus-text">{kvMatch[2]}</span>
                </div>
              )
            }
            // Headers (lines ending with :)
            if (trimmed.endsWith(':') && trimmed.length < 60) {
              return <div key={i} className="text-sm font-medium text-white mt-3 mb-1">{trimmed}</div>
            }
            return <div key={i} className="text-xs text-omnibus-text leading-relaxed">{trimmed}</div>
          })}
        </div>
      )
    }
    // Object/Array — render as structured cards
    if (Array.isArray(output)) {
      return (
        <div className="space-y-3">
          {output.map((item, i) => (
            <div key={i} className="p-3 rounded-lg bg-omnibus-bg/30 border border-omnibus-border/20">
              <div className="text-xs font-medium text-omnibus-accent mb-1">Item {i + 1}</div>
              {typeof item === 'object' ? (
                <div className="space-y-1">
                  {Object.entries(item).map(([k, v]) => (
                    <div key={k} className="flex gap-2 text-xs">
                      <span className="text-cyan-400 font-mono min-w-[120px]">{k}:</span>
                      <span className="text-omnibus-text">{String(v)}</span>
                    </div>
                  ))}
                </div>
              ) : (
                <span className="text-xs text-omnibus-text">{String(item)}</span>
              )}
            </div>
          ))}
        </div>
      )
    }
    if (typeof output === 'object') {
      return (
        <div className="space-y-1">
          {Object.entries(output).map(([k, v]) => (
            <div key={k} className="flex gap-2 text-xs py-0.5">
              <span className="text-cyan-400 font-mono min-w-[120px]">{k}:</span>
              <span className="text-omnibus-text whitespace-pre-wrap">{typeof v === 'object' ? JSON.stringify(v, null, 2) : String(v)}</span>
            </div>
          ))}
        </div>
      )
    }
    return <span className="text-xs text-omnibus-text">{String(output)}</span>
  }

  const AgentOutputRenderer = ({ output }: { output: any }) => <>{renderOutput(output)}</>

  return (
    <div className="space-y-8 animate-fade-in max-w-6xl">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white">
          {agentName?.replace(/([A-Z])/g, ' $1').trim()}
        </h1>
        <p className="text-omnibus-muted mt-1">Execute agent with custom input parameters</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Input Panel */}
        <div className="glass-card p-6 space-y-6">
          <h3 className="text-lg font-semibold text-white flex items-center gap-2">
            <Database className="w-5 h-5 text-cyan-400" />
            Input Parameters
          </h3>

          {config.fields.map((field) => (
            <div key={field.key}>
              <label className="block text-sm font-medium text-omnibus-muted mb-2">
                {field.label}
              </label>
              {field.type === 'select' ? (
                <select
                  className="input-dark"
                  value={inputs[field.key] || ''}
                  onChange={(e) => setInputs({ ...inputs, [field.key]: e.target.value })}
                >
                  <option value="">{field.placeholder}</option>
                  {getFieldOptions(field).map((opt) => (
                    <option key={opt} value={opt}>{opt}</option>
                  ))}
                </select>
              ) : field.type === 'textarea' ? (
                <textarea
                  className="input-dark min-h-[120px] resize-y"
                  placeholder={field.placeholder}
                  value={inputs[field.key] || ''}
                  onChange={(e) => setInputs({ ...inputs, [field.key]: e.target.value })}
                />
              ) : (
                <input
                  className="input-dark"
                  placeholder={field.placeholder}
                  value={inputs[field.key] || ''}
                  onChange={(e) => setInputs({ ...inputs, [field.key]: e.target.value })}
                />
              )}
            </div>
          ))}

          <button
            onClick={handleExecute}
            disabled={loading}
            className="btn-primary w-full flex items-center justify-center gap-2 py-3"
          >
            {loading ? (
              <><Loader2 className="w-4 h-4 animate-spin" /> Executing...</>
            ) : (
              <><Play className="w-4 h-4" /> Execute Agent</>
            )}
          </button>
        </div>

        {/* Result Panel */}
        <div className="glass-card p-6 space-y-4">
          <h3 className="text-lg font-semibold text-white flex items-center gap-2">
            <Brain className="w-5 h-5 text-purple-400" />
            Execution Result
          </h3>

          {!result && !loading && (
            <div className="text-center py-12 text-omnibus-muted">
              <Brain className="w-16 h-16 mx-auto mb-4 opacity-20" />
              <p>Run the agent to see results here</p>
            </div>
          )}

          {loading && (
            <div className="text-center py-12">
              <Loader2 className="w-12 h-12 mx-auto mb-4 text-omnibus-accent animate-spin" />
              <p className="text-omnibus-muted">Agent executing pipeline...</p>
              <div className="mt-4 space-y-2 text-xs text-omnibus-muted">
                <p>1. Querying Knowledge Graph...</p>
                <p>2. Building prompt template...</p>
                <p>3. Evaluating governance policy...</p>
              </div>
            </div>
          )}

          {result && (
            <div className="space-y-4 animate-slide-up">
              {/* Status Banner */}
              <div className={`p-4 rounded-xl flex items-center gap-3 ${
                result.success ? 'bg-emerald-500/10 border border-emerald-500/20' : 'bg-red-500/10 border border-red-500/20'
              }`}>
                {result.success ? (
                  <CheckCircle2 className="w-5 h-5 text-emerald-400 flex-shrink-0" />
                ) : (
                  <XCircle className="w-5 h-5 text-red-400 flex-shrink-0" />
                )}
                <div>
                  <div className="text-sm font-medium text-white">
                    {result.success ? 'Execution Successful' : 'Execution Failed'}
                  </div>
                  <div className="text-xs text-omnibus-muted">{result.correlation_id}</div>
                </div>
              </div>

              {/* Policy Result */}
              {result.policy_evaluation && (
                <div className="p-4 rounded-xl bg-omnibus-bg/50 border border-omnibus-border/30">
                  <div className="flex items-center gap-2 mb-2">
                    <Shield className="w-4 h-4 text-omnibus-accent" />
                    <span className="text-sm font-medium text-white">Policy Evaluation</span>
                  </div>
                  <div className="flex items-center gap-3">
                    <span className={result.policy_evaluation.result === 'ALLOW' ? 'badge-success' : 'badge-danger'}>
                      {result.policy_evaluation.result}
                    </span>
                    <span className="text-xs text-omnibus-muted">{result.policy_evaluation.policy}</span>
                  </div>
                  {result.policy_evaluation.reason && (
                    <p className="text-xs text-omnibus-muted mt-2">{result.policy_evaluation.reason}</p>
                  )}
                </div>
              )}

              {/* Action */}
              {result.action && (
                <div className="p-4 rounded-xl bg-omnibus-bg/50 border border-omnibus-border/30">
                  <div className="text-sm font-medium text-white mb-2">Action Dispatched</div>
                  <code className="text-xs text-cyan-400 font-mono">{result.action.action_type}</code>
                </div>
              )}

              {/* Result Content */}
              {result.result && (
                <div className="p-4 rounded-xl bg-omnibus-bg/50 border border-omnibus-border/30 max-h-[500px] overflow-y-auto">
                  <div className="text-sm font-medium text-white mb-3 flex items-center gap-2">
                    <FileText className="w-4 h-4 text-emerald-400" />
                    Agent Output
                  </div>
                  <AgentOutputRenderer output={result.result} />
                </div>
              )}

              {/* Error */}
              {result.error && (
                <div className="p-4 rounded-xl bg-red-500/10 border border-red-500/20">
                  <pre className="text-xs text-red-400 whitespace-pre-wrap">{result.error}</pre>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
