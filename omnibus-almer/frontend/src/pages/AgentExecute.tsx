import { useState } from 'react'
import { useParams } from 'react-router-dom'
import { Play, Loader2, CheckCircle2, XCircle, Clock, Database, Brain, Shield } from 'lucide-react'
import { api } from '../lib/api'

const agentInputConfig: Record<string, { fields: { key: string; label: string; placeholder: string; type?: string }[] }> = {
  WIConstructor: {
    fields: [{ key: 'description', label: 'Feature Description', placeholder: 'Describe the feature you want to create work items for...', type: 'textarea' }],
  },
  PromptEngineer: {
    fields: [{ key: 'workItemId', label: 'Work Item ID', placeholder: 'e.g., WI-201' }],
  },
  FunctionalReviewer: {
    fields: [
      { key: 'workItemId', label: 'Work Item ID', placeholder: 'e.g., WI-201' },
      { key: 'prId', label: 'Pull Request ID', placeholder: 'e.g., PR-450' },
    ],
  },
  SecurityReviewer: {
    fields: [{ key: 'prId', label: 'Pull Request ID', placeholder: 'e.g., PR-453' }],
  },
  TestCaseConstructor: {
    fields: [{ key: 'workItemId', label: 'Work Item ID', placeholder: 'e.g., WI-203' }],
  },
  Documentor: {
    fields: [
      { key: 'iteration', label: 'Iteration', placeholder: 'e.g., Sprint 24' },
      { key: 'reportType', label: 'Report Type', placeholder: 'sprint_report or release_notes' },
    ],
  },
  ReleasePlanner: {
    fields: [{ key: 'iteration', label: 'Iteration', placeholder: 'e.g., Sprint 24' }],
  },
  LogAnalyzer: {
    fields: [
      { key: 'analysisType', label: 'Analysis Type', placeholder: 'fragility, anomaly, or correlation' },
      { key: 'limit', label: 'Flow Limit', placeholder: '20' },
    ],
  },
}

export default function AgentExecute() {
  const { agentName } = useParams<{ agentName: string }>()
  const [inputs, setInputs] = useState<Record<string, string>>({})
  const [result, setResult] = useState<any>(null)
  const [loading, setLoading] = useState(false)

  const config = agentInputConfig[agentName || ''] || { fields: [] }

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
              {field.type === 'textarea' ? (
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
                <div className="p-4 rounded-xl bg-omnibus-bg/50 border border-omnibus-border/30 max-h-[400px] overflow-y-auto">
                  <div className="text-sm font-medium text-white mb-3">Agent Output</div>
                  <pre className="text-xs text-omnibus-text whitespace-pre-wrap font-mono leading-relaxed">
                    {typeof result.result === 'string' ? result.result : JSON.stringify(result.result, null, 2)}
                  </pre>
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
