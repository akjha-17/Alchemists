import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { Bot, Zap, Brain, Shield, FileText, Rocket, BarChart3, TestTube } from 'lucide-react'
import { api } from '../lib/api'

const agentIcons: Record<string, any> = {
  WIConstructor: FileText,
  PromptEngineer: Brain,
  FunctionalReviewer: Zap,
  SecurityReviewer: Shield,
  TestCaseConstructor: TestTube,
  Documentor: FileText,
  ReleasePlanner: Rocket,
  LogAnalyzer: BarChart3,
}

const agentColors: Record<string, string> = {
  WIConstructor: 'from-blue-500 to-indigo-600',
  PromptEngineer: 'from-purple-500 to-pink-600',
  FunctionalReviewer: 'from-amber-500 to-orange-600',
  SecurityReviewer: 'from-red-500 to-rose-600',
  TestCaseConstructor: 'from-green-500 to-emerald-600',
  Documentor: 'from-cyan-500 to-teal-600',
  ReleasePlanner: 'from-violet-500 to-purple-600',
  LogAnalyzer: 'from-fuchsia-500 to-pink-600',
}

export default function AgentsPage() {
  const [agents, setAgents] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    api.getAgents().then((data) => {
      setAgents(data)
      setLoading(false)
    }).catch(() => setLoading(false))
  }, [])

  return (
    <div className="space-y-8 animate-fade-in">
      <div>
        <h1 className="text-3xl font-bold text-white">AI Agents</h1>
        <p className="text-omnibus-muted mt-1">
          8 governed agents across the software delivery lifecycle
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {agents.map((agent) => {
          const Icon = agentIcons[agent.name] || Bot
          const gradient = agentColors[agent.name] || 'from-gray-500 to-gray-600'
          return (
            <Link
              key={agent.name}
              to={`/agents/${agent.name}`}
              className="glass-card-hover p-6 group"
            >
              <div className="flex items-start justify-between mb-4">
                <div className={`w-12 h-12 rounded-xl bg-gradient-to-br ${gradient} flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform duration-300`}>
                  <Icon className="w-6 h-6 text-white" />
                </div>
                {!agent.requires_llm && (
                  <span className="badge-info">Graph Only</span>
                )}
                {agent.requires_llm && (
                  <span className="badge-warning">LLM</span>
                )}
              </div>
              <h3 className="text-lg font-semibold text-white group-hover:text-omnibus-accent-glow transition-colors">
                {agent.name.replace(/([A-Z])/g, ' $1').trim()}
              </h3>
              <p className="text-sm text-omnibus-muted mt-2 line-clamp-3">
                {agent.description}
              </p>
              <div className="mt-4 flex items-center gap-2 text-xs text-omnibus-accent opacity-0 group-hover:opacity-100 transition-opacity">
                <Zap className="w-3 h-3" />
                Click to execute
              </div>
            </Link>
          )
        })}
      </div>
    </div>
  )
}
