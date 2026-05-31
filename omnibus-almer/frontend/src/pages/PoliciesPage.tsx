import { useEffect, useState } from 'react'
import { Shield, Play, CheckCircle2, XCircle, Loader2 } from 'lucide-react'
import { api } from '../lib/api'

export default function PoliciesPage() {
  const [policies, setPolicies] = useState<any[]>([])
  const [testResults, setTestResults] = useState<any[]>([])
  const [testing, setTesting] = useState(false)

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

      {/* Policy Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {policies.map((policy) => (
          <div key={policy.name} className="glass-card p-6">
            <div className="flex items-center gap-3 mb-3">
              <div className="w-10 h-10 rounded-xl bg-emerald-500/10 flex items-center justify-center">
                <Shield className="w-5 h-5 text-emerald-400" />
              </div>
              <div>
                <h3 className="text-sm font-semibold text-white">{policy.name}</h3>
                <p className="text-xs text-omnibus-muted">{policy.description}</p>
              </div>
            </div>
            <div className="flex gap-2">
              {policy.rules?.map((rule: string) => (
                <code key={rule} className="text-xs px-2 py-1 bg-omnibus-bg/50 rounded text-omnibus-accent font-mono">
                  {rule}
                </code>
              ))}
            </div>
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
