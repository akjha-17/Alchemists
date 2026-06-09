import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { X, Play, Clock, Cpu, GitBranch, Database, ArrowRight, Plus, Trash2, Loader2 } from 'lucide-react'
import { useNavigate } from 'react-router-dom'
import type { AgentNodeData, SubAgent } from './AgentNode'
import { api } from '../../lib/api'

const agentDependencies: Record<string, string[]> = {
  WIConstructor: ['Knowledge Graph', 'Documentation', 'Incidents'],
  PromptEngineer: ['Work Items', 'Documentation', 'Defects', 'Tests'],
  FunctionalReviewer: ['Pull Requests', 'Work Items', 'Acceptance Criteria'],
  SecurityReviewer: ['Pull Requests', 'SonarQube', 'Trivy', 'Methods'],
  TestCaseConstructor: ['Work Items', 'Historical Tests', 'Defects'],
  Documentor: ['Iterations', 'Work Items', 'Pull Requests'],
  ReleasePlanner: ['Iterations', 'Pipelines', 'Artifacts'],
  LogAnalyzer: ['Flow Metrics', 'Methods', 'Incidents'],
  SupportAgent: ['Incidents', 'Flows', 'Flow Metrics', 'Releases', 'Work Items'],

}

const agentOutputs: Record<string, string[]> = {
  WIConstructor: ['Work Items', 'Epics', 'Features', 'Stories'],
  PromptEngineer: ['Coding Prompts', 'Remediation Guidance'],
  FunctionalReviewer: ['Coverage Report', 'PR Comments', 'Gap Analysis'],
  SecurityReviewer: ['Security Report', 'Fix Recommendations', 'Gate Decision'],
  TestCaseConstructor: ['Test Plans', 'Test Suites', 'Test Cases'],
  Documentor: ['Sprint Reports', 'Release Notes', 'Doc Updates'],
  ReleasePlanner: ['Deployment Plans', 'Rollback Plans', 'Release Changes'],
  LogAnalyzer: ['Fragility Reports', 'Anomaly Alerts', 'Trend Analysis'],
  SupportAgent: ['Investigation Reports', 'Probable Causes', 'Recommended Actions'],

}

interface Props {
  agent: AgentNodeData | null
  onClose: () => void
  onUpdateSubAgents?: (agentName: string, subAgents: SubAgent[]) => void
  onDeleteAgent?: (agentName: string) => void
}

const BUILTIN_AGENTS = new Set(['WIConstructor', 'PromptEngineer', 'FunctionalReviewer', 'SecurityReviewer', 'TestCaseConstructor', 'Documentor', 'ReleasePlanner', 'LogAnalyzer', 'SupportAgent'])

