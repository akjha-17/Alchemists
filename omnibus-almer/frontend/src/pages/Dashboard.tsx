import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { Bot, Database, Shield, Activity, GitBranch, AlertTriangle, CheckCircle2, XCircle } from 'lucide-react'
import { api } from '../lib/api'
import LiveGovernanceDemo from '../components/LiveGovernanceDemo'

export default function Dashboard() {
  const [stats, setStats] = useState<any>(null)
  const [logs, setLogs] = useState<any[]>([])
  const [agentCount, setAgentCount] = useState<number | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    Promise.all([
      api.getGraphStats().catch(() => ({ nodes: [], relationships: [] })),
      api.getLogs(10).catch(() => ({ records: [] })),
      api.getAgents().catch(() => [] as any[]),
    ]).then(([graphStats, logsData, agents]) => {
      setStats(graphStats)
      setLogs(logsData.records || [])
      setAgentCount(Array.isArray(agents) ? agents.length : 0)
      setLoading(false)
    })
  }, [])

  const totalNodes = stats?.nodes?.reduce((s: number, n: any) => s + (n.count || 0), 0) || 0
  const totalRels = stats?.relationships?.reduce((s: number, r: any) => s + (r.count || 0), 0) || 0

  // Derive stats from graph node counts
  const getNodeCount = (label: string) => stats?.nodes?.find((n: any) => n.label === label)?.count || 0
  const wiCount = getNodeCount('WorkItem')
  const prCount = getNodeCount('PullRequest')
  const findingsCount = getNodeCount('SecurityFinding')
  const flowCount = getNodeCount('Flow')
  const iterCount = getNodeCount('Iteration')
  const policyCount = stats?.relationships ? 5 : 4  // 5 rego files

  return (
    <div className="space-y-8 animate-fade-in">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white">
          Platform Overview
        </h1>
        <p className="text-omnibus-muted mt-1">
          Knowledge Graph–powered ALM with governed AI agents
        </p>
      </div>

      {/* Three Planes */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Link to="/agents" className="stat-card group hover:border-indigo-500/40 transition-all duration-300">
          <div className="flex items-center justify-between mb-4">
            <div className="w-12 h-12 rounded-xl bg-indigo-500/10 flex items-center justify-center group-hover:bg-indigo-500/20 transition-colors">
              <Bot className="w-6 h-6 text-indigo-400" />
            </div>
            <span className="text-xs uppercase tracking-wider text-omnibus-muted">Plane 1</span>
          </div>
          <h3 className="text-lg font-semibold text-white">ALMEer</h3>
          <p className="text-sm text-omnibus-muted mt-1">Application & Agent Plane</p>
          <div className="mt-4 flex items-center gap-4">
            <div className="text-2xl font-bold text-indigo-400">{loading || agentCount === null ? '...' : agentCount}</div>
            <div className="text-xs text-omnibus-muted">Active Agents</div>
          </div>
        </Link>

        <Link to="/graph" className="stat-card group hover:border-cyan-500/40 transition-all duration-300">
          <div className="flex items-center justify-between mb-4">
            <div className="w-12 h-12 rounded-xl bg-cyan-500/10 flex items-center justify-center group-hover:bg-cyan-500/20 transition-colors">
              <Database className="w-6 h-6 text-cyan-400" />
            </div>
            <span className="text-xs uppercase tracking-wider text-omnibus-muted">Plane 2</span>
          </div>
          <h3 className="text-lg font-semibold text-white">Omnibus Oracle</h3>
          <p className="text-sm text-omnibus-muted mt-1">Knowledge & Data Plane</p>
          <div className="mt-4 flex items-center gap-4">
            <div className="text-2xl font-bold text-cyan-400">{loading ? '...' : totalNodes}</div>
            <div className="text-xs text-omnibus-muted">Graph Nodes</div>
            <div className="text-2xl font-bold text-cyan-400">{loading ? '...' : totalRels}</div>
            <div className="text-xs text-omnibus-muted">Relationships</div>
          </div>
        </Link>

        <Link to="/policies" className="stat-card group hover:border-emerald-500/40 transition-all duration-300">
          <div className="flex items-center justify-between mb-4">
            <div className="w-12 h-12 rounded-xl bg-emerald-500/10 flex items-center justify-center group-hover:bg-emerald-500/20 transition-colors">
              <Shield className="w-6 h-6 text-emerald-400" />
            </div>
            <span className="text-xs uppercase tracking-wider text-omnibus-muted">Plane 3</span>
          </div>
          <h3 className="text-lg font-semibold text-white">Omnibus Sentinel</h3>
          <p className="text-sm text-omnibus-muted mt-1">Governance & Control Plane</p>
          <div className="mt-4 flex items-center gap-4">
            <div className="text-2xl font-bold text-emerald-400">{policyCount}</div>
            <div className="text-xs text-omnibus-muted">Active Policies</div>
          </div>
        </Link>
      </div>

      {/* Quick Stats Row */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">Work Items</div>
          <div className="text-2xl font-bold text-white mt-1">{loading ? '...' : wiCount}</div>
          <div className="text-xs text-emerald-400 mt-1">{iterCount} iterations</div>
        </div>
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">Pull Requests</div>
          <div className="text-2xl font-bold text-white mt-1">{loading ? '...' : prCount}</div>
          <div className="text-xs text-amber-400 mt-1">Linked to WIs</div>
        </div>
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">Security Findings</div>
          <div className="text-2xl font-bold text-white mt-1">{loading ? '...' : findingsCount}</div>
          <div className="text-xs text-red-400 mt-1">{findingsCount > 0 ? 'Active' : 'None'}</div>
        </div>
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">Flows Monitored</div>
          <div className="text-2xl font-bold text-white mt-1">{loading ? '...' : flowCount}</div>
          <div className="text-xs text-cyan-400 mt-1">Daily metrics tracked</div>
        </div>
      </div>

      {/* Live Governance Demo */}
      <LiveGovernanceDemo />

      {/* Recent Activity */}
      <div className="glass-card p-6">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-lg font-semibold text-white">Recent Agent Executions</h3>
          <Link to="/logs?tab=logs" className="text-sm text-omnibus-accent hover:text-omnibus-accent-glow transition-colors">
            View all →
          </Link>
        </div>
        {logs.length === 0 ? (
          <div className="text-center py-8 text-omnibus-muted">
            <Bot className="w-12 h-12 mx-auto mb-3 opacity-30" />
            <p>No agent executions yet. Run an agent to see activity here.</p>
          </div>
        ) : (
          <div className="space-y-3">
            {logs.slice(0, 5).map((log: any, i: number) => (
              <div key={i} className="flex items-center gap-4 p-3 rounded-lg bg-omnibus-bg/30 hover:bg-omnibus-bg/50 transition-colors">
                <div className={`w-8 h-8 rounded-lg flex items-center justify-center ${
                  log.policy_result === 'ALLOW' ? 'bg-emerald-500/10' : 'bg-red-500/10'
                }`}>
                  {log.policy_result === 'ALLOW' ? (
                    <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                  ) : (
                    <XCircle className="w-4 h-4 text-red-400" />
                  )}
                </div>
                <div className="flex-1 min-w-0">
                  <div className="text-sm font-medium text-white truncate">{log.agent}</div>
                  <div className="text-xs text-omnibus-muted">{log.action_type || 'N/A'}</div>
                </div>
                <div className="text-xs text-omnibus-muted font-mono">{log.duration_ms}ms</div>
                <span className={log.policy_result === 'ALLOW' ? 'badge-success' : 'badge-danger'}>
                  {log.policy_result || 'N/A'}
                </span>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
