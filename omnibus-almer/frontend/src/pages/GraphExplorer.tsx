import { useEffect, useState } from 'react'
import { Database, GitBranch, FileCode, Bug, Shield, Layers, FlaskConical, CheckCircle2 } from 'lucide-react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, Legend } from 'recharts'
import { api } from '../lib/api'
import TraceabilityGraph from '../components/TraceabilityGraph'

export default function GraphExplorer() {
  const [stats, setStats] = useState<any>(null)
  const [workItems, setWorkItems] = useState<any[]>([])
  const [selectedWI, setSelectedWI] = useState<string | null>(null)
  const [traceability, setTraceability] = useState<any[]>([])
  const [findings, setFindings] = useState<any[]>([])
  const [tab, setTab] = useState<'overview' | 'workitems' | 'security' | 'testing' | 'traceability' | 'visual'>('overview')
  const [selectedLabel, setSelectedLabel] = useState<string | null>(null)
  const [labelNodes, setLabelNodes] = useState<any[]>([])
  const [labelLoading, setLabelLoading] = useState(false)
  const [testCoverage, setTestCoverage] = useState<any>(null)

  useEffect(() => {
    Promise.all([
      api.getGraphStats(),
      api.getWorkItems(),
      api.getSecurityFindings(),
    ]).then(([s, wi, sf]) => {
      setStats(s)
      setWorkItems(wi)
      setFindings(sf)
    })
  }, [])

  const loadTraceability = async (wiId: string) => {
    setSelectedWI(wiId)
    const data = await api.getWorkItemDetail(wiId)
    setTraceability(data)
    setTab('traceability')
  }

  const loadLabel = async (label: string) => {
    if (selectedLabel === label) {
      setSelectedLabel(null)
      setLabelNodes([])
      return
    }
    setSelectedLabel(label)
    setLabelLoading(true)
    try {
      const data = await api.getNodesByLabel(label)
      setLabelNodes(data)
    } catch { setLabelNodes([]) }
    setLabelLoading(false)
  }

  useEffect(() => {
    if (tab === 'testing' && !testCoverage) {
      api.getTestCoverage().then(setTestCoverage).catch(() => {})
    }
  }, [tab])

  const severityColor: Record<string, string> = {
    Critical: 'text-red-400 bg-red-500/10',
    High: 'text-orange-400 bg-orange-500/10',
    Medium: 'text-amber-400 bg-amber-500/10',
    Low: 'text-green-400 bg-green-500/10',
  }

  return (
    <div className="space-y-8 animate-fade-in">
      <div className="flex items-start justify-between gap-6">
        <div>
          <h1 className="text-3xl font-bold text-white">Knowledge Graph</h1>
          <p className="text-omnibus-muted mt-1">
            Omnibus Oracle — the interconnected memory driving all agent intelligence
          </p>
        </div>
        <a
          href="http://localhost:8000/graphql"
          target="_blank"
          rel="noreferrer"
          className="shrink-0 inline-flex items-center gap-2 px-3 py-1.5 rounded-lg bg-pink-500/10 border border-pink-500/30 hover:bg-pink-500/20 transition-colors text-xs text-pink-300"
          title="Open Strawberry GraphQL playground"
        >
          <Database className="w-3.5 h-3.5" />
          <span className="font-mono">/graphql</span>
          <span className="text-pink-200/70">↗</span>
        </a>
      </div>

      {/* Tabs */}
      <div className="flex gap-2 border-b border-omnibus-border/30 pb-2">
        {(['overview', 'workitems', 'security', 'testing', 'traceability', 'visual'] as const).map((t) => (
          <button
            key={t}
            onClick={() => setTab(t)}
            className={`px-4 py-2 rounded-lg text-sm font-medium transition-all ${
              tab === t ? 'bg-omnibus-accent/10 text-omnibus-accent border border-omnibus-accent/20' : 'text-omnibus-muted hover:text-white hover:bg-white/5'
            }`}
          >
            {t.charAt(0).toUpperCase() + t.slice(1)}
          </button>
        ))}
      </div>

      {/* Overview Tab */}
      {tab === 'overview' && stats && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="glass-card p-6">
            <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
              <Layers className="w-5 h-5 text-cyan-400" /> Node Types
            </h3>
            <div className="space-y-1">
              {stats.nodes?.map((n: any) => (
                <div key={n.label}>
                  <div
                    className={`flex items-center justify-between p-2 rounded-lg cursor-pointer transition-all ${
                      selectedLabel === n.label ? 'bg-omnibus-accent/10 border border-omnibus-accent/30' : 'bg-omnibus-bg/30 hover:bg-omnibus-bg/50'
                    }`}
                    onClick={() => loadLabel(n.label)}
                  >
                    <span className="text-sm text-white">{n.label}</span>
                    <span className="text-sm font-mono text-cyan-400">{n.count}</span>
                  </div>
                  {selectedLabel === n.label && (
                    <div className="mt-1 ml-2 p-3 rounded-lg bg-omnibus-bg/40 border border-omnibus-border/20 max-h-[300px] overflow-y-auto">
                      {labelLoading ? (
                        <p className="text-xs text-omnibus-muted">Loading...</p>
                      ) : labelNodes.length === 0 ? (
                        <p className="text-xs text-omnibus-muted">No nodes found</p>
                      ) : (
                        <div className="space-y-2">
                          {labelNodes.map((node, i) => {
                            const props = node.props || node
                            const displayKey = Object.keys(props).find(k =>
                              ['name', 'title', 'work_item_id', 'pr_id', 'rule_id', 'path', 'iteration_id', 'flow_signature'].includes(k)
                            ) || Object.keys(props)[0]
                            return (
                              <div key={i} className="p-2 rounded bg-omnibus-bg/30 border border-omnibus-border/10">
                                <div className="text-xs font-medium text-white mb-1">
                                  {props[displayKey] || `Node ${i + 1}`}
                                </div>
                                <div className="grid grid-cols-2 gap-x-4 gap-y-0.5">
                                  {Object.entries(props).filter(([k]) => k !== displayKey).slice(0, 6).map(([k, v]) => (
                                    <div key={k} className="text-xs truncate">
                                      <span className="text-omnibus-muted">{k}: </span>
                                      <span className="text-omnibus-text">{String(v).slice(0, 40)}</span>
                                    </div>
                                  ))}
                                </div>
                              </div>
                            )
                          })}
                          {labelNodes.length >= 25 && (
                            <p className="text-xs text-omnibus-muted text-center pt-1">Showing first 25 of {n.count}</p>
                          )}
                        </div>
                      )}
                    </div>
                  )}
                </div>
              ))}
            </div>
          </div>
          <div className="glass-card p-6">
            <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
              <GitBranch className="w-5 h-5 text-purple-400" /> Relationship Types
            </h3>
            <div className="space-y-2">
              {stats.relationships?.map((r: any) => (
                <div key={r.type} className="flex items-center justify-between p-2 rounded-lg bg-omnibus-bg/30">
                  <span className="text-sm text-white font-mono">{r.type}</span>
                  <span className="text-sm font-mono text-purple-400">{r.count}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Work Items Tab */}
      {tab === 'workitems' && (
        <div className="glass-card p-6">
          <div className="space-y-3">
            {workItems.map((wi) => (
              <div
                key={wi.id}
                className="flex items-center gap-4 p-4 rounded-xl bg-omnibus-bg/30 hover:bg-omnibus-bg/50 transition-colors cursor-pointer border border-transparent hover:border-omnibus-accent/20"
                onClick={() => loadTraceability(wi.id)}
              >
                <div className={`w-10 h-10 rounded-xl flex items-center justify-center ${
                  wi.type === 'Bug' ? 'bg-red-500/10' : wi.type === 'Feature' ? 'bg-indigo-500/10' : 'bg-cyan-500/10'
                }`}>
                  {wi.type === 'Bug' ? <Bug className="w-5 h-5 text-red-400" /> : <FileCode className="w-5 h-5 text-indigo-400" />}
                </div>
                <div className="flex-1 min-w-0">
                  <div className="text-sm font-medium text-white">{wi.id}: {wi.title}</div>
                  <div className="text-xs text-omnibus-muted mt-1 truncate">{wi.description}</div>
                </div>
                <span className={`badge ${
                  wi.state === 'Done' ? 'badge-success' : wi.state === 'Active' ? 'badge-warning' : 'badge-info'
                }`}>
                  {wi.state}
                </span>
                <span className="text-xs text-omnibus-muted">{wi.iteration}</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Security Tab */}
      {tab === 'security' && (
        <div className="glass-card p-6">
          <div className="space-y-3">
            {findings.map((f, i) => (
              <div key={i} className="flex items-center gap-4 p-4 rounded-xl bg-omnibus-bg/30 border border-omnibus-border/20">
                <div className={`px-3 py-1 rounded-lg text-xs font-bold ${severityColor[f.severity] || 'text-gray-400'}`}>
                  {f.severity}
                </div>
                <div className="flex-1">
                  <div className="text-sm font-medium text-white">{f.rule}</div>
                  <div className="text-xs text-omnibus-muted mt-1">
                    {f.class_name}.{f.method}() • {f.file} (line {f.line})
                  </div>
                </div>
                <span className="text-xs text-omnibus-muted">{f.source}</span>
                <span className={f.status === 'Fixed' ? 'badge-success' : 'badge-danger'}>
                  {f.status}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Testing Tab */}
      {tab === 'testing' && testCoverage && (
        <div className="space-y-6">
          {/* Summary Cards */}
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="glass-card p-4">
              <div className="text-sm text-omnibus-muted">Method Coverage</div>
              <div className="text-2xl font-bold text-white mt-1">{testCoverage.method_coverage.percentage}%</div>
              <div className="text-xs text-cyan-400 mt-1">{testCoverage.method_coverage.tested}/{testCoverage.method_coverage.total} methods</div>
            </div>
            <div className="glass-card p-4">
              <div className="text-sm text-omnibus-muted">Unit Tests</div>
              <div className="text-2xl font-bold text-emerald-400 mt-1">{testCoverage.unit_tests.length}</div>
              <div className="text-xs text-omnibus-muted mt-1">xUnit framework</div>
            </div>
            <div className="glass-card p-4">
              <div className="text-sm text-omnibus-muted">Test Suites</div>
              <div className="text-2xl font-bold text-purple-400 mt-1">{testCoverage.suites.length}</div>
              <div className="text-xs text-omnibus-muted mt-1">{testCoverage.suites.reduce((s: number, ts: any) => s + ts.case_count, 0)} total cases</div>
            </div>
            <div className="glass-card p-4">
              <div className="text-sm text-omnibus-muted">WI Validation</div>
              <div className="text-2xl font-bold text-amber-400 mt-1">{testCoverage.wi_coverage.filter((w: any) => w.test_case_count > 0).length}/{testCoverage.wi_coverage.length}</div>
              <div className="text-xs text-omnibus-muted mt-1">Work items with tests</div>
            </div>
          </div>

          {/* Charts */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Method Coverage Donut */}
            <div className="glass-card p-6">
              <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
                <FlaskConical className="w-5 h-5 text-cyan-400" />
                Method Coverage
              </h3>
              <ResponsiveContainer width="100%" height={250}>
                <PieChart>
                  <Pie
                    data={[
                      { name: 'Tested', value: testCoverage.method_coverage.tested },
                      { name: 'Untested', value: testCoverage.method_coverage.total - testCoverage.method_coverage.tested },
                    ]}
                    cx="50%" cy="50%" innerRadius={60} outerRadius={100} dataKey="value"
                    label={({ name, value }) => `${name}: ${value}`}
                  >
                    <Cell fill="#10b981" />
                    <Cell fill="#374151" />
                  </Pie>
                  <Tooltip contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px', color: '#e2e8f0' }} />
                  <Legend />
                </PieChart>
              </ResponsiveContainer>
            </div>

            {/* Work Item Validation Bar */}
            <div className="glass-card p-6">
              <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
                <CheckCircle2 className="w-5 h-5 text-amber-400" />
                Test Cases per Work Item
              </h3>
              <ResponsiveContainer width="100%" height={250}>
                <BarChart data={testCoverage.wi_coverage} margin={{ left: 10 }}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#2a3a52" />
                  <XAxis dataKey="work_item_id" stroke="#94a3b8" fontSize={10} />
                  <YAxis stroke="#94a3b8" fontSize={12} allowDecimals={false} />
                  <Tooltip
                    contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px', color: '#e2e8f0' }}
                    formatter={(value: any, _: any, props: any) => [`${value} test case(s)`, props.payload.title]}
                  />
                  <Bar dataKey="test_case_count" radius={[4, 4, 0, 0]}>
                    {testCoverage.wi_coverage.map((entry: any, index: number) => (
                      <Cell key={index} fill={entry.test_case_count >= 2 ? '#10b981' : entry.test_case_count === 1 ? '#f59e0b' : '#ef4444'} />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>

            {/* Test Suites Breakdown */}
            <div className="glass-card p-6">
              <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
                <Layers className="w-5 h-5 text-purple-400" />
                Test Suites
              </h3>
              <div className="space-y-3">
                {testCoverage.suites.map((s: any) => (
                  <div key={s.suite_id} className="p-3 rounded-lg bg-omnibus-bg/30 border border-omnibus-border/20">
                    <div className="flex items-center justify-between mb-1">
                      <span className="text-sm font-medium text-white">{s.suite_name}</span>
                      <span className="text-sm font-mono text-purple-400">{s.case_count} cases</span>
                    </div>
                    <span className="text-xs px-2 py-0.5 rounded bg-purple-500/10 text-purple-400">{s.test_type}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Unit Test → Method Mapping */}
            <div className="glass-card p-6">
              <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
                <Database className="w-5 h-5 text-emerald-400" />
                Unit Tests → Methods
              </h3>
              <div className="space-y-2 max-h-[250px] overflow-y-auto">
                {testCoverage.unit_tests.map((ut: any) => (
                  <div key={ut.test_id} className="flex items-center justify-between p-2 rounded-lg bg-omnibus-bg/30">
                    <div>
                      <span className="text-xs font-mono text-emerald-400">{ut.test_name}()</span>
                    </div>
                    <div className="text-xs text-omnibus-muted">
                      → <span className="text-cyan-400">{ut.class_name}.{ut.method_name}()</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Traceability Tab */}
      {tab === 'traceability' && (
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4">
            Traceability Chain — {selectedWI}
          </h3>
          {traceability.length === 0 ? (
            <p className="text-omnibus-muted">Select a work item to view its traceability chain.</p>
          ) : (
            <div className="space-y-4">
              {traceability.map((t, i) => (
                <div key={i} className="relative pl-8 pb-4 border-l-2 border-omnibus-accent/30 last:border-l-0">
                  <div className="absolute left-[-5px] top-1 w-2.5 h-2.5 rounded-full bg-omnibus-accent" />
                  <div className="p-4 rounded-xl bg-omnibus-bg/30 border border-omnibus-border/20 space-y-1">
                    {t.wi_title && <div className="text-sm text-white">📋 <strong>Work Item:</strong> {t.wi_title}</div>}
                    {t.doc_section && <div className="text-sm text-cyan-400">📄 <strong>Doc:</strong> {t.doc_section}</div>}
                    {t.pr_title && <div className="text-sm text-purple-400">🔀 <strong>PR:</strong> {t.pr_title}</div>}
                    {t.commit_hash && <div className="text-sm text-amber-400">💾 <strong>Commit:</strong> {t.commit_hash} — {t.commit_message}</div>}
                    {t.file_path && <div className="text-sm text-green-400">📁 <strong>File:</strong> {t.file_path}</div>}
                    {t.method_name && <div className="text-sm text-pink-400">⚡ <strong>Method:</strong> {t.class_name}.{t.method_name}()</div>}
                    {t.test_name && <div className="text-sm text-emerald-400">✅ <strong>Test:</strong> {t.test_name}</div>}
                    {t.security_finding && <div className="text-sm text-red-400">🛡️ <strong>Finding:</strong> {t.security_finding}</div>}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* Visual Graph Tab */}
      {tab === 'visual' && (
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4">
            Visual Traceability Graph — {selectedWI || 'Select a Work Item'}
          </h3>
          {!selectedWI && (
            <div className="mb-4">
              <select
                className="px-3 py-2 rounded-lg bg-omnibus-bg/60 border border-omnibus-border/40 text-white text-sm"
                value={selectedWI || ''}
                onChange={(e) => loadTraceability(e.target.value)}
              >
                <option value="">-- Select Work Item --</option>
                {workItems.map((wi) => (
                  <option key={wi.id} value={wi.id}>{wi.id}: {wi.title}</option>
                ))}
              </select>
            </div>
          )}
          <TraceabilityGraph data={traceability} />
        </div>
      )}
    </div>
  )
}
