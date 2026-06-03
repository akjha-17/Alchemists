import { useEffect, useState } from 'react'
import { Clock, CheckCircle2, XCircle, ChevronDown, ChevronUp, Database, Brain, Shield, Zap } from 'lucide-react'
import { api } from '../lib/api'

export default function LogsPage() {
  const [logs, setLogs] = useState<any[]>([])
  const [expanded, setExpanded] = useState<string | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    api.getLogs(50).then((data) => {
      setLogs(data.records || [])
      setLoading(false)
    }).catch(() => setLoading(false))
  }, [])

  return (
    <div className="space-y-8 animate-fade-in">
      <div>
        <h1 className="text-3xl font-bold text-white">Audit Trail</h1>
        <p className="text-omnibus-muted mt-1">
          Full observability on every agent execution — the differentiator
        </p>
      </div>

      {logs.length === 0 && !loading ? (
        <div className="glass-card p-12 text-center">
          <Clock className="w-16 h-16 mx-auto mb-4 text-omnibus-muted opacity-30" />
          <p className="text-omnibus-muted">No execution records yet. Run an agent to create audit entries.</p>
        </div>
      ) : (
        <div className="space-y-3">
          {logs.map((log: any, i: number) => (
            <div key={log.id || i} className="glass-card overflow-hidden">
              {/* Summary Row */}
              <button
                onClick={() => setExpanded(expanded === log.id ? null : log.id)}
                className="w-full p-4 flex items-center gap-4 hover:bg-white/5 transition-colors"
              >
                <div className={`w-10 h-10 rounded-xl flex items-center justify-center ${
                  log.policy_result === 'ALLOW' ? 'bg-emerald-500/10' : log.policy_result === 'DENY' ? 'bg-red-500/10' : 'bg-gray-500/10'
                }`}>
                  {log.policy_result === 'ALLOW' ? (
                    <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                  ) : (
                    <XCircle className="w-5 h-5 text-red-400" />
                  )}
                </div>
                <div className="flex-1 text-left min-w-0">
                  <div className="text-sm font-medium text-white">{log.agent}</div>
                  <div className="text-xs text-omnibus-muted truncate">{log.action_type} • {log.correlation_id?.slice(0, 8)}</div>
                </div>
                <div className="flex items-center gap-4">
                  <span className="text-xs font-mono text-omnibus-muted">{log.duration_ms}ms</span>
                  <span className={log.policy_result === 'ALLOW' ? 'badge-success' : 'badge-danger'}>
                    {log.policy_result || 'PENDING'}
                  </span>
                  <span className="text-xs text-omnibus-muted">{log.timestamp?.slice(0, 19)}</span>
                  {expanded === log.id ? <ChevronUp className="w-4 h-4 text-omnibus-muted" /> : <ChevronDown className="w-4 h-4 text-omnibus-muted" />}
                </div>
              </button>

              {/* Expanded Detail — Full Observability */}
              {expanded === log.id && (
                <div className="border-t border-omnibus-border/30 p-6 space-y-4 animate-slide-up bg-omnibus-bg/30">
                  <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                    <div className="p-3 rounded-lg bg-omnibus-surface/50">
                      <div className="flex items-center gap-2 text-xs text-omnibus-muted mb-1">
                        <Database className="w-3 h-3" /> Cypher Query
                      </div>
                      <pre className="text-xs text-cyan-400 font-mono whitespace-pre-wrap max-h-32 overflow-y-auto">
                        {log.cypher_query || 'N/A'}
                      </pre>
                    </div>
                    <div className="p-3 rounded-lg bg-omnibus-surface/50">
                      <div className="flex items-center gap-2 text-xs text-omnibus-muted mb-1">
                        <Brain className="w-3 h-3" /> Prompt Sent
                      </div>
                      <pre className="text-xs text-purple-400 font-mono whitespace-pre-wrap max-h-32 overflow-y-auto">
                        {log.prompt?.slice(0, 500) || 'N/A'}
                      </pre>
                    </div>
                    <div className="p-3 rounded-lg bg-omnibus-surface/50">
                      <div className="flex items-center gap-2 text-xs text-omnibus-muted mb-1">
                        <Zap className="w-3 h-3" /> LLM Response
                      </div>
                      <pre className="text-xs text-amber-400 font-mono whitespace-pre-wrap max-h-32 overflow-y-auto">
                        {log.llm_response?.slice(0, 500) || 'No LLM used'}
                      </pre>
                    </div>
                    <div className="p-3 rounded-lg bg-omnibus-surface/50">
                      <div className="flex items-center gap-2 text-xs text-omnibus-muted mb-1">
                        <Shield className="w-3 h-3" /> Policy Result
                      </div>
                      <div className="space-y-2">
                        <div className="text-xs text-white">Policy: <code className="text-omnibus-accent">{log.policy_name || 'N/A'}</code></div>
                        <div className="text-xs text-white">Result: <span className={log.policy_result === 'ALLOW' ? 'text-emerald-400' : 'text-red-400'}>{log.policy_result}</span></div>
                        <div className="text-xs text-omnibus-muted">{log.policy_reason}</div>
                      </div>
                    </div>
                  </div>

                  {/* Tokens & Metadata */}
                  <div className="flex items-center gap-6 text-xs text-omnibus-muted pt-2 border-t border-omnibus-border/20">
                    <span>Tokens: {log.tokens_input || 0} in / {log.tokens_output || 0} out</span>
                    <span>Duration: {log.duration_ms}ms</span>
                    <span>Execution: {log.execution_result}</span>
                    <span>ID: <code className="text-omnibus-accent">{log.id}</code></span>
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
