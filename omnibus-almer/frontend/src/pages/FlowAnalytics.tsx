import { useEffect, useState } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line, AreaChart, Area, PieChart, Pie, Cell, Legend } from 'recharts'
import { Activity, AlertTriangle, TrendingUp, Zap } from 'lucide-react'
import { api } from '../lib/api'

const COLORS = ['#ef4444', '#f59e0b', '#10b981', '#06b6d4', '#8b5cf6', '#ec4899', '#6366f1', '#14b8a6']

export default function FlowAnalytics() {
  const [flows, setFlows] = useState<any[]>([])
  const [selectedFlow, setSelectedFlow] = useState<string | null>(null)
  const [timeSeries, setTimeSeries] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [tsLoading, setTsLoading] = useState(false)
  const [environments, setEnvironments] = useState<string[]>([])
  const [selectedEnv, setSelectedEnv] = useState<string>('')  // '' = All
  const [metricTab, setMetricTab] = useState<'calls' | 'exceptions' | 'fragility' | 'risk'>('calls')

  useEffect(() => {
    api.getEnvironments().then((data) => {
      setEnvironments(data.map((e: any) => e.name))
    }).catch(() => {})
  }, [])

  useEffect(() => {
    setLoading(true)
    api.getFlows(selectedEnv || undefined).then((data) => {
      setFlows(data)
      setLoading(false)
      if (data.length > 0) {
        setSelectedFlow(data[0].flow_id)
      }
    }).catch(() => setLoading(false))
  }, [selectedEnv])

  useEffect(() => {
    if (!selectedFlow) return
    setTsLoading(true)
    api.getFlowMetrics(selectedFlow, 'DAILY', selectedEnv || undefined).then((data) => {
      setTimeSeries(data.map((d: any) => ({
        date: d.period_start?.slice(0, 10) || '',
        calls: d.total_calls || 0,
        exceptions: d.exception_count || 0,
        fragility: d.fragility_score || 0,
        risk: d.risk_score || 0,
        env: d.environment || '',
      })))
      setTsLoading(false)
    }).catch(() => setTsLoading(false))
  }, [selectedFlow, selectedEnv])

  const fragilityData = flows.map((f) => ({
    name: f.flow_id,
    fragility: f.fragility_score,
    risk: f.risk_score,
    criticality: f.criticality_score,
    exceptions: f.exception_count,
    calls: f.total_calls,
    path: f.path_sequence,
  })).sort((a, b) => b.fragility - a.fragility)

  const distributionData = flows.map((f) => ({
    name: f.flow_id,
    value: f.total_calls,
    fragility: f.fragility_score,
  }))

  return (
    <div className="space-y-8 animate-fade-in">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-white">Omnibus Oracle: Flow Analytics</h1>
          <p className="text-omnibus-muted mt-1">
            Production execution path analysis - fragility detection & anomaly correlation
          </p>
        </div>
        <div className="flex items-center gap-2">
          <label className="text-sm text-omnibus-muted">Environment:</label>
          <select
            className="px-3 py-1.5 rounded-lg bg-omnibus-bg/60 border border-omnibus-border/40 text-white text-sm"
            value={selectedEnv}
            onChange={(e) => setSelectedEnv(e.target.value)}
          >
            <option value="">All Environments</option>
            {environments.map((env) => (
              <option key={env} value={env}>{env}</option>
            ))}
          </select>
        </div>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">Total Flows</div>
          <div className="text-2xl font-bold text-white mt-1">{flows.length}</div>
        </div>
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">High Fragility</div>
          <div className="text-2xl font-bold text-red-400 mt-1">
            {flows.filter((f) => f.fragility_score > 0.002).length}
          </div>
        </div>
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">High Risk</div>
          <div className="text-2xl font-bold text-purple-400 mt-1">
            {flows.filter((f) => f.risk_score > 0.5).length}
          </div>
        </div>
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">Total Calls</div>
          <div className="text-2xl font-bold text-cyan-400 mt-1">
            {flows.reduce((s, f) => s + (f.total_calls || 0), 0).toLocaleString()}
          </div>
        </div>
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">Total Exceptions</div>
          <div className="text-2xl font-bold text-amber-400 mt-1">
            {flows.reduce((s, f) => s + (f.exception_count || 0), 0).toLocaleString()}
          </div>
        </div>
      </div>

      {/* Charts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Fragility Heatmap Bar Chart */}
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
            <AlertTriangle className="w-5 h-5 text-amber-400" />
            Fragility Scores
          </h3>
          <ResponsiveContainer width="100%" height={400}>
            <BarChart data={fragilityData} layout="vertical" margin={{ left: 20 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#2a3a52" />
              <XAxis type="number" domain={[0, 'auto']} stroke="#94a3b8" fontSize={12} tickFormatter={(v) => v.toFixed(4)} />
              <YAxis type="category" dataKey="name" stroke="#94a3b8" fontSize={9} width={140} tickFormatter={(v) => v.length > 20 ? v.slice(0, 20) + '…' : v} />
              <Tooltip
                contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px', color: '#e2e8f0' }}
                formatter={(value: any) => [Number(value).toFixed(6), 'Fragility']}
                labelFormatter={(label) => `Flow: ${label}`}
              />
              <Bar dataKey="fragility" radius={[0, 4, 4, 0]}>
                {fragilityData.map((entry, index) => (
                  <Cell key={index} fill={entry.fragility > 0.003 ? '#ef4444' : entry.fragility > 0.002 ? '#f59e0b' : '#10b981'} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* Daily Time-Series — Selected Flow with Tabs */}
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
            <TrendingUp className="w-5 h-5 text-cyan-400" />
            Daily Metrics — {selectedFlow || 'Select a flow'}
          </h3>
          <select
            className="mb-4 px-3 py-1.5 rounded-lg bg-omnibus-bg/60 border border-omnibus-border/40 text-white text-sm"
            value={selectedFlow || ''}
            onChange={(e) => setSelectedFlow(e.target.value)}
          >
            {flows.map((f) => (
              <option key={f.flow_id} value={f.flow_id}>{f.flow_id}</option>
            ))}
          </select>
          {/* Metric Tabs */}
          <div className="flex gap-1 mb-4 p-1 rounded-lg bg-omnibus-bg/40 border border-omnibus-border/20">
            {([
              { key: 'calls', label: 'Total Calls', color: '#06b6d4' },
              { key: 'exceptions', label: 'Exceptions', color: '#ef4444' },
              { key: 'fragility', label: 'Fragility', color: '#f59e0b' },
              { key: 'risk', label: 'Risk Score', color: '#8b5cf6' },
            ] as const).map((tab) => (
              <button
                key={tab.key}
                onClick={() => setMetricTab(tab.key)}
                className={`flex-1 px-3 py-1.5 rounded-md text-xs font-medium transition-all ${
                  metricTab === tab.key
                    ? 'bg-omnibus-bg/80 text-white shadow-sm border border-omnibus-border/40'
                    : 'text-omnibus-muted hover:text-white'
                }`}
                style={metricTab === tab.key ? { borderColor: tab.color } : {}}
              >
                {tab.label}
              </button>
            ))}
          </div>
          {tsLoading ? (
            <div className="flex items-center justify-center h-[250px] text-omnibus-muted">Loading...</div>
          ) : (
            <ResponsiveContainer width="100%" height={250}>
              <AreaChart data={timeSeries}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a3a52" />
                <XAxis dataKey="date" stroke="#94a3b8" fontSize={10} angle={-20} textAnchor="end" height={50} />
                <YAxis stroke="#94a3b8" fontSize={12} />
                <Tooltip contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px', color: '#e2e8f0' }} />
                <Area
                  type="monotone"
                  dataKey={metricTab}
                  stroke={metricTab === 'calls' ? '#06b6d4' : metricTab === 'exceptions' ? '#ef4444' : metricTab === 'fragility' ? '#f59e0b' : '#8b5cf6'}
                  fill={metricTab === 'calls' ? '#06b6d4' : metricTab === 'exceptions' ? '#ef4444' : metricTab === 'fragility' ? '#f59e0b' : '#8b5cf6'}
                  fillOpacity={0.1}
                  strokeWidth={2}
                  name={metricTab === 'calls' ? 'Total Calls' : metricTab === 'exceptions' ? 'Exceptions' : metricTab === 'fragility' ? 'Fragility' : 'Risk Score'}
                />
              </AreaChart>
            </ResponsiveContainer>
          )}
        </div>

        {/* Traffic Distribution */}
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
            <Activity className="w-5 h-5 text-purple-400" />
            Traffic Distribution
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie data={distributionData} cx="50%" cy="50%" innerRadius={60} outerRadius={110} dataKey="value" labelLine label={({ name }) => name}>
                {distributionData.map((_, index) => (
                  <Cell key={index} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip
                contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px' }}
                itemStyle={{ color: '#ffffff' }}
                labelStyle={{ color: '#ffffff' }}
                formatter={(value: any, _name: any, item: any) => [value, item?.payload?.name || 'Flow']}
              />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Flow Detail Table */}
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
            <Zap className="w-5 h-5 text-amber-400" />
            Flow Details
          </h3>
          <div className="space-y-2 max-h-[300px] overflow-y-auto">
            {fragilityData.map((f) => (
              <div
                key={f.name}
                className={`p-3 rounded-lg border cursor-pointer transition-all ${selectedFlow === f.name ? 'bg-indigo-500/10 border-indigo-500/40' : 'bg-omnibus-bg/30 border-omnibus-border/20 hover:border-omnibus-border/40'}`}
                onClick={() => setSelectedFlow(f.name)}
              >
                <div className="flex items-center justify-between mb-1">
                  <span className="text-sm font-mono text-white">{f.name}</span>
                  <span className={`text-sm font-bold ${f.fragility > 0.003 ? 'text-red-400' : f.fragility > 0.002 ? 'text-amber-400' : 'text-emerald-400'}`}>
                    {f.fragility.toFixed(4)}
                  </span>
                </div>
                <div className="text-xs text-omnibus-muted truncate">{f.path}</div>
                <div className="flex gap-4 mt-1 text-xs text-omnibus-muted">
                  <span>{f.calls.toLocaleString()} calls</span>
                  <span className="text-red-400">{f.exceptions} exc</span>
                  <span className="text-purple-400">risk: {(f.risk || 0).toFixed(2)}</span>
                  <span className="text-cyan-400">crit: {(f.criticality || 0).toFixed(2)}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}
