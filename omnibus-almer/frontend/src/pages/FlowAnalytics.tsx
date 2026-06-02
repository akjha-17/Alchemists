import { useEffect, useState } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line, AreaChart, Area, PieChart, Pie, Cell } from 'recharts'
import { Activity, AlertTriangle, TrendingUp } from 'lucide-react'
import { api } from '../lib/api'

const COLORS = ['#ef4444', '#f59e0b', '#10b981', '#06b6d4', '#8b5cf6', '#ec4899', '#6366f1', '#14b8a6']

export default function FlowAnalytics() {
  const [flows, setFlows] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    api.getFlows().then((data) => {
      setFlows(data)
      setLoading(false)
    }).catch(() => setLoading(false))
  }, [])

  const fragilityData = flows.map((f) => ({
    name: f.flow_id,
    fragility: f.fragility_score,
    exceptions: f.exception_count,
    calls: f.total_calls,
    path: f.path_sequence,
  })).sort((a, b) => b.fragility - a.fragility)

  const metricsData = flows
    .filter((f) => f.metrics?.length > 0)
    .flatMap((f) =>
      f.metrics
        .filter((m: any) => m.time_window)
        .map((m: any) => ({
          time: m.time_window?.slice(11, 16) || '',
          calls: m.calls || 0,
          exceptions: m.exceptions || 0,
          flow: f.flow_id,
        }))
    )
    .sort((a, b) => a.time.localeCompare(b.time))

  const distributionData = flows.map((f) => ({
    name: f.flow_id,
    value: f.total_calls,
    fragility: f.fragility_score,
  }))

  return (
    <div className="space-y-8 animate-fade-in">
      <div>
        <h1 className="text-3xl font-bold text-white">Flow Analytics</h1>
        <p className="text-omnibus-muted mt-1">
          Production execution path analysis — fragility detection & anomaly correlation
        </p>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">Total Flows</div>
          <div className="text-2xl font-bold text-white mt-1">{flows.length}</div>
        </div>
        <div className="glass-card p-4">
          <div className="text-sm text-omnibus-muted">High Fragility</div>
          <div className="text-2xl font-bold text-red-400 mt-1">
            {flows.filter((f) => f.fragility_score > 0.6).length}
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
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={fragilityData} layout="vertical">
              <CartesianGrid strokeDasharray="3 3" stroke="#2a3a52" />
              <XAxis type="number" domain={[0, 1]} stroke="#94a3b8" fontSize={12} />
              <YAxis type="category" dataKey="name" stroke="#94a3b8" fontSize={11} width={60} />
              <Tooltip
                contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px', color: '#e2e8f0' }}
                formatter={(value: any, name: string) => [Number(value).toFixed(2), name]}
              />
              <Bar dataKey="fragility" radius={[0, 4, 4, 0]}>
                {fragilityData.map((entry, index) => (
                  <Cell key={index} fill={entry.fragility > 0.6 ? '#ef4444' : entry.fragility > 0.3 ? '#f59e0b' : '#10b981'} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* Exception Trend */}
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
            <TrendingUp className="w-5 h-5 text-cyan-400" />
            Exception Trend (Hourly)
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <AreaChart data={metricsData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#2a3a52" />
              <XAxis dataKey="time" stroke="#94a3b8" fontSize={12} />
              <YAxis stroke="#94a3b8" fontSize={12} />
              <Tooltip contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px', color: '#e2e8f0' }} />
              <Area type="monotone" dataKey="exceptions" stroke="#ef4444" fill="#ef4444" fillOpacity={0.1} strokeWidth={2} />
              <Area type="monotone" dataKey="calls" stroke="#06b6d4" fill="#06b6d4" fillOpacity={0.05} strokeWidth={2} />
            </AreaChart>
          </ResponsiveContainer>
        </div>

        {/* Traffic Distribution */}
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4 flex items-center gap-2">
            <Activity className="w-5 h-5 text-purple-400" />
            Traffic Distribution
          </h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie data={distributionData} cx="50%" cy="50%" innerRadius={60} outerRadius={110} dataKey="value" label={({ name }) => name}>
                {distributionData.map((_, index) => (
                  <Cell key={index} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip contentStyle={{ background: '#1a2235', border: '1px solid #2a3a52', borderRadius: '12px', color: '#e2e8f0' }} />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Flow Detail Table */}
        <div className="glass-card p-6">
          <h3 className="text-lg font-semibold text-white mb-4">Flow Details</h3>
          <div className="space-y-2 max-h-[300px] overflow-y-auto">
            {fragilityData.map((f) => (
              <div key={f.name} className="p-3 rounded-lg bg-omnibus-bg/30 border border-omnibus-border/20">
                <div className="flex items-center justify-between mb-1">
                  <span className="text-sm font-mono text-white">{f.name}</span>
                  <span className={`text-sm font-bold ${f.fragility > 0.6 ? 'text-red-400' : f.fragility > 0.3 ? 'text-amber-400' : 'text-emerald-400'}`}>
                    {f.fragility.toFixed(2)}
                  </span>
                </div>
                <div className="text-xs text-omnibus-muted truncate">{f.path}</div>
                <div className="flex gap-4 mt-1 text-xs text-omnibus-muted">
                  <span>{f.calls.toLocaleString()} calls</span>
                  <span className="text-red-400">{f.exceptions} exceptions</span>
                  {flows.find((fl) => fl.flow_id === f.name)?.incidents?.length > 0 && (
                    <span className="text-amber-400">⚠️ Incident linked</span>
                  )}
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}
