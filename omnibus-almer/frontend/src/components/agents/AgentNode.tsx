import { motion, useMotionValue } from 'framer-motion'
import { Bot, Brain, Shield, Zap, FileText, Rocket, BarChart3, TestTube } from 'lucide-react'

export type AgentStatus = 'idle' | 'running' | 'completed' | 'failed' | 'waiting'

export interface AgentNodeData {
  name: string
  displayName: string
  description: string
  requires_llm: boolean
  status: AgentStatus
  x: number
  y: number
  color: string
  glowColor: string
  subAgents?: SubAgent[]
}

export interface SubAgent {
  id: string
  name: string
  description: string
  connectedTo?: string[] // IDs of other sub-agents it connects to
}

const iconMap: Record<string, any> = {
  WIConstructor: FileText,
  PromptEngineer: Brain,
  FunctionalReviewer: Zap,
  SecurityReviewer: Shield,
  TestCaseConstructor: TestTube,
  Documentor: FileText,
  ReleasePlanner: Rocket,
  LogAnalyzer: BarChart3,
}

const statusConfig: Record<AgentStatus, { ring: string; pulse: boolean; label: string }> = {
  idle: { ring: 'rgba(99,102,241,0.4)', pulse: false, label: 'Idle' },
  running: { ring: 'rgba(234,179,8,1)', pulse: true, label: 'Running' },
  completed: { ring: 'rgba(16,185,129,1)', pulse: false, label: 'Done' },
  failed: { ring: 'rgba(239,68,68,1)', pulse: true, label: 'Failed' },
  waiting: { ring: 'rgba(234,179,8,0.6)', pulse: true, label: 'Waiting' },
}

interface Props {
  agent: AgentNodeData
  isSelected: boolean
  onClick: () => void
  onDragEnd: (name: string, x: number, y: number) => void
  containerRef: React.RefObject<HTMLDivElement | null>
}

export default function AgentNode({ agent, isSelected, onClick, onDragEnd, containerRef }: Props) {
  const Icon = iconMap[agent.name] || Bot
  const st = statusConfig[agent.status]
  const dragX = useMotionValue(0)
  const dragY = useMotionValue(0)

  const handleDragEnd = () => {
    const dx = dragX.get()
    const dy = dragY.get()
    if (Math.abs(dx) > 5 || Math.abs(dy) > 5) {
      onDragEnd(agent.name, agent.x + dx, agent.y + dy)
    }
    dragX.set(0)
    dragY.set(0)
  }

  const handleClick = (e: React.MouseEvent) => {
    // Only fire click if we didn't just drag
    if (Math.abs(dragX.get()) < 5 && Math.abs(dragY.get()) < 5) {
      onClick()
    }
  }

  return (
    <motion.div
      className="absolute flex flex-col items-center cursor-grab active:cursor-grabbing select-none"
      style={{ left: agent.x, top: agent.y, x: dragX, y: dragY, transform: 'translate(-50%, -50%)' }}
      onClick={handleClick}
      drag
      dragMomentum={false}
      dragConstraints={containerRef}
      dragElastic={0.1}
      onDragEnd={handleDragEnd}
      whileHover={{ scale: 1.12 }}
      animate={isSelected ? { scale: 1.2, zIndex: 50 } : { scale: 1, zIndex: 10 }}
      transition={{ type: 'spring', stiffness: 300, damping: 20 }}
    >
      {/* Outer glow ring */}
      <div className="relative">
        {/* Pulsing ring */}
        {st.pulse && (
          <motion.div
            className="absolute inset-[-8px] rounded-full"
            style={{ border: `2px solid ${st.ring}` }}
            animate={{ scale: [1, 1.3, 1], opacity: [0.8, 0, 0.8] }}
            transition={{ duration: 2, repeat: Infinity }}
          />
        )}

        {/* Rotating orbit ring */}
        <motion.div
          className="absolute inset-[-6px] rounded-full"
          style={{ border: `1px solid ${agent.glowColor}33` }}
          animate={{ rotate: 360 }}
          transition={{ duration: 8, repeat: Infinity, ease: 'linear' }}
        />

        {/* Sub-agent indicator */}
        {agent.subAgents && agent.subAgents.length > 0 && (
          <div
            className="absolute -top-2 -left-2 w-5 h-5 rounded-full flex items-center justify-center text-[9px] font-bold border-2 border-[#0a0e1a]"
            style={{ backgroundColor: agent.glowColor, color: '#0a0e1a' }}
          >
            {agent.subAgents.length}
          </div>
        )}

        {/* Main node */}
        <div
          className="relative w-16 h-16 rounded-full flex items-center justify-center backdrop-blur-sm"
          style={{
            background: `radial-gradient(circle at 30% 30%, ${agent.color}40, ${agent.color}15)`,
            border: `2px solid ${agent.glowColor}`,
            boxShadow: `0 0 20px ${agent.glowColor}40, inset 0 0 20px ${agent.glowColor}10`,
          }}
        >
          <Icon className="w-7 h-7" style={{ color: agent.glowColor }} />
        </div>

        {/* Status dot */}
        <div
          className="absolute -bottom-1 -right-1 w-4 h-4 rounded-full border-2 border-[#0a0e1a]"
          style={{ backgroundColor: st.ring }}
        />
      </div>

      {/* Label */}
      <motion.div
        className="mt-2 text-center"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.3 }}
      >
        <div className="text-xs font-semibold text-white whitespace-nowrap drop-shadow-lg">
          {agent.displayName}
        </div>
        {agent.requires_llm ? (
          <span className="text-[10px] text-amber-400/80">LLM</span>
        ) : (
          <span className="text-[10px] text-cyan-400/80">Graph Only</span>
        )}
      </motion.div>
    </motion.div>
  )
}
