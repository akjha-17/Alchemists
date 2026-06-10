import { useEffect, useState, useRef, useCallback } from 'react'
import { motion } from 'framer-motion'
import { api } from '../lib/api'
import AgentNode, { type AgentNodeData, type AgentStatus, type SubAgent } from '../components/agents/AgentNode'
import KnowledgeGraphCore from '../components/agents/KnowledgeGraphCore'
import AgentConnections from '../components/agents/AgentConnections'
import AgentDetailPanel from '../components/agents/AgentDetailPanel'
import AddAgentSlots from '../components/agents/AddAgentSlots'

// Agent visual config
const agentMeta: Record<string, { color: string; glowColor: string }> = {
  WIConstructor: { color: '#3b82f6', glowColor: '#60a5fa' },
  PromptEngineer: { color: '#a855f7', glowColor: '#c084fc' },
  FunctionalReviewer: { color: '#f59e0b', glowColor: '#fbbf24' },
  SecurityReviewer: { color: '#ef4444', glowColor: '#f87171' },
  TestCaseConstructor: { color: '#10b981', glowColor: '#34d399' },
  Documentor: { color: '#06b6d4', glowColor: '#22d3ee' },
  ReleasePlanner: { color: '#8b5cf6', glowColor: '#a78bfa' },
  LogAnalyzer: { color: '#ec4899', glowColor: '#f472b6' },
  SupportAgent: { color: '#14b8a6', glowColor: '#2dd4bf' },

}

// Random subtle colors for dynamically-added agents
const dynamicColors = [
  { color: '#f97316', glowColor: '#fb923c' },
  { color: '#14b8a6', glowColor: '#2dd4bf' },
  { color: '#e879f9', glowColor: '#f0abfc' },
  { color: '#facc15', glowColor: '#fde047' },
]

// Galaxy-spaced elliptical layout — more spread, organic offsets
function getGalaxyPositions(centerX: number, centerY: number, count: number, radiusX: number, radiusY: number) {
  const positions: { x: number; y: number }[] = []
  const startAngle = -Math.PI / 2
  for (let i = 0; i < count; i++) {
    const angle = startAngle + (2 * Math.PI * i) / count
    // Add small organic offset per node for "galaxy" feel
    const offsetX = (Math.sin(i * 1.7) * radiusX * 0.08)
    const offsetY = (Math.cos(i * 2.3) * radiusY * 0.08)
    positions.push({
      x: centerX + radiusX * Math.cos(angle) + offsetX,
      y: centerY + radiusY * Math.sin(angle) + offsetY,
    })
  }
  return positions
}

