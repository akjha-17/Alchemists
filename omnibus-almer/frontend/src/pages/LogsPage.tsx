import { useEffect, useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Clock, CheckCircle2, XCircle, ChevronDown, ChevronUp, Database, Brain, Shield, Zap, Loader2, X } from 'lucide-react'
import { PieChart, Pie, Cell, Tooltip, ResponsiveContainer, BarChart, Bar, XAxis, YAxis, CartesianGrid } from 'recharts'
import { api } from '../lib/api'

type LogsTab = 'analytics' | 'logs'

const COLORS = ['#06b6d4', '#8b5cf6', '#10b981', '#f59e0b', '#ec4899', '#6366f1', '#14b8a6', '#ef4444']
const OUTCOME_COLORS: Record<string, string> = {
  ALLOW: '#10b981',
  DENY: '#ef4444',
  OTHER: '#6b7280',
}

export default function LogsPage() {
  const [searchParams] = useSearchParams()
  const initialTabParam = searchParams.get('tab')
  const initialTab: LogsTab = initialTabParam === 'logs' ? 'logs' : 'analytics'
  const [logs, setLogs] = useState<any[]>([])
  const [agents, setAgents] = useState<{ name: string; displayName: string }[]>([])
  const [agentStats, setAgentStats] = useState<any[]>([])
  const [expanded, setExpanded] = useState<string | null>(null)
  const [detailsOpen, setDetailsOpen] = useState(false)
  const [detailsLoading, setDetailsLoading] = useState(false)
  const [selectedLogId, setSelectedLogId] = useState<string | null>(null)
  const [selectedLogDetail, setSelectedLogDetail] = useState<any | null>(null)
  const [loading, setLoading] = useState(true)
  const [tab, setTab] = useState<LogsTab>(initialTab)

  useEffect(() => {
    api.getLogs(50).then((data) => {
      setLogs(data.records || [])
      setLoading(false)
    }).catch(() => setLoading(false))

    api.getAgents().then((data) => {
      const mapped = (data || []).map((agent: any) => ({
        name: agent.name,
        displayName: agent.display_name || agent.displayName || agent.name,
      }))
      setAgents(mapped)
    }).catch(() => setAgents([]))

    api.getLogStats().then((data) => {
      setAgentStats(data || [])
    }).catch(() => setAgentStats([]))
  }, [])

  const statByAgent = new Map(
    agentStats.map((stat: any) => [
      stat.agent,
      {
        runs: Number(stat.total_executions || 0),
        failures: Number(stat.denied || 0),
      },
    ])
  )

  const baseAgentRows = agents.map((agent) => ({
    agentKey: agent.name,
    agentName: agent.displayName,
    runs: statByAgent.get(agent.name)?.runs || 0,
    failures: statByAgent.get(agent.name)?.failures || 0,
  }))

  agentStats.forEach((stat: any) => {
    if (agents.some((agent) => agent.name === stat.agent)) return
    baseAgentRows.push({
      agentKey: stat.agent,
      agentName: stat.agent,
      runs: Number(stat.total_executions || 0),
      failures: Number(stat.denied || 0),
    })
  })

  const agentAnalyticsRows = baseAgentRows.map((row) => {
    const stat = agentStats.find((s: any) => s.agent === row.agentKey)
    const allowed = Number(stat?.allowed || 0)
    const denied = Number(stat?.denied || 0)
    const avgDurationMs = Number(stat?.avg_duration_ms || 0)
    const tokensIn = Number(stat?.total_tokens_input || 0)
    const tokensOut = Number(stat?.total_tokens_output || 0)

    return {
      ...row,
      allowed,
      denied,
      avgDurationMs,
      tokensIn,
      tokensOut,
    }
  })

  const outcomeSummary = agentAnalyticsRows.reduce(
    (acc, row) => {
      acc.allow += row.allowed
      acc.deny += row.denied
      return acc
    },
    { allow: 0, deny: 0 }
  )

  const totalRuns = agentAnalyticsRows.reduce((sum, row) => sum + row.runs, 0)
  const totalExternalActionsRuns = agentAnalyticsRows
    .filter((row) => row.agentKey === 'External (Actions)')
    .reduce((sum, row) => sum + row.runs, 0)
  const totalExternalGraphqlRuns = agentAnalyticsRows
    .filter((row) => row.agentKey === 'External (GraphQL)')
    .reduce((sum, row) => sum + row.runs, 0)
  const totalAlmerAgentRuns = totalRuns - totalExternalActionsRuns - totalExternalGraphqlRuns
  const otherCount = Math.max(totalRuns - outcomeSummary.allow - outcomeSummary.deny, 0)

  const policyOutcomeData = [
    { name: 'ALLOW', value: outcomeSummary.allow },
    { name: 'DENY', value: outcomeSummary.deny },
    { name: 'OTHER', value: otherCount },
  ].filter((item) => item.value > 0)

  const runDistributionData = agentAnalyticsRows
    .filter((row) => row.runs > 0)
    .map((row) => ({ name: row.agentName, value: row.runs }))

  const agentOutcomeBars = [...agentAnalyticsRows]
  const agentTokenBars = [...agentAnalyticsRows]
  const agentDurationBars = [...agentAnalyticsRows]

  const yAxisFormatter = (value: string) => value.length > 18 ? `${value.slice(0, 18)}...` : value

  const parseMaybeJson = (value: any): any => {
    if (value == null || value === '') return null
    if (typeof value === 'object') return value
    if (typeof value === 'string') {
      try {
        return JSON.parse(value)
      } catch {
        return value
      }
    }
    return value
  }

  const asPrettyText = (value: any): string => {
    if (value == null || value === '') return 'N/A'
    if (typeof value === 'string') return value
    try {
      return JSON.stringify(value, null, 2)
    } catch {
      return String(value)
    }
  }

  const openDetailsModal = async (logId: string) => {
    setDetailsOpen(true)
    setDetailsLoading(true)
    setSelectedLogId(logId)
    setSelectedLogDetail(null)
    try {
      const detail = await api.getLog(logId)
      setSelectedLogDetail(detail)
    } catch {
      setSelectedLogDetail({ id: logId, error: 'Failed to fetch execution details from backend.' })
    }
    setDetailsLoading(false)
  }

  const closeDetailsModal = () => {
    setDetailsOpen(false)
    setDetailsLoading(false)
    setSelectedLogId(null)
    setSelectedLogDetail(null)
  }

  return (
    <div className="space-y-8 animate-fade-in">
      <div>
        <h1 className="text-3xl font-bold text-white">Omnibus Sentinel: Audit Trail</h1>
        <p className="text-omnibus-muted mt-1">
          Full observability on every agent execution
        </p>
      </div>

      <div className="flex gap-2 border-b border-omnibus-border/30 pb-2">
        {(['analytics', 'logs'] as const).map((t) => (
          <button
            key={t}
            onClick={() => setTab(t)}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
              tab === t
                ? 'bg-omnibus-accent/10 text-omnibus-accent border border-omnibus-accent/20'
                : 'text-omnibus-muted hover:text-white hover:bg-white/5'
            }`}
          >
            {t.charAt(0).toUpperCase() + t.slice(1)}
          </button>
        ))}
      </div>

      {tab === 'analytics' && (
        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
            <div className="glass-card p-4">
              <div className="text-sm text-omnibus-muted">Total Agent Runs</div>
              <div className="text-2xl font-bold text-white mt-1">{totalRuns.toLocaleString()}</div>
            </div>
            <div className="glass-card p-4">
              <div className="text-sm text-omnibus-muted">Total ALMer Agent Runs</div>
              <div className="text-2xl font-bold text-cyan-400 mt-1">{totalAlmerAgentRuns.toLocaleString()}</div>
            </div>
            <div className="glass-card p-4">
              <div className="text-sm text-omnibus-muted">Total External (Actions) Runs</div>
              <div className="text-2xl font-bold text-amber-400 mt-1">{totalExternalActionsRuns.toLocaleString()}</div>
            </div>
            <div className="glass-card p-4">
              <div className="text-sm text-omnibus-muted">Total External (GraphQL) Runs</div>
              <div className="text-2xl font-bold text-violet-400 mt-1">{totalExternalGraphqlRuns.toLocaleString()}</div>
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="glass-card p-6">
              <h3 className="text-lg font-semibold text-white mb-4">ALMer Agent Run Distribution</h3>
              <ResponsiveContainer width="100%" height={320}>
                <PieChart>
                  <Pie
                    data={runDistributionData}
                    dataKey="value"
                    nameKey="name"
                    cx="50%"
                    cy="50%"
                    innerRadius={70}
                    outerRadius={120}
                    labelLine
                    label={({ name }) => String(name)}
                  >
                    {runDistributionData.map((_, index) => (
                      <Cell key={index} fill={COLORS[index % COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip
                    contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px' }}
                    itemStyle={{ color: '#ffffff' }}
                    labelStyle={{ color: '#ffffff' }}
                    formatter={(value: any, _name: any, item: any) => [value, item?.payload?.name || 'Agent']}
                  />
                </PieChart>
              </ResponsiveContainer>
            </div>

          <div className="glass-card p-6">
            <h3 className="text-lg font-semibold text-white mb-4">Policy Evaluation Outcomes</h3>
            <ResponsiveContainer width="100%" height={320}>
              <PieChart>
                <Pie
                  data={policyOutcomeData}
                  dataKey="value"
                  nameKey="name"
                  cx="50%"
                  cy="50%"
                  innerRadius={70}
                  outerRadius={120}
                  labelLine
                  label={({ name }) => String(name)}
                >
                  {policyOutcomeData.map((entry, index) => (
                    <Cell key={index} fill={OUTCOME_COLORS[entry.name] || COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip
                  contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px' }}
                  itemStyle={{ color: '#ffffff' }}
                  labelStyle={{ color: '#ffffff' }}
                  formatter={(value: any, _name: any, item: any) => [value, item?.payload?.name || 'Outcome']}
                />
              </PieChart>
            </ResponsiveContainer>
          </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <div className="glass-card p-6">
            <h3 className="text-lg font-semibold text-white mb-4">ALMer Agent Policy Outcomes</h3>
            <ResponsiveContainer width="100%" height={420}>
              <BarChart data={agentOutcomeBars} layout="vertical" margin={{ left: 16 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a3a52" />
                <XAxis type="number" stroke="#94a3b8" fontSize={12} />
                <YAxis type="category" dataKey="agentName" width={160} stroke="#94a3b8" fontSize={11} tickFormatter={yAxisFormatter} />
                <Tooltip
                  contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px' }}
                  itemStyle={{ color: '#ffffff' }}
                  labelStyle={{ color: '#ffffff' }}
                />
                <Bar dataKey="allowed" stackId="outcome" fill="#10b981" radius={[0, 0, 0, 0]} />
                <Bar dataKey="denied" stackId="outcome" fill="#ef4444" radius={[0, 4, 4, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>

          <div className="glass-card p-6">
            <h3 className="text-lg font-semibold text-white mb-4">ALMer Agent Avg Duration</h3>
            <ResponsiveContainer width="100%" height={420}>
              <BarChart data={agentDurationBars} layout="vertical" margin={{ top: 8, right: 16, bottom: 28, left: 16 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a3a52" />
                <XAxis
                  type="number"
                  stroke="#94a3b8"
                  fontSize={12}
                  height={42}
                  label={{ value: 'Avg Duration (ms)', position: 'bottom', offset: 10, fill: '#94a3b8', fontSize: 11 }}
                />
                <YAxis type="category" dataKey="agentName" width={160} stroke="#94a3b8" fontSize={11} tickFormatter={yAxisFormatter} />
                <Tooltip
                  contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px' }}
                  itemStyle={{ color: '#ffffff' }}
                  labelStyle={{ color: '#ffffff' }}
                  formatter={(v: any) => [`${Number(v).toFixed(2)} ms`, 'Avg Duration']}
                />
                <Bar dataKey="avgDurationMs" fill="#06b6d4" radius={[0, 4, 4, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
          </div>

          <div className="glass-card p-6">
            <h3 className="text-lg font-semibold text-white mb-4">ALMer Agent Token Usage</h3>
            <ResponsiveContainer width="100%" height={460}>
              <BarChart data={agentTokenBars} layout="vertical" margin={{ top: 8, right: 16, bottom: 28, left: 16 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a3a52" />
                <XAxis type="number" stroke="#94a3b8" fontSize={12} height={42} label={{ value: 'Tokens', position: 'bottom', offset: 10, fill: '#94a3b8', fontSize: 11 }} />
                <YAxis type="category" dataKey="agentName" width={170} stroke="#94a3b8" fontSize={11} tickFormatter={yAxisFormatter} />
                <Tooltip
                  contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px' }}
                  itemStyle={{ color: '#ffffff' }}
                  labelStyle={{ color: '#ffffff' }}
                />
                <Bar dataKey="tokensIn" stackId="tokens" fill="#06b6d4" radius={[0, 0, 0, 0]} />
                <Bar dataKey="tokensOut" stackId="tokens" fill="#8b5cf6" radius={[0, 4, 4, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      )}

      {tab === 'logs' && logs.length === 0 && !loading && (
        <div className="glass-card p-12 text-center">
          <Clock className="w-16 h-16 mx-auto mb-4 text-omnibus-muted opacity-30" />
          <p className="text-omnibus-muted">No execution records yet. Run an agent to create audit entries.</p>
        </div>
      )}

      {tab === 'logs' && logs.length > 0 && (
        <div className="space-y-3">
          {logs.map((log: any, i: number) => (
            <div key={log.id || i} className="glass-card overflow-hidden">
              {/* Summary Row */}
              <button
                onClick={() => setExpanded(expanded === log.id ? null : log.id)}
                className="w-full p-4 flex items-center gap-4 hover:bg-white/5 transition-colors"
              >
                {(() => {
                  const executionResult = String(log.execution_result || '').toUpperCase()
                  const isSuccess =
                    executionResult === 'SUCCESS' ||
                    executionResult === 'STORED' ||
                    executionResult.startsWith('EXECUTED_EXTERNAL') ||
                    log.policy_result === 'ALLOW'
                  const isFailure =
                    executionResult === 'ERROR' ||
                    executionResult === 'FAILED' ||
                    executionResult.startsWith('ERROR:') ||
                    executionResult.startsWith('DENIED') ||
                    log.policy_result === 'DENY'
                  const iconToneClass = isSuccess
                    ? 'bg-emerald-500/10'
                    : isFailure
                      ? 'bg-red-500/10'
                      : 'bg-gray-500/10'
                  return (
                <div className={`w-10 h-10 rounded-xl flex items-center justify-center ${
                  iconToneClass
                }`}>
                  {isSuccess ? (
                    <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                  ) : isFailure ? (
                    <XCircle className="w-5 h-5 text-red-400" />
                  ) : (
                    <Clock className="w-5 h-5 text-omnibus-muted" />
                  )}
                </div>
                  )
                })()}
                <div className="flex-1 text-left min-w-0">
                  <div className="text-sm font-medium text-white flex items-center gap-2">
                    <span>{log.agent || (String(log.agent_type || '').toLowerCase() === 'external' ? 'External Agent' : 'N/A')}</span>
                    <span className={`px-2 py-0.5 rounded-full text-[10px] font-semibold uppercase tracking-wide border ${
                      String(log.agent_type || '').toLowerCase() === 'external'
                        ? 'text-amber-300 bg-amber-500/10 border-amber-500/30'
                        : 'text-cyan-300 bg-cyan-500/10 border-cyan-500/30'
                    }`}>
                      {String(log.agent_type || '').toLowerCase() === 'external' ? 'external' : 'internal'}
                    </span>
                  </div>
                  <div className="text-xs text-omnibus-muted truncate">{log.action_type} • {log.correlation_id?.slice(0, 8)}</div>
                </div>
                <div className="flex items-center gap-4">
                  <span className="text-xs font-mono text-omnibus-muted">{log.duration_ms}ms</span>
                  <span className={
                    log.policy_result === 'ALLOW'
                      ? 'badge-success'
                      : log.policy_result === 'DENY'
                        ? 'badge-danger'
                        : 'px-2 py-0.5 rounded-full text-xs font-semibold border text-omnibus-muted border-omnibus-border/40 bg-omnibus-bg/40'
                  }>
                    {log.policy_result || 'N/A'}
                  </span>
                  <span className="text-xs text-omnibus-muted">{log.timestamp?.slice(0, 19)}</span>
                  {expanded === log.id ? <ChevronUp className="w-4 h-4 text-omnibus-muted" /> : <ChevronDown className="w-4 h-4 text-omnibus-muted" />}
                </div>
              </button>

              {/* Expanded Detail — Full Observability */}
              {expanded === log.id && (
                <div className="border-t border-omnibus-border/30 p-6 space-y-4 animate-slide-up bg-omnibus-bg/30">
                  <div className="flex items-start justify-between gap-4">
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-2 text-xs text-omnibus-muted flex-1">
                      <div className="space-y-2">
                        <div>
                          <span className="text-omnibus-muted">Action Type: </span>
                          <span className="text-white font-mono">{log.action_type || 'N/A'}</span>
                        </div>
                        <div>
                          <span className="text-omnibus-muted">Execution Result: </span>
                          <span className="text-white">{log.execution_result || 'N/A'}</span>
                        </div>
                        <div>
                          <span className="text-omnibus-muted">Duration: </span>
                          <span className="text-white">{log.duration_ms ?? 0} ms</span>
                        </div>
                      </div>
                      <div className="space-y-2">
                        <div>
                          <span className="text-omnibus-muted">Execution Time: </span>
                          <span className="text-white">{log.timestamp || 'N/A'}</span>
                        </div>
                        <div>
                          <span className="text-omnibus-muted">Correlation ID: </span>
                          <span className="text-white font-mono">{log.correlation_id || 'N/A'}</span>
                        </div>
                        <div>
                          <span className="text-omnibus-muted">Execution ID: </span>
                          <span className="text-white font-mono">{log.id || 'N/A'}</span>
                        </div>
                      </div>
                    </div>
                    <button
                      onClick={() => openDetailsModal(log.id)}
                      className="shrink-0 px-3 py-1.5 rounded-lg bg-omnibus-accent/10 border border-omnibus-accent/30 text-omnibus-accent text-xs font-medium hover:bg-omnibus-accent/20 transition-colors"
                    >
                      More details
                    </button>
                  </div>

                  <div className="flex items-center gap-6 text-xs text-omnibus-muted pt-2 border-t border-omnibus-border/20">
                    <span>Tokens: {log.tokens_input || 0} in / {log.tokens_output || 0} out</span>
                    <span>Policy: {log.policy_name || 'N/A'}</span>
                    <span>Policy Result: {log.policy_result || 'N/A'}</span>
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      )}

      {detailsOpen && (
        <>
          <div className="fixed inset-0 bg-black/60 backdrop-blur-sm z-[80]" onClick={closeDetailsModal} />
          <div className="fixed inset-0 z-[90] flex items-center justify-center p-4">
            <div
              className="w-full max-w-5xl rounded-2xl p-6 max-h-[85vh] overflow-y-auto"
              style={{
                background: 'linear-gradient(135deg, rgba(26,34,53,0.98), rgba(10,14,26,0.98))',
                border: '1px solid rgba(99,102,241,0.3)',
                boxShadow: '0 0 60px rgba(99,102,241,0.15), 0 25px 50px rgba(0,0,0,0.5)',
              }}
              onClick={(e) => e.stopPropagation()}
            >
              <div className="flex items-center justify-between mb-5">
                <div>
                  <h3 className="text-lg font-semibold text-white">Agent Execution Details</h3>
                  <p className="text-xs text-omnibus-muted font-mono mt-1">{selectedLogId || ''}</p>
                </div>
                <button onClick={closeDetailsModal} className="p-1.5 rounded-lg hover:bg-white/10 text-omnibus-muted hover:text-white transition-colors">
                  <X className="w-4 h-4" />
                </button>
              </div>

              {detailsLoading ? (
                <div className="h-40 flex items-center justify-center text-omnibus-muted">
                  <Loader2 className="w-5 h-5 animate-spin mr-2" /> Loading details...
                </div>
              ) : (
                <div className="space-y-5">
                  {selectedLogDetail?.error && (
                    <div className="text-sm text-red-300 bg-red-500/10 border border-red-500/20 rounded-lg p-3">
                      {selectedLogDetail.error}
                    </div>
                  )}

                  <div className="p-4 rounded-lg bg-omnibus-surface/50 border border-omnibus-border/20">
                    <div className="text-xs uppercase tracking-wider text-omnibus-muted mb-2">Input Object</div>
                    <pre className="text-xs text-omnibus-text font-mono whitespace-pre-wrap break-words max-h-44 overflow-y-auto bg-omnibus-bg/40 p-2 rounded">
                      {asPrettyText(parseMaybeJson(selectedLogDetail?.input_data))}
                    </pre>
                  </div>

                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div className="p-4 rounded-lg bg-omnibus-surface/50 border border-omnibus-border/20">
                      <div className="text-xs uppercase tracking-wider text-omnibus-muted mb-2">Omnibus Oracle Interaction</div>
                      <div className="text-xs text-omnibus-muted mb-1 flex items-center gap-2"><Database className="w-3 h-3" /> Request (Cypher Query)</div>
                      <pre className="text-xs text-cyan-300 font-mono whitespace-pre-wrap max-h-44 overflow-y-auto bg-omnibus-bg/40 p-2 rounded">{asPrettyText(selectedLogDetail?.cypher_query)}</pre>

                      <div className="text-xs text-omnibus-muted mt-3 mb-1">Response</div>
                      <pre className="text-xs text-cyan-200 font-mono whitespace-pre-wrap max-h-36 overflow-y-auto bg-omnibus-bg/40 p-2 rounded">
                        {asPrettyText(parseMaybeJson(selectedLogDetail?.query_result) || selectedLogDetail?.query_result_summary || 'Full query response is not stored in AgentExecution; only summary is available.')}
                      </pre>
                    </div>

                    <div className="p-4 rounded-lg bg-omnibus-surface/50 border border-omnibus-border/20">
                      <div className="text-xs uppercase tracking-wider text-omnibus-muted mb-2">LLM Interaction</div>
                      <div className="text-xs text-omnibus-muted mb-1 flex items-center gap-2"><Brain className="w-3 h-3" /> Prompt Sent (Input Tokens: {selectedLogDetail?.tokens_input || 0})</div>
                      <pre className="text-xs text-purple-300 font-mono whitespace-pre-wrap max-h-36 overflow-y-auto bg-omnibus-bg/40 p-2 rounded">{asPrettyText(selectedLogDetail?.prompt)}</pre>

                      <div className="text-xs text-omnibus-muted mt-3 mb-1 flex items-center gap-2"><Zap className="w-3 h-3" /> Response Received (Output Tokens: {selectedLogDetail?.tokens_output || 0})</div>
                      <pre className="text-xs text-amber-300 font-mono whitespace-pre-wrap max-h-36 overflow-y-auto bg-omnibus-bg/40 p-2 rounded">{asPrettyText(selectedLogDetail?.llm_response)}</pre>
                    </div>
                  </div>

                  <div className="p-4 rounded-lg bg-omnibus-surface/50 border border-omnibus-border/20">
                    <div className="text-xs uppercase tracking-wider text-omnibus-muted mb-2">Omnibus Sentinel Interaction</div>
                    <div className="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
                      <div className="bg-omnibus-bg/40 p-2 rounded border border-omnibus-border/20 md:col-span-2">
                        <div className="text-omnibus-muted mb-1">OPA Request</div>
                        <pre className="text-omnibus-text whitespace-pre-wrap break-words font-mono max-h-44 overflow-y-auto">{asPrettyText(parseMaybeJson(selectedLogDetail?.opa_request) || parseMaybeJson(selectedLogDetail?.action_payload) || 'OPA request payload is not stored in AgentExecution.')}</pre>
                      </div>
                      <div className="bg-omnibus-bg/40 p-2 rounded border border-omnibus-border/20">
                        <div className="text-omnibus-muted mb-1">Policy Applied</div>
                        <div className="text-white font-mono">{selectedLogDetail?.policy_name || 'N/A'}</div>
                      </div>
                      <div className="bg-omnibus-bg/40 p-2 rounded border border-omnibus-border/20 md:col-span-3">
                        <div className="text-omnibus-muted mb-1">OPA Evaluation Result</div>
                        <div className={selectedLogDetail?.policy_result === 'ALLOW' ? 'text-emerald-400 font-semibold' : 'text-red-400 font-semibold'}>{selectedLogDetail?.policy_result || 'N/A'}</div>
                        <div className="text-omnibus-muted mt-1">{selectedLogDetail?.policy_reason || 'N/A'}</div>
                      </div>
                    </div>
                  </div>

                  <div className="p-4 rounded-lg bg-omnibus-surface/50 border border-omnibus-border/20">
                    <div className="text-xs uppercase tracking-wider text-omnibus-muted mb-2">Action Dispatcher</div>
                    <div className="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
                      <div className="bg-omnibus-bg/40 p-2 rounded border border-omnibus-border/20">
                        <div className="text-omnibus-muted mb-1">Action Type</div>
                        <div className="text-white font-mono">{selectedLogDetail?.action_type || 'N/A'}</div>
                      </div>
                      <div className="bg-omnibus-bg/40 p-2 rounded border border-omnibus-border/20 md:col-span-2">
                        <div className="text-omnibus-muted mb-1">Action Payload</div>
                        <pre className="text-omnibus-text whitespace-pre-wrap font-mono max-h-28 overflow-y-auto">{asPrettyText(parseMaybeJson(selectedLogDetail?.action_payload))}</pre>
                      </div>
                    </div>
                    <div className="mt-3 bg-omnibus-bg/40 p-2 rounded border border-omnibus-border/20 text-xs">
                      <div className="text-omnibus-muted mb-1">Action Result</div>
                      <div className="text-white">{selectedLogDetail?.execution_result || 'N/A'}</div>
                    </div>
                  </div>

                  <div className="p-4 rounded-lg bg-omnibus-bg/30 border border-omnibus-border/20 text-xs text-omnibus-muted">
                    Additional available execution fields:
                    <div className="mt-2 grid grid-cols-1 md:grid-cols-2 gap-x-8 gap-y-2">
                      <div className="space-y-2">
                        <div>Action Type: <span className="text-white font-mono">{selectedLogDetail?.action_type || 'N/A'}</span></div>
                        <div>Execution Result: <span className="text-white">{selectedLogDetail?.execution_result || 'N/A'}</span></div>
                        <div>Duration: <span className="text-white">{selectedLogDetail?.duration_ms ?? 0} ms</span></div>
                      </div>
                      <div className="space-y-2">
                        <div>Execution Time: <span className="text-white">{selectedLogDetail?.timestamp || 'N/A'}</span></div>
                        <div>Correlation ID: <span className="text-white font-mono">{selectedLogDetail?.correlation_id || 'N/A'}</span></div>
                        <div>Execution ID: <span className="text-white font-mono">{selectedLogDetail?.id || 'N/A'}</span></div>
                      </div>
                    </div>
                  </div>
                </div>
              )}
            </div>
          </div>
        </>
      )}

      {tab === 'logs' && loading && (
        <div className="glass-card p-12 text-center text-omnibus-muted">Loading logs...</div>
      )}
    </div>
  )
}
