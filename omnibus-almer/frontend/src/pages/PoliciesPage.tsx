import { useEffect, useState } from 'react'
import {
  Shield,
  Play,
  CheckCircle2,
  XCircle,
  X,
  Loader2,
  ChevronDown,
  ChevronRight,
  Zap,
  Send,
  Plus,
} from 'lucide-react'
import { api } from '../lib/api'

type PoliciesTab = 'policies' | 'actions'

type ActionCatalogItem = {
  actionType: string
  description: string
  applicablePolicySets: { name: string; rationale: string }[]
}

const ACTIONS_SESSION_STORAGE_KEY = 'omnibus.policies.actions.catalog.v1'

// Known input fields per policy for the interactive tester
const policyInputSchema: Record<string, { fields: { key: string; label: string; type: 'number' | 'boolean' | 'text'; default: any }[] }> = {
  'omnibus/actions': {
    fields: [
      { key: 'source_agent', label: 'Agent Name', type: 'text', default: 'WIConstructor' },
      { key: 'action_type', label: 'Action Type', type: 'text', default: 'CREATE_WORK_ITEM' },
    ],
  },
  'omnibus/security': {
    fields: [
      { key: 'critical_vulnerabilities', label: 'Critical Vulnerabilities', type: 'number', default: 0 },
      { key: 'action_type', label: 'Action Type', type: 'text', default: 'APPROVE_PR' },
      { key: 'source_agent', label: 'Agent Name', type: 'text', default: 'SecurityReviewer' },
    ],
  },
  'omnibus/testing': {
    fields: [
      { key: 'coverage', label: 'Test Coverage (%)', type: 'number', default: 85 },
      { key: 'action_type', label: 'Action Type', type: 'text', default: 'STORE_TEST_PLAN' },
      { key: 'source_agent', label: 'Agent Name', type: 'text', default: 'TestCaseConstructor' },
    ],
  },
  'omnibus/deployment': {
    fields: [
      { key: 'qa_approved', label: 'QA Approved', type: 'boolean', default: true },
      { key: 'security_gate_passed', label: 'Security Gate Passed', type: 'boolean', default: true },
      { key: 'action_type', label: 'Action Type', type: 'text', default: 'STORE_DEPLOYMENT_PLAN' },
    ],
  },
}

const actionCatalog: ActionCatalogItem[] = [
  {
    actionType: 'CREATE_WORK_ITEM',
    description: 'Creates a new Azure DevOps work item from agent output.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Validates source agent and action intent before side effects.' },
    ],
  },
  {
    actionType: 'ADD_PR_COMMENT',
    description: 'Posts an review comment or security report on a pull request.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Ensures only approved agents can publish repository feedback.' },
      { name: 'omnibus/security', rationale: 'Can enforce blocking/allowing based on vulnerability severity.' },
    ],
  },
  {
    actionType: 'CREATE_BUG',
    description: 'Creates a defect work item when agent uses a security issue as input.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Controls agent authorization for bug creation actions.' },
      { name: 'omnibus/security', rationale: 'Can enforce blocking/allowing based on vulnerability severity.' },
    ],
  },
  {
    actionType: 'STORE_PROMPT',
    description: 'Stores generated prompts and prompt variants for work-items.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Gates prompt persistence and ownership metadata checks.' },
    ],
  },
  {
    actionType: 'CREATE_TEST_PLAN',
    description: 'Creates Test Suites and Test Cases.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Validates write intent and originating agent identity.' },
      { name: 'omnibus/testing', rationale: 'Applies quality thresholds such as minimum coverage requirements.' },
    ],
  },
  {
    actionType: 'STORE_RELEASE_NOTES',
    description: 'Saves generated release notes at the end of an iteration.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Controls which agent publish and persist release documentation.' },
    ],
  },
  {
    actionType: 'STORE_SPRINT_REPORT',
    description: 'Stores generated sprint report at the end of an iteration.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Ensures reporting artifacts are stored only by approved agents.' },
    ],
  },
  {
    actionType: 'STORE_DEPLOYMENT_PLAN',
    description: 'Persists rollout and rollback steps for deployment execution.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Authorizes persistence of operational deployment instructions.' },
      { name: 'omnibus/testing', rationale: 'Applies quality thresholds such as minimum coverage requirements.' },
      { name: 'omnibus/security', rationale: 'Can enforce blocking/allowing based on vulnerability severity.' },
      { name: 'omnibus/deployment', rationale: 'Enforces release gates like environment-readiness checks before allow.' },
    ],
  },
  {
    actionType: 'STORE_ANALYSIS',
    description: 'Stores analytical outputs generated from logs, metrics, or traces.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Validates analysis persistence permissions by agent role.' },
    ],
  },
  {
    actionType: 'STORE_INVESTIGATION',
    description: 'Persists incident investigation notes and diagnostic findings.',
    applicablePolicySets: [
      { name: 'omnibus/actions', rationale: 'Controls write permissions for incident knowledge artifacts.' },
    ],
  },
  {
    actionType: 'QUERY_GRAPHQL',
    description: 'Queries Omnibus Oracle knowledge graph through GraphQL read APIs.',
    applicablePolicySets: [],
  },
]