export default function AgentsPage() {
  const [agents, setAgents] = useState<AgentNodeData[]>([])
  const [selectedAgent, setSelectedAgent] = useState<AgentNodeData | null>(null)
  const [loading, setLoading] = useState(true)
  const containerRef = useRef<HTMLDivElement>(null)
  const [dimensions, setDimensions] = useState({ width: 1000, height: 720 })

  useEffect(() => {
    const updateDimensions = () => {
      if (containerRef.current) {
        const rect = containerRef.current.getBoundingClientRect()
        setDimensions({ width: rect.width, height: Math.max(720, rect.height) })
      }
    }
    // Small delay to let DOM paint
    const timer = setTimeout(updateDimensions, 100)
    window.addEventListener('resize', updateDimensions)
    return () => { clearTimeout(timer); window.removeEventListener('resize', updateDimensions) }
  }, [])

  useEffect(() => {
    api.getAgents().then((data) => {
      const centerX = dimensions.width / 2
      const centerY = dimensions.height / 2
      // Galaxy scale — use more space
      const radiusX = Math.min(dimensions.width * 0.38, 380)
      const radiusY = Math.min(dimensions.height * 0.36, 280)
      const positions = getGalaxyPositions(centerX, centerY, data.length, radiusX, radiusY)

      const nodes: AgentNodeData[] = data.map((a: any, i: number) => {
        const colorSet = agentMeta[a.name] || dynamicColors[i % dynamicColors.length]
        return {
          name: a.name,
          displayName: a.display_name || a.name.replace(/([A-Z])/g, ' $1').trim(),
          description: a.description,
          requires_llm: a.requires_llm,
          status: 'idle' as AgentStatus,
          x: positions[i].x,
          y: positions[i].y,
          color: colorSet.color,
          glowColor: colorSet.glowColor,
          subAgents: (a.sub_agents || []).map((s: any) => ({
            id: s.id,
            name: s.name,
            description: s.description || '',
            connectedTo: s.connected_to || [],
          })),
        }
      })
      setAgents(nodes)
      setLoading(false)
    }).catch(() => setLoading(false))
  }, [dimensions])

  // Handle drag end — update agent position
  const handleDragEnd = useCallback((name: string, newX: number, newY: number) => {
    setAgents((prev) => prev.map((a) => a.name === name ? { ...a, x: newX, y: newY } : a))
  }, [])

  // Handle adding a new agent between two existing ones — inserted at that slot,
  // not appended to the end, so display name reflects the chosen position.
  const handleAddAgent = useCallback((name: string, description: string, betweenA: string, betweenB: string) => {
    setAgents((prev) => {
      const aIdx = prev.findIndex((n) => n.displayName === betweenA || n.name === betweenA)
      const bIdx = prev.findIndex((n) => n.displayName === betweenB || n.name === betweenB)
      if (aIdx === -1 || bIdx === -1) return prev
      const aNode = prev[aIdx]
      const bNode = prev[bIdx]
      const colorSet = dynamicColors[prev.length % dynamicColors.length]
      const newAgent: AgentNodeData = {
        name: name.replace(/\s+/g, ''),
        displayName: name,
        description: description || 'Custom agent',
        requires_llm: true,
        status: 'idle',
        x: (aNode.x + bNode.x) / 2,
        y: (aNode.y + bNode.y) / 2,
        color: colorSet.color,
        glowColor: colorSet.glowColor,
        subAgents: [],
      }
      // Wrap-around case (last → first): insert at the end of the ring.
      const insertAt =
        bIdx === (aIdx + 1) % prev.length
          ? aIdx + 1
          : Math.max(aIdx, bIdx)
      const next = [...prev]
      next.splice(insertAt, 0, newAgent)
      return next
    })
  }, [])

  // Handle sub-agent updates
  const handleUpdateSubAgents = useCallback((agentName: string, subAgents: SubAgent[]) => {
    setAgents((prev) => prev.map((a) => a.name === agentName ? { ...a, subAgents } : a))
    setSelectedAgent((prev) => prev && prev.name === agentName ? { ...prev, subAgents } : prev)
  }, [])

  const centerX = dimensions.width / 2
  const centerY = dimensions.height / 2

  // Connections: each agent to center + agent-to-agent ring connections
  const connections = agents.flatMap((a, i) => {
    const toCenter = { fromX: a.x, fromY: a.y, toX: centerX, toY: centerY, color: a.glowColor }
    // Connect to next agent in ring for SDLC flow
    const next = agents[(i + 1) % agents.length]
    const toNext = { fromX: a.x, fromY: a.y, toX: next.x, toY: next.y, color: a.glowColor }
    return [toCenter, toNext]
  })

  // Add-agent slots: midpoints between consecutive agents
  const addSlots = agents.map((a, i) => {
    const next = agents[(i + 1) % agents.length]
    return {
      x: (a.x + next.x) / 2,
      y: (a.y + next.y) / 2,
      betweenA: a.displayName,
      betweenB: next.displayName,
    }
  })

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-white">
            SDLC Command Center
          </h1>
          <p className="text-omnibus-muted mt-1">
            Autonomous AI agents collaborating across the software delivery lifecycle
          </p>
        </div>
        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-lg bg-emerald-500/10 border border-emerald-500/20">
            <div className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
            <span className="text-xs text-emerald-300">{agents.length} Agents Online</span>
          </div>
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-lg bg-cyan-500/10 border border-cyan-500/20">
            <div className="w-2 h-2 rounded-full bg-cyan-400 animate-pulse" />
            <span className="text-xs text-cyan-300">Graph Connected</span>
          </div>
          <div className="flex items-center gap-2 px-3 py-1.5 rounded-lg bg-purple-500/10 border border-purple-500/20">
            <span className="text-[10px] text-purple-300">Drag nodes to rearrange</span>
          </div>
        </div>
      </div>

      {/* Galaxy Network Visualization */}
      <motion.div
        ref={containerRef}
        className="relative rounded-2xl overflow-hidden"
        style={{
          height: '720px',
          background: 'radial-gradient(ellipse at center, rgba(99,102,241,0.04) 0%, rgba(6,182,212,0.02) 30%, rgba(10,14,26,1) 75%)',
          border: '1px solid rgba(99,102,241,0.12)',
        }}
        initial={{ opacity: 0, scale: 0.95 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.8 }}
      >
        {/* Background star field */}
        <div className="absolute inset-0 overflow-hidden pointer-events-none">
          {Array.from({ length: 60 }).map((_, i) => (
            <div
              key={i}
              className="absolute w-[1px] h-[1px] bg-white rounded-full"
              style={{
                left: `${Math.random() * 100}%`,
                top: `${Math.random() * 100}%`,
                opacity: 0.1 + Math.random() * 0.4,
                animation: `pulse-glow ${3 + Math.random() * 4}s ease-in-out infinite`,
                animationDelay: `${Math.random() * 3}s`,
              }}
            />
          ))}
        </div>

        {/* Subtle grid */}
        <div
          className="absolute inset-0 opacity-[0.02] pointer-events-none"
          style={{
            backgroundImage: `
              linear-gradient(rgba(99,102,241,1) 1px, transparent 1px),
              linear-gradient(90deg, rgba(99,102,241,1) 1px, transparent 1px)
            `,
            backgroundSize: '80px 80px',
          }}
        />

        {/* Connection lines + particles */}
        {!loading && (
          <AgentConnections
            connections={connections}
            width={dimensions.width}
            height={dimensions.height}
          />
        )}

        {/* Knowledge Graph Core — links to Neo4j */}
        <KnowledgeGraphCore x={centerX} y={centerY} />

        {/* Agent Nodes — draggable */}
        {agents.map((agent) => (
          <AgentNode
            key={agent.name}
            agent={agent}
            isSelected={selectedAgent?.name === agent.name}
            onClick={() => setSelectedAgent(agent)}
            onDragEnd={handleDragEnd}
            containerRef={containerRef}
          />
        ))}

        {/* Add-Agent "+" slots between agents */}
        {!loading && agents.length > 1 && (
          <AddAgentSlots slots={addSlots} onAddAgent={handleAddAgent} />
        )}

        {/* SDLC Flow label */}
        <motion.div
          className="absolute top-4 left-4 text-[10px] text-omnibus-muted/50 uppercase tracking-widest"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1 }}
        >
          Requirements → Development → Testing → Release → Operations
        </motion.div>

        {/* Legend */}
        <motion.div
          className="absolute bottom-4 right-4 flex items-center gap-4"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1.2 }}
        >
          <div className="flex items-center gap-1.5">
            <div className="w-2 h-2 rounded-full bg-indigo-400" />
            <span className="text-[10px] text-omnibus-muted">Idle</span>
          </div>
          <div className="flex items-center gap-1.5">
            <div className="w-2 h-2 rounded-full bg-amber-400 animate-pulse" />
            <span className="text-[10px] text-omnibus-muted">Running</span>
          </div>
          <div className="flex items-center gap-1.5">
            <div className="w-2 h-2 rounded-full bg-emerald-400" />
            <span className="text-[10px] text-omnibus-muted">Completed</span>
          </div>
          <div className="flex items-center gap-1.5">
            <div className="w-2 h-2 rounded-full bg-red-400" />
            <span className="text-[10px] text-omnibus-muted">Failed</span>
          </div>
        </motion.div>

        {/* Loading state */}
        {loading && (
          <div className="absolute inset-0 flex items-center justify-center">
            <motion.div
              className="text-omnibus-muted"
              animate={{ opacity: [0.5, 1, 0.5] }}
              transition={{ duration: 2, repeat: Infinity }}
            >
              Initializing agent galaxy...
            </motion.div>
          </div>
        )}
      </motion.div>

      {/* Detail Panel with Sub-Agents */}
      <AgentDetailPanel
        agent={selectedAgent}
        onClose={() => setSelectedAgent(null)}
        onUpdateSubAgents={handleUpdateSubAgents}
        onDeleteAgent={(name) => {
          setAgents((prev) => prev.filter((a) => a.name !== name))
          setSelectedAgent(null)
        }}
      />
    </div>
  )
}
