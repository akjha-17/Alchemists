import { useEffect, useState } from 'react'
import { Shield, Play, CheckCircle2, XCircle, Loader2, ChevronDown, ChevronRight, Zap, Send } from 'lucide-react'
import { api } from '../lib/api'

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

export default function PoliciesPage() {
  const [policies, setPolicies] = useState<any[]>([])
  const [testResults, setTestResults] = useState<any[]>([])
  const [testing, setTesting] = useState(false)
  const [expandedPolicy, setExpandedPolicy] = useState<string | null>(null)
  const [policyInputs, setPolicyInputs] = useState<Record<string, any>>({})
  const [policyResult, setPolicyResult] = useState<Record<string, any>>({})
  const [evaluating, setEvaluating] = useState<string | null>(null)

  useEffect(() => {
    api.getPolicies().then((data) => setPolicies(data.policies || []))
  }, [])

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

  return (
    <div className="space-y-8 animate-fade-in">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-white">Governance Engine</h1>
          <p className="text-omnibus-muted mt-1">
            OPA/Rego policy evaluation — real governance, not mocked
          </p>
        </div>
        <button onClick={runTests} disabled={testing} className="btn-primary flex items-center gap-2">
          {testing ? <Loader2 className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4" />}
          Run Policy Scenarios
        </button>
      </div>

      {/* Policy Cards — clickable to expand */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {policies.map((policy) => (
          <div key={policy.name} className="glass-card overflow-hidden">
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
                {policy.rules?.map((rule: string) => (
                  <code key={rule} className="text-xs px-2 py-1 bg-omnibus-bg/50 rounded text-omnibus-accent font-mono">
                    {rule}
                  </code>
                ))}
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
        ))}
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
    </div>
  )
}
