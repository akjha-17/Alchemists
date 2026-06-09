import { useState } from 'react'
import { AlertTriangle, CheckCircle2, XCircle, Zap, Trash2, Play, Loader2, ShieldAlert, ShieldCheck } from 'lucide-react'
import { api } from '../lib/api'

type RunResult = {
  agent: string
  action_type: string
  policy_result: 'ALLOW' | 'DENY' | string
  policy_reason?: string
  critical_vulnerabilities?: number
  execution_result?: string
  result?: string
  duration_ms?: number
  model?: string
}

const PR_OPTIONS = ['PR-108', 'PR-109', 'PR-110', 'PR-111', 'PR-112', 'PR-113']

export default function LiveGovernanceDemo() {
  const [prId, setPrId] = useState('PR-108')
  const [busy, setBusy] = useState<string | null>(null)
  const [toast, setToast] = useState<{ msg: string; kind: 'ok' | 'err' } | null>(null)
  const [run, setRun] = useState<RunResult | null>(null)

  const flash = (msg: string, kind: 'ok' | 'err' = 'ok') => {
    setToast({ msg, kind })
    setTimeout(() => setToast(null), 2500)
  }

  const handleInject = async () => {
    setBusy('inject')
    try {
      await api.injectCriticalFinding(prId)
      flash(`Injected critical finding into ${prId}`, 'ok')
    } catch (e: any) {
      flash(e.message || 'Inject failed', 'err')
    } finally {
      setBusy(null)
    }
  }

  const handleClear = async () => {
    setBusy('clear')
    try {
      const r = await api.clearInjectedFindings()
      flash(`Cleared ${r?.deleted ?? 0} injected findings`, 'ok')
    } catch (e: any) {
      flash(e.message || 'Clear failed', 'err')
    } finally {
      setBusy(null)
    }
  }

  const handleRun = async () => {
    setBusy('run')
    setRun(null)
    try {
      const r = await api.executeAgentDirect('SecurityReviewer', { prId })
      // Normalize fields from AgentResponse
      const policy = r.policy_evaluation || {}
      const action = r.action || {}
      const payload = action.payload || {}
      setRun({
        agent: r.agent || 'SecurityReviewer',
        action_type: action.action_type || 'N/A',
        policy_result: policy.result === 'ALLOW' ? 'ALLOW' : 'DENY',
        policy_reason: policy.reason || '',
        critical_vulnerabilities: payload.critical_vulnerabilities,
        execution_result: r.execution_result || '',
        result: typeof r.result === 'string' ? r.result : JSON.stringify(r.result, null, 2),
      })
    } catch (e: any) {
      flash(e.message || 'Agent run failed', 'err')
    } finally {
      setBusy(null)
    }
  }

  const allow = run?.policy_result === 'ALLOW'

  return (
    <div className="glass-card p-6 border border-amber-500/20">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-amber-500/10 flex items-center justify-center">
            <Zap className="w-5 h-5 text-amber-400" />
          </div>
          <div>
            <h3 className="text-lg font-semibold text-white">Live Governance Demo</h3>
            <p className="text-xs text-omnibus-muted">
              Inject a critical finding into the live knowledge graph, then watch OPA gate the agent's action in real time.
            </p>
          </div>
        </div>
        {toast && (
          <div
            className={`text-xs px-3 py-1.5 rounded-md ${
              toast.kind === 'ok'
                ? 'bg-emerald-500/10 text-emerald-300 border border-emerald-500/20'
                : 'bg-red-500/10 text-red-300 border border-red-500/20'
            }`}
          >
            {toast.msg}
          </div>
        )}
      </div>

      {/* Controls */}
      <div className="flex flex-wrap items-end gap-3 mb-5">
        <div>
          <label className="block text-xs uppercase tracking-wider text-omnibus-muted mb-1">
            Target PR
          </label>
          <select
            value={prId}
            onChange={(e) => setPrId(e.target.value)}
            className="bg-omnibus-bg/60 border border-white/10 rounded-md px-3 py-2 text-sm text-white focus:outline-none focus:border-omnibus-accent"
          >
            {PR_OPTIONS.map((p) => (
              <option key={p} value={p}>{p}</option>
            ))}
          </select>
        </div>

        <button
          onClick={handleInject}
          disabled={!!busy}
          className="inline-flex items-center gap-2 px-3 py-2 rounded-md bg-red-500/15 hover:bg-red-500/25 text-red-300 border border-red-500/30 text-sm font-medium disabled:opacity-50"
        >
          {busy === 'inject' ? <Loader2 className="w-4 h-4 animate-spin" /> : <AlertTriangle className="w-4 h-4" />}
          Inject Critical Finding
        </button>

        <button
          onClick={handleClear}
          disabled={!!busy}
          className="inline-flex items-center gap-2 px-3 py-2 rounded-md bg-omnibus-bg/60 hover:bg-omnibus-bg text-omnibus-muted hover:text-white border border-white/10 text-sm font-medium disabled:opacity-50"
        >
          {busy === 'clear' ? <Loader2 className="w-4 h-4 animate-spin" /> : <Trash2 className="w-4 h-4" />}
          Clear Injected
        </button>

        <button
          onClick={handleRun}
          disabled={!!busy}
          className="inline-flex items-center gap-2 px-3 py-2 rounded-md bg-indigo-500/20 hover:bg-indigo-500/30 text-indigo-200 border border-indigo-500/30 text-sm font-medium disabled:opacity-50"
        >
          {busy === 'run' ? <Loader2 className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4" />}
          Run SecurityReviewer
        </button>
      </div>

      {/* Result */}
      {run ? (
        <div className="space-y-4">
          <div
            className={`flex items-center gap-3 p-4 rounded-lg border ${
              allow
                ? 'bg-emerald-500/5 border-emerald-500/30'
                : 'bg-red-500/5 border-red-500/30'
            }`}
          >
            {allow ? (
              <ShieldCheck className="w-6 h-6 text-emerald-400 flex-shrink-0" />
            ) : (
              <ShieldAlert className="w-6 h-6 text-red-400 flex-shrink-0" />
            )}
            <div className="flex-1 min-w-0">
              <div className="flex items-center gap-2 flex-wrap">
                <span className={`text-sm font-bold ${allow ? 'text-emerald-300' : 'text-red-300'}`}>
                  POLICY {run.policy_result}
                </span>
                <span className="text-xs text-omnibus-muted">·</span>
                <span className="text-sm text-white font-mono">{run.action_type}</span>
                {typeof run.critical_vulnerabilities === 'number' && (
                  <>
                    <span className="text-xs text-omnibus-muted">·</span>
                    <span
                      className={`text-xs px-2 py-0.5 rounded ${
                        run.critical_vulnerabilities > 0
                          ? 'bg-red-500/15 text-red-300'
                          : 'bg-emerald-500/15 text-emerald-300'
                      }`}
                    >
                      {run.critical_vulnerabilities} critical
                    </span>
                  </>
                )}
              </div>
              {run.policy_reason && (
                <div className="text-xs text-omnibus-muted mt-1 truncate">{run.policy_reason}</div>
              )}
            </div>
            {allow ? (
              <CheckCircle2 className="w-5 h-5 text-emerald-400" />
            ) : (
              <XCircle className="w-5 h-5 text-red-400" />
            )}
          </div>

          {run.execution_result && (
            <div className="text-xs">
              <div className="text-omnibus-muted uppercase tracking-wider mb-1">Execution</div>
              <div className="font-mono text-white/80 bg-omnibus-bg/40 p-2 rounded border border-white/5 break-words">
                {run.execution_result}
              </div>
            </div>
          )}

          {run.result && (
            <div className="text-xs">
              <div className="text-omnibus-muted uppercase tracking-wider mb-1">
                Agent Analysis
              </div>
              <pre className="font-mono text-white/80 bg-omnibus-bg/40 p-3 rounded border border-white/5 whitespace-pre-wrap max-h-64 overflow-auto">
                {run.result}
              </pre>
            </div>
          )}
        </div>
      ) : (
        <div className="text-center py-6 text-omnibus-muted text-sm border border-dashed border-white/10 rounded-lg">
          Pick a PR, optionally inject a critical finding, then click <span className="text-white">Run SecurityReviewer</span> to see policy gating live.
        </div>
      )}
    </div>
  )
}