export default function AgentDetailPanel({ agent, onClose, onUpdateSubAgents, onDeleteAgent }: Props) {
  const navigate = useNavigate()
  const [newSub, setNewSub] = useState({ name: '', description: '' })
  const [connectFrom, setConnectFrom] = useState<string | null>(null)
  const [saving, setSaving] = useState(false)
  const [executing, setExecuting] = useState(false)
  const [execResult, setExecResult] = useState<string | null>(null)
  const [deleting, setDeleting] = useState(false)

  if (!agent) return null

  const isDynamic = !BUILTIN_AGENTS.has(agent.name)

  const handleDelete = async () => {
    if (!confirm(`Delete agent "${agent.displayName}"? This cannot be undone.`)) return
    setDeleting(true)
    try {
      await api.unregisterAgent(agent.name)
      onDeleteAgent?.(agent.name)
      onClose()
    } catch (e: any) {
      setExecResult(`Delete failed: ${e.message}`)
    } finally {
      setDeleting(false)
    }
  }

  const deps = agentDependencies[agent.name] || []
  const outputs = agentOutputs[agent.name] || []
  const subAgents = agent.subAgents || []

  const persistSubAgents = async (updated: SubAgent[]) => {
    onUpdateSubAgents?.(agent.name, updated)
    // Persist to backend (only for dynamic agents, but try for all)
    try {
      await api.updateSubAgents(
        agent.name,
        updated.map((s) => ({
          id: s.id,
          name: s.name,
          description: s.description,
          connected_to: s.connectedTo || [],
        }))
      )
    } catch {
      // Non-dynamic agents won't have a registry entry — that's fine
    }
  }

  const addSubAgent = async () => {
    if (!newSub.name.trim()) return
    setSaving(true)
    const sa: SubAgent = {
      id: `sub_${Date.now()}`,
      name: newSub.name.trim(),
      description: newSub.description.trim(),
      connectedTo: [],
    }
    await persistSubAgents([...subAgents, sa])
    setNewSub({ name: '', description: '' })
    setSaving(false)
  }

  const removeSubAgent = async (id: string) => {
    const updated = subAgents
      .filter((s) => s.id !== id)
      .map((s) => ({ ...s, connectedTo: s.connectedTo?.filter((c) => c !== id) }))
    await persistSubAgents(updated)
  }

  const connectSubAgents = async (toId: string) => {
    if (!connectFrom || connectFrom === toId) { setConnectFrom(null); return }
    const updated = subAgents.map((s) => {
      if (s.id === connectFrom) {
        const existing = s.connectedTo || []
        if (!existing.includes(toId)) return { ...s, connectedTo: [...existing, toId] }
      }
      return s
    })
    await persistSubAgents(updated)
    setConnectFrom(null)
  }

  const executeAgent = async () => {
    setExecuting(true)
    setExecResult(null)
    try {
      const res = await api.executeAgentDirect(agent.name, { prompt: `Execute ${agent.displayName} analysis` })
      setExecResult(res.result || res.error || 'Completed')
    } catch (e: any) {
      setExecResult(`Error: ${e.message}`)
    } finally {
      setExecuting(false)
    }
  }

  const executeSubAgentChain = async () => {
    setExecuting(true)
    setExecResult(null)
    try {
      const res = await api.executeSubAgents(agent.name, { prompt: `Run sub-agent chain for ${agent.displayName}` })
      const summaries = Object.entries(res.results || {})
        .map(([id, result]) => `**${id}**: ${String(result).slice(0, 200)}`)
        .join('\n\n')
      setExecResult(summaries || 'Sub-agents executed (no output)')
    } catch (e: any) {
      setExecResult(`Error: ${e.message}`)
    } finally {
      setExecuting(false)
    }
  }

  return (
    <AnimatePresence>
      {agent && (
        <>
          {/* Backdrop */}
          <motion.div
            className="fixed inset-0 bg-black/60 backdrop-blur-sm z-40"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={onClose}
          />

          {/* Panel */}
          <motion.div
            className="fixed inset-x-4 top-[10%] bottom-[10%] md:inset-x-auto md:left-[15%] md:right-[15%] z-50 overflow-hidden rounded-2xl"
            style={{
              background: 'linear-gradient(135deg, rgba(26,34,53,0.98), rgba(10,14,26,0.98))',
              border: `1px solid ${agent.glowColor}40`,
              boxShadow: `0 0 60px ${agent.glowColor}20, 0 25px 50px rgba(0,0,0,0.5)`,
            }}
            initial={{ opacity: 0, scale: 0.8, y: 40 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.9, y: 20 }}
            transition={{ type: 'spring', stiffness: 300, damping: 25 }}
          >
            {/* Top glow bar */}
            <div
              className="h-1 w-full"
              style={{ background: `linear-gradient(90deg, transparent, ${agent.glowColor}, transparent)` }}
            />

            <div className="p-8 h-full overflow-y-auto">
              {/* Header */}
              <div className="flex items-start justify-between mb-8">
                <div className="flex items-center gap-4">
                  <motion.div
                    className="w-16 h-16 rounded-xl flex items-center justify-center"
                    style={{
                      background: `linear-gradient(135deg, ${agent.color}30, ${agent.color}10)`,
                      border: `2px solid ${agent.glowColor}`,
                      boxShadow: `0 0 30px ${agent.glowColor}30`,
                    }}
                    animate={{ rotate: [0, 5, -5, 0] }}
                    transition={{ duration: 4, repeat: Infinity }}
                  >
                    <Cpu className="w-8 h-8" style={{ color: agent.glowColor }} />
                  </motion.div>
                  <div>
                    <div className="flex items-center gap-2">
                      <h2 className="text-2xl font-bold text-white">{agent.displayName}</h2>
                      <span className={`text-[10px] px-2 py-0.5 rounded-full font-semibold ${isDynamic ? 'bg-amber-500/20 text-amber-400 border border-amber-500/30' : 'bg-indigo-500/20 text-indigo-400 border border-indigo-500/30'}`}>
                        {isDynamic ? 'CUSTOM' : 'BUILT-IN'}
                      </span>
                    </div>
                    <p className="text-sm text-omnibus-muted mt-1">{agent.description}</p>
                  </div>
                </div>
                <button
                  onClick={onClose}
                  className="p-2 rounded-lg hover:bg-white/10 text-omnibus-muted hover:text-white transition-colors"
                >
                  <X className="w-5 h-5" />
                </button>
              </div>

              {/* Stats row */}
              <div className="grid grid-cols-3 gap-4 mb-8">
                <div className="p-4 rounded-xl bg-white/5 border border-white/10">
                  <div className="text-xs text-omnibus-muted uppercase tracking-wider">Status</div>
                  <div className="mt-1 flex items-center gap-2">
                    <div className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
                    <span className="text-sm font-semibold text-white capitalize">{agent.status}</span>
                  </div>
                </div>
                <div className="p-4 rounded-xl bg-white/5 border border-white/10">
                  <div className="text-xs text-omnibus-muted uppercase tracking-wider">Engine</div>
                  <div className="mt-1 text-sm font-semibold text-white">
                    {agent.requires_llm ? 'Azure GPT-4o-mini' : 'Pure Graph'}
                  </div>
                </div>
                <div className="p-4 rounded-xl bg-white/5 border border-white/10">
                  <div className="text-xs text-omnibus-muted uppercase tracking-wider">Governance</div>
                  <div className="mt-1 text-sm font-semibold text-white">OPA + Rego</div>
                </div>
              </div>

              {/* Dependencies & Outputs */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
                {/* Inputs */}
                <div>
                  <h3 className="text-sm font-semibold text-white mb-3 flex items-center gap-2">
                    <Database className="w-4 h-4 text-cyan-400" />
                    Knowledge Inputs
                  </h3>
                  <div className="space-y-2">
                    {deps.map((d) => (
                      <motion.div
                        key={d}
                        className="flex items-center gap-2 px-3 py-2 rounded-lg bg-cyan-500/5 border border-cyan-500/20"
                        initial={{ x: -20, opacity: 0 }}
                        animate={{ x: 0, opacity: 1 }}
                        transition={{ delay: 0.1 }}
                      >
                        <GitBranch className="w-3 h-3 text-cyan-400" />
                        <span className="text-xs text-cyan-200">{d}</span>
                      </motion.div>
                    ))}
                  </div>
                </div>

                {/* Outputs */}
                <div>
                  <h3 className="text-sm font-semibold text-white mb-3 flex items-center gap-2">
                    <ArrowRight className="w-4 h-4 text-indigo-400" />
                    Agent Outputs
                  </h3>
                  <div className="space-y-2">
                    {outputs.map((o) => (
                      <motion.div
                        key={o}
                        className="flex items-center gap-2 px-3 py-2 rounded-lg bg-indigo-500/5 border border-indigo-500/20"
                        initial={{ x: 20, opacity: 0 }}
                        animate={{ x: 0, opacity: 1 }}
                        transition={{ delay: 0.1 }}
                      >
                        <ArrowRight className="w-3 h-3 text-indigo-400" />
                        <span className="text-xs text-indigo-200">{o}</span>
                      </motion.div>
                    ))}
                  </div>
                </div>
              </div>

              {/* Execution Flow */}
              <div className="mb-8">
                <h3 className="text-sm font-semibold text-white mb-3 flex items-center gap-2">
                  <Clock className="w-4 h-4 text-amber-400" />
                  Execution Pipeline
                </h3>
                <div className="flex items-center gap-2 flex-wrap">
                  {['Graph Query', 'Context Assembly', 'Prompt Build', agent.requires_llm ? 'LLM Invoke' : 'Graph Process', 'Action Create', 'Policy Gate', 'Execute'].map((step, i) => (
                    <div key={step} className="flex items-center gap-2">
                      <div className="px-3 py-1.5 rounded-md bg-white/5 border border-white/10 text-xs text-white">
                        {step}
                      </div>
                      {i < 6 && <ArrowRight className="w-3 h-3 text-omnibus-muted" />}
                    </div>
                  ))}
                </div>
              </div>

              {/* Sub-Agents Section */}
              <div className="mb-8">
                <h3 className="text-sm font-semibold text-white mb-3 flex items-center gap-2">
                  <Cpu className="w-4 h-4 text-purple-400" />
                  Sub-Agents
                  <span className="text-[10px] text-omnibus-muted ml-2">
                    (Plug-and-play microservices within this agent)
                  </span>
                </h3>

                {/* Sub-agent graph visualization */}
                {subAgents.length > 0 ? (
                  <div className="relative p-4 rounded-xl bg-white/[0.02] border border-white/10 mb-3 min-h-[120px]">
                    <div className="flex flex-wrap gap-3">
                      {subAgents.map((sa) => (
                        <motion.div
                          key={sa.id}
                          className={`relative px-3 py-2 rounded-lg border text-xs cursor-pointer transition-all ${
                            connectFrom === sa.id
                              ? 'bg-purple-500/20 border-purple-400/60 text-purple-200'
                              : 'bg-white/5 border-white/15 text-white hover:border-purple-400/40'
                          }`}
                          whileHover={{ scale: 1.05 }}
                          onClick={() => connectFrom ? connectSubAgents(sa.id) : setConnectFrom(sa.id)}
                          layout
                        >
                          <div className="font-semibold">{sa.name}</div>
                          {sa.description && (
                            <div className="text-[10px] text-omnibus-muted mt-0.5">{sa.description}</div>
                          )}
                          {sa.connectedTo && sa.connectedTo.length > 0 && (
                            <div className="text-[9px] text-purple-400 mt-1">
                              → {sa.connectedTo.map((id) => subAgents.find((s) => s.id === id)?.name).filter(Boolean).join(', ')}
                            </div>
                          )}
                          <button
                            className="absolute -top-1.5 -right-1.5 w-4 h-4 rounded-full bg-red-500/80 flex items-center justify-center opacity-0 hover:opacity-100 transition-opacity"
                            onClick={(e) => { e.stopPropagation(); removeSubAgent(sa.id) }}
                          >
                            <X className="w-2.5 h-2.5 text-white" />
                          </button>
                        </motion.div>
                      ))}
                    </div>
                    {connectFrom && (
                      <div className="absolute bottom-2 left-4 text-[10px] text-purple-300 animate-pulse">
                        Click another sub-agent to connect, or click same to cancel
                      </div>
                    )}
                  </div>
                ) : (
                  <div className="p-4 rounded-xl border border-dashed border-white/10 text-center text-xs text-omnibus-muted mb-3">
                    No sub-agents yet. Add one below to extend this agent's capability.
                  </div>
                )}

                {/* Add sub-agent form */}
                <div className="flex items-center gap-2">
                  <input
                    className="flex-1 px-3 py-2 bg-omnibus-bg/50 border border-omnibus-border rounded-lg text-xs text-white placeholder-omnibus-muted/50 focus:outline-none focus:border-purple-500"
                    placeholder="Sub-agent name"
                    value={newSub.name}
                    onChange={(e) => setNewSub({ ...newSub, name: e.target.value })}
                  />
                  <input
                    className="flex-1 px-3 py-2 bg-omnibus-bg/50 border border-omnibus-border rounded-lg text-xs text-white placeholder-omnibus-muted/50 focus:outline-none focus:border-purple-500"
                    placeholder="Description (optional)"
                    value={newSub.description}
                    onChange={(e) => setNewSub({ ...newSub, description: e.target.value })}
                  />
                  <button
                    onClick={addSubAgent}
                    disabled={!newSub.name.trim() || saving}
                    className="px-3 py-2 rounded-lg bg-purple-500/20 hover:bg-purple-500/30 border border-purple-500/30 text-purple-200 text-xs font-medium disabled:opacity-40 transition-all"
                  >
                    {saving ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Plus className="w-3.5 h-3.5" />}
                  </button>
                </div>

                {/* Execute sub-agent chain */}
                {subAgents.length > 0 && (
                  <button
                    onClick={executeSubAgentChain}
                    disabled={executing}
                    className="mt-3 w-full py-2 rounded-lg bg-purple-500/10 hover:bg-purple-500/20 border border-purple-500/20 text-purple-200 text-xs font-medium disabled:opacity-40 transition-all flex items-center justify-center gap-2"
                  >
                    {executing ? <Loader2 className="w-3 h-3 animate-spin" /> : <Play className="w-3 h-3" />}
                    Execute Sub-Agent Chain (DAG)
                  </button>
                )}
              </div>

              {/* Execution result */}
              {execResult && (
                <div className="mb-8 p-4 rounded-xl bg-white/[0.03] border border-white/10 max-h-[200px] overflow-y-auto">
                  <h4 className="text-xs font-semibold text-amber-400 mb-2">Execution Result</h4>
                  <pre className="text-[11px] text-omnibus-muted whitespace-pre-wrap">{execResult}</pre>
                </div>
              )}

              {/* Action buttons */}
              <div className="flex gap-3">
                <motion.button
                  onClick={executeAgent}
                  disabled={executing}
                  className="flex-1 py-3 rounded-xl font-semibold text-white flex items-center justify-center gap-2"
                  style={{
                    background: `linear-gradient(135deg, ${agent.color}60, ${agent.color}30)`,
                    border: `1px solid ${agent.glowColor}60`,
                  }}
                  whileHover={{ scale: 1.02, boxShadow: `0 0 30px ${agent.glowColor}40` }}
                  whileTap={{ scale: 0.98 }}
                >
                  {executing ? <Loader2 className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4" />}
                  Execute {agent.displayName}
                </motion.button>
                <motion.button
                  onClick={() => navigate(`/agents/${agent.name}`)}
                  className="px-6 py-3 rounded-xl font-semibold text-omnibus-muted border border-white/10 hover:border-white/20 hover:text-white transition-colors"
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                >
                  Full View →
                </motion.button>
                {isDynamic && (
                  <motion.button
                    onClick={handleDelete}
                    disabled={deleting}
                    className="px-4 py-3 rounded-xl font-semibold text-red-400 border border-red-500/20 hover:border-red-500/50 hover:bg-red-500/10 transition-colors flex items-center gap-2"
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                  >
                    {deleting ? <Loader2 className="w-4 h-4 animate-spin" /> : <Trash2 className="w-4 h-4" />}
                    Delete
                  </motion.button>
                )}
              </div>
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  )
}