const getInitialActions = (): ActionCatalogItem[] => {
  try {
    const raw = window.sessionStorage.getItem(ACTIONS_SESSION_STORAGE_KEY)
    if (!raw) {
      return actionCatalog
    }

    const parsed = JSON.parse(raw)
    if (!Array.isArray(parsed)) {
      return actionCatalog
    }

    const parsedActions = parsed as ActionCatalogItem[]
    const merged = [...parsedActions]
    actionCatalog.forEach((catalogAction) => {
      if (!merged.some((a) => a.actionType === catalogAction.actionType)) {
        merged.push(catalogAction)
      }
    })
    return merged
  } catch {
    return actionCatalog
  }
}

export default function PoliciesPage() {
  const [policies, setPolicies] = useState<any[]>([])
  const [actions, setActions] = useState<ActionCatalogItem[]>(() => getInitialActions())
  const [agents, setAgents] = useState<{ name: string; displayName: string }[]>([])
  const [testResults, setTestResults] = useState<any[]>([])
  const [testing, setTesting] = useState(false)
  const [expandedPolicy, setExpandedPolicy] = useState<string | null>(null)
  const [expandedAction, setExpandedAction] = useState<string | null>(null)
  const [policyPopupAction, setPolicyPopupAction] = useState<string | null>(null)
  const [newPolicySetName, setNewPolicySetName] = useState('')
  const [newPolicyRationale, setNewPolicyRationale] = useState('')
  const [tab, setTab] = useState<PoliciesTab>('policies')
  const [policyInputs, setPolicyInputs] = useState<Record<string, any>>({})
  const [policyResult, setPolicyResult] = useState<Record<string, any>>({})
  const [evaluating, setEvaluating] = useState<string | null>(null)

  useEffect(() => {
    api.getPolicies().then((data) => setPolicies(data.policies || []))
    api.getAgents()
      .then((data) => {
        const mapped = (data || []).map((agent: any) => ({
          name: agent.name,
          displayName: agent.display_name || agent.displayName || agent.name,
        }))
        setAgents(mapped)
      })
      .catch(() => setAgents([]))
  }, [])

  useEffect(() => {
    try {
      window.sessionStorage.setItem(ACTIONS_SESSION_STORAGE_KEY, JSON.stringify(actions))
    } catch {
      // Ignore storage failures and keep in-memory behavior.
    }
  }, [actions])

  const runTests = async () => {
    setTesting(true)
    try {
      const result = await api.testPolicies()
      setTestResults(result.scenarios || [])
    } catch (e) {
      console.error(e)
    }
    setTesting(false)
  }

  const togglePolicy = (name: string) => {
    if (expandedPolicy === name) {
      setExpandedPolicy(null)
    } else {
      setExpandedPolicy(name)
      // Initialize inputs with defaults if not already set
      if (!policyInputs[name]) {
        const schema = policyInputSchema[name]
        if (schema) {
          const defaults: Record<string, any> = {}
          schema.fields.forEach((f) => { defaults[f.key] = f.default })
          setPolicyInputs((prev) => ({ ...prev, [name]: defaults }))
        }
      }
    }
  }

  const updatePolicyInput = (policyName: string, key: string, value: any) => {
    setPolicyInputs((prev) => ({
      ...prev,
      [policyName]: { ...prev[policyName], [key]: value },
    }))
  }

  const evaluatePolicy = async (policyName: string) => {
    setEvaluating(policyName)
    try {
      const input = policyInputs[policyName] || {}
      const result = await api.evaluatePolicy(policyName, input)
      setPolicyResult((prev) => ({ ...prev, [policyName]: result }))
    } catch (e: any) {
      setPolicyResult((prev) => ({ ...prev, [policyName]: { result: 'ERROR', reason: e.message } }))
    }
    setEvaluating(null)
  }

  const toggleAction = (actionType: string) => {
    setExpandedAction((prev) => (prev === actionType ? null : actionType))
    setPolicyPopupAction(null)
  }

  const selectedPopupAction = actions.find((action) => action.actionType === policyPopupAction) || null

  const availablePolicySetOptions = Array.from(
    new Set([
      ...policies.map((policy) => policy.name),
      ...actions.flatMap((action) => action.applicablePolicySets.map((set) => set.name)),
    ])
  ).sort()

  const selectedPopupActionPolicyNames = selectedPopupAction?.applicablePolicySets.map((set) => set.name) || []
  const modalCandidateOptions = availablePolicySetOptions.filter((name) => !selectedPopupActionPolicyNames.includes(name))
  const canSaveNewPolicySet = Boolean(newPolicySetName) && Boolean(newPolicyRationale.trim())
  const actionTypeOptions = Array.from(new Set(actions.map((action) => action.actionType))).sort()

  const openAddPolicyPopup = (actionType: string) => {
    setPolicyPopupAction(actionType)
    setNewPolicySetName('')
    setNewPolicyRationale('')
  }

  const closeAddPolicyPopup = () => {
    setPolicyPopupAction(null)
    setNewPolicySetName('')
    setNewPolicyRationale('')
  }

  const savePolicySetForAction = () => {
    if (!policyPopupAction || !newPolicySetName || !newPolicyRationale.trim()) {
      return
    }

    setActions((prev) =>
      prev.map((action) => {
        if (action.actionType !== policyPopupAction) {
          return action
        }

        const alreadyExists = action.applicablePolicySets.some(
          (policySet) => policySet.name === newPolicySetName
        )

        if (alreadyExists) {
          return action
        }

        return {
          ...action,
          applicablePolicySets: [
            ...action.applicablePolicySets,
            { name: newPolicySetName, rationale: newPolicyRationale.trim() },
          ],
        }
      })
    )

    closeAddPolicyPopup()
  }

  return (
    <div className="space-y-8 animate-fade-in">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-white">Omnibus Sentinel: Governance Engine</h1>
          <p className="text-omnibus-muted mt-1">
            OPA/Rego policy evaluation
          </p>
        </div>
        {tab === 'policies' && (
          <button onClick={runTests} disabled={testing} className="btn-primary flex items-center gap-2">
            {testing ? <Loader2 className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4" />}
            Run Policy Scenarios
          </button>
        )}
      </div>

      <div className="flex gap-2 border-b border-omnibus-border/30 pb-2">
        {(['policies', 'actions'] as const).map((t) => (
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

      {tab === 'policies' && (
        <>
          {/* Policy Cards — clickable to expand */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 items-start">
            {policies.map((policy) => {
              const ownershipLabel = policy.ownership || 'Owner'
              const requirementLabel = policy.requirement || 'Optional'
              return (
              <div key={policy.name} className="glass-card overflow-hidden self-start">
                {/* Header — clickable */}
                <div
                  className="p-6 cursor-pointer hover:bg-white/[0.02] transition-colors"
                  onClick={() => togglePolicy(policy.name)}
                >
                  <div className="flex items-center gap-3">
                    <div className="w-10 h-10 rounded-xl bg-emerald-500/10 flex items-center justify-center">
                      <Shield className="w-5 h-5 text-emerald-400" />
                    </div>
                    <div className="flex-1">
                      <h3 className="text-sm font-semibold text-white">{policy.name}</h3>
                      <p className="text-xs text-omnibus-muted">{policy.description}</p>
                    </div>
                    {expandedPolicy === policy.name ? (
                      <ChevronDown className="w-4 h-4 text-omnibus-muted" />
                    ) : (
                      <ChevronRight className="w-4 h-4 text-omnibus-muted" />
                    )}
                  </div>
                  <div className="flex gap-2 mt-3">
                    <code className="text-sm px-3 py-1.5 bg-omnibus-bg/70 border border-omnibus-border/60 rounded-lg text-omnibus-accent font-mono font-medium">
                      {ownershipLabel}
                    </code>
                    <code className="text-sm px-3 py-1.5 bg-omnibus-bg/70 border border-omnibus-border/60 rounded-lg text-omnibus-accent font-mono font-medium">
                      {requirementLabel}
                    </code>
                  </div>
                </div>

                {/* Expanded — Interactive Policy Tester */}
                {expandedPolicy === policy.name && policyInputSchema[policy.name] && (
                  <div className="border-t border-omnibus-border/20 p-6 bg-omnibus-bg/20">
                    <div className="flex items-center gap-2 mb-4">
                      <Zap className="w-4 h-4 text-amber-400" />
                      <span className="text-sm font-medium text-white">Test this policy</span>
                    </div>
                    <div className="grid grid-cols-1 gap-3 mb-4">
                      {policyInputSchema[policy.name].fields.map((field) => (
                        <div key={field.key} className="flex items-center gap-3">
                          <label className="text-xs text-omnibus-muted min-w-[140px]">{field.label}</label>
                          {field.type === 'boolean' ? (
                            <select
                              className="flex-1 px-3 py-1.5 rounded-lg bg-omnibus-bg/60 border border-omnibus-border/40 text-white text-xs"
                              value={String(policyInputs[policy.name]?.[field.key] ?? field.default)}
                              onChange={(e) => updatePolicyInput(policy.name, field.key, e.target.value === 'true')}
                            >
                              <option value="true">true</option>
                              <option value="false">false</option>
                            </select>
                          ) : field.key === 'source_agent' ? (
                            <select
                              className="flex-1 px-3 py-1.5 rounded-lg bg-omnibus-bg/60 border border-omnibus-border/40 text-white text-xs"
                              value={policyInputs[policy.name]?.[field.key] ?? field.default}
                              onChange={(e) => updatePolicyInput(policy.name, field.key, e.target.value)}
                            >
                              <option value="" disabled>Select agent</option>
                              {agents.map((agent) => (
                                <option key={agent.name} value={agent.name}>{agent.displayName}</option>
                              ))}
                            </select>
                          ) : field.key === 'action_type' ? (
                            <select
                              className="flex-1 px-3 py-1.5 rounded-lg bg-omnibus-bg/60 border border-omnibus-border/40 text-white text-xs"
                              value={policyInputs[policy.name]?.[field.key] ?? field.default}
                              onChange={(e) => updatePolicyInput(policy.name, field.key, e.target.value)}
                            >
                              <option value="" disabled>Select action type</option>
                              {actionTypeOptions.map((actionType) => (
                                <option key={actionType} value={actionType}>{actionType}</option>
                              ))}
                            </select>
                          ) : field.type === 'number' ? (
                            <input
                              type="number"
                              className="flex-1 px-3 py-1.5 rounded-lg bg-omnibus-bg/60 border border-omnibus-border/40 text-white text-xs"
                              value={policyInputs[policy.name]?.[field.key] ?? field.default}
                              onChange={(e) => updatePolicyInput(policy.name, field.key, Number(e.target.value))}
                            />
                          ) : (
                            <input
                              type="text"
                              className="flex-1 px-3 py-1.5 rounded-lg bg-omnibus-bg/60 border border-omnibus-border/40 text-white text-xs"
                              value={policyInputs[policy.name]?.[field.key] ?? field.default}
                              onChange={(e) => updatePolicyInput(policy.name, field.key, e.target.value)}
                            />
                          )}
                        </div>
                      ))}
                    </div>
                    <button
                      onClick={() => evaluatePolicy(policy.name)}
                      disabled={evaluating === policy.name}
                      className="flex items-center gap-2 px-4 py-2 rounded-lg bg-omnibus-accent/10 border border-omnibus-accent/30 text-omnibus-accent text-xs font-medium hover:bg-omnibus-accent/20 transition-colors"
                    >
                      {evaluating === policy.name ? <Loader2 className="w-3 h-3 animate-spin" /> : <Send className="w-3 h-3" />}
                      Evaluate
                    </button>
                    {/* Result */}
                    {policyResult[policy.name] && (
                      <div className={`mt-4 p-3 rounded-lg border ${
                        policyResult[policy.name].result === 'ALLOW'
                          ? 'bg-emerald-500/10 border-emerald-500/20'
                          : 'bg-red-500/10 border-red-500/20'
                      }`}>
                        <div className="flex items-center gap-2 mb-1">
                          {policyResult[policy.name].result === 'ALLOW' ? (
                            <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                          ) : (
                            <XCircle className="w-4 h-4 text-red-400" />
                          )}
                          <span className={`text-sm font-bold ${
                            policyResult[policy.name].result === 'ALLOW' ? 'text-emerald-400' : 'text-red-400'
                          }`}>
                            {policyResult[policy.name].result}
                          </span>
                        </div>
                        <p className="text-xs text-omnibus-muted">{policyResult[policy.name].reason}</p>
                      </div>
                    )}
                  </div>
                )}
              </div>
            )})}
          </div>

          {/* Test Results */}
          {testResults.length > 0 && (
            <div className="glass-card p-6">
              <h3 className="text-lg font-semibold text-white mb-4">Policy Scenario Results</h3>
              <div className="space-y-3">
                {testResults.map((scenario, i) => (
                  <div key={i} className="flex items-center gap-4 p-4 rounded-xl bg-omnibus-bg/30 border border-omnibus-border/20">
                    <div className={`w-10 h-10 rounded-xl flex items-center justify-center ${
                      scenario.result === 'ALLOW' ? 'bg-emerald-500/10' : 'bg-red-500/10'
                    }`}>
                      {scenario.result === 'ALLOW' ? (
                        <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                      ) : (
                        <XCircle className="w-5 h-5 text-red-400" />
                      )}
                    </div>
                    <div className="flex-1">
                      <div className="text-sm font-medium text-white">{scenario.scenario}</div>
                      <div className="text-xs text-omnibus-muted mt-1">
                        Policy: <code className="text-omnibus-accent">{scenario.policy}</code>
                        {' • '}
                        Input: <code className="text-cyan-400">{JSON.stringify(scenario.input)}</code>
                      </div>
                      {scenario.reason && (
                        <div className="text-xs text-omnibus-muted mt-1 italic">{scenario.reason}</div>
                      )}
                    </div>
                    <span className={scenario.result === 'ALLOW' ? 'badge-success' : 'badge-danger'}>
                      {scenario.result}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </>
      )}

      {tab === 'actions' && (
        <div className="space-y-4">
          {actions.map((action) => {
            return (
            <div key={action.actionType} className="glass-card overflow-hidden">
              <div
                className="p-6 cursor-pointer hover:bg-white/[0.02] transition-colors"
                onClick={() => toggleAction(action.actionType)}
              >
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-xl bg-cyan-500/10 flex items-center justify-center">
                    <Zap className="w-5 h-5 text-cyan-300" />
                  </div>
                  <div className="flex-1">
                    <h3 className="text-sm font-semibold text-white font-mono">{action.actionType}</h3>
                    <p className="text-xs text-omnibus-muted">{action.description}</p>
                  </div>
                  {expandedAction === action.actionType ? (
                    <ChevronDown className="w-4 h-4 text-omnibus-muted" />
                  ) : (
                    <ChevronRight className="w-4 h-4 text-omnibus-muted" />
                  )}
                </div>
              </div>

              {expandedAction === action.actionType && (
                <div className="relative border-t border-omnibus-border/20 p-6 bg-omnibus-bg/20">
                  <div className="flex items-start justify-between gap-4 mb-3">
                    <div className="text-xs uppercase tracking-wider text-omnibus-muted">Applicable Policy Sets</div>
                    <button
                      onClick={() => openAddPolicyPopup(action.actionType)}
                      className="inline-flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg border border-omnibus-accent/30 bg-omnibus-accent/10 text-omnibus-accent text-xs font-medium hover:bg-omnibus-accent/20 transition-colors"
                    >
                      <Plus className="w-3.5 h-3.5" />
                      Add Policy Set
                    </button>
                  </div>
                  <div className="space-y-3">
                    {action.applicablePolicySets.length === 0 && (
                      <div className="text-xs text-omnibus-muted p-3 rounded-lg bg-omnibus-bg/30 border border-omnibus-border/20">
                        No policy sets applied.
                      </div>
                    )}
                    {action.applicablePolicySets.map((policySet) => (
                      <div key={`${action.actionType}-${policySet.name}`} className="p-3 rounded-lg bg-omnibus-bg/40 border border-omnibus-border/20 flex items-start gap-3">
                        <div className="w-8 h-8 rounded-lg bg-emerald-500/10 flex items-center justify-center shrink-0">
                          <Shield className="w-4 h-4 text-emerald-400" />
                        </div>
                        <div>
                          <div className="text-sm font-medium text-white font-mono">{policySet.name}</div>
                          <div className="text-xs text-omnibus-muted mt-1">{policySet.rationale}</div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
            )
          })}
          {actions.length === 0 && (
            <div className="glass-card p-6 text-sm text-omnibus-muted">No actions configured.</div>
          )}
          </div>
      )}

      {policyPopupAction && (
        <>
          <div
            className="fixed inset-0 bg-black/60 backdrop-blur-sm z-[80]"
            onClick={closeAddPolicyPopup}
          />
          <div className="fixed inset-0 z-[90] flex items-center justify-center p-4">
            <div
              className="w-full max-w-md rounded-2xl p-6"
              style={{
                background: 'linear-gradient(135deg, rgba(26,34,53,0.98), rgba(10,14,26,0.98))',
                border: '1px solid rgba(99,102,241,0.3)',
                boxShadow: '0 0 60px rgba(99,102,241,0.15), 0 25px 50px rgba(0,0,0,0.5)',
              }}
              onClick={(e) => e.stopPropagation()}
            >
              <div className="flex items-center justify-between mb-5">
                <div>
                  <h4 className="text-lg font-semibold text-white">Add Applicable Policy Set</h4>
                  <p className="text-xs text-omnibus-muted mt-1 font-mono">
                    {selectedPopupAction?.actionType || ''}
                  </p>
                </div>
                <button
                  onClick={closeAddPolicyPopup}
                  className="p-1.5 rounded-lg hover:bg-white/10 text-omnibus-muted hover:text-white transition-colors"
                  aria-label="Close"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>

              <div className="space-y-4">
                <div>
                  <label className="text-xs text-omnibus-muted uppercase tracking-wider mb-1 block">
                    Policy Set
                  </label>
                  <select
                    value={newPolicySetName}
                    onChange={(e) => setNewPolicySetName(e.target.value)}
                    className="input-dark text-sm w-full"
                  >
                    <option value="">Select a policy set</option>
                    {modalCandidateOptions.map((name) => (
                      <option key={name} value={name}>{name}</option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="text-xs text-omnibus-muted uppercase tracking-wider mb-1 block">
                    Rationale
                  </label>
                  <input
                    type="text"
                    value={newPolicyRationale}
                    onChange={(e) => setNewPolicyRationale(e.target.value)}
                    placeholder="Why does this policy set apply?"
                    className="input-dark text-sm"
                  />
                </div>

                <button
                  onClick={savePolicySetForAction}
                  disabled={!canSaveNewPolicySet}
                  className={`w-full py-2.5 rounded-xl border text-sm font-medium transition-all ${
                    canSaveNewPolicySet
                      ? 'bg-indigo-500/20 hover:bg-indigo-500/30 border-indigo-500/40 text-indigo-200'
                      : 'bg-omnibus-border/20 border-omnibus-border/30 text-omnibus-muted cursor-not-allowed'
                  }`}
                >
                  Save
                </button>
              </div>
            </div>
          </div>
        </>
      )}
    </div>
  )
}
