import { motion } from 'framer-motion'
import { Database, ExternalLink } from 'lucide-react'

interface Props {
  x: number
  y: number
}

export default function KnowledgeGraphCore({ x, y }: Props) {
  return (
    <div
      className="absolute flex flex-col items-center"
      style={{ left: x, top: y, transform: 'translate(-50%, -50%)' }}
    >
      {/* Outer energy rings */}
      <div className="relative">
        <motion.div
          className="absolute inset-[-24px] rounded-full border border-cyan-500/20"
          animate={{ rotate: 360, scale: [1, 1.05, 1] }}
          transition={{ rotate: { duration: 20, repeat: Infinity, ease: 'linear' }, scale: { duration: 3, repeat: Infinity } }}
        />
        <motion.div
          className="absolute inset-[-16px] rounded-full border border-indigo-500/30"
          animate={{ rotate: -360 }}
          transition={{ duration: 15, repeat: Infinity, ease: 'linear' }}
        />
        <motion.div
          className="absolute inset-[-8px] rounded-full"
          style={{ border: '1px solid rgba(99,102,241,0.4)' }}
          animate={{ rotate: 360, opacity: [0.4, 0.8, 0.4] }}
          transition={{ rotate: { duration: 10, repeat: Infinity, ease: 'linear' }, opacity: { duration: 2, repeat: Infinity } }}
        />

        {/* Core sphere — clickable link to Neo4j */}
        <a
          href="http://localhost:7474"
          target="_blank"
          rel="noopener noreferrer"
          title="Open Neo4j Browser — Explore the Knowledge Graph"
        >
          <motion.div
            className="relative w-24 h-24 rounded-full flex items-center justify-center cursor-pointer group"
            style={{
              background: 'radial-gradient(circle at 30% 30%, rgba(6,182,212,0.3), rgba(99,102,241,0.2), rgba(6,182,212,0.05))',
              border: '2px solid rgba(6,182,212,0.6)',
              boxShadow: '0 0 40px rgba(6,182,212,0.3), 0 0 80px rgba(99,102,241,0.15), inset 0 0 30px rgba(6,182,212,0.1)',
            }}
            animate={{ scale: [1, 1.03, 1] }}
            transition={{ duration: 4, repeat: Infinity, ease: 'easeInOut' }}
            whileHover={{ scale: 1.1, boxShadow: '0 0 60px rgba(6,182,212,0.5), 0 0 100px rgba(99,102,241,0.3)' }}
          >
            <Database className="w-10 h-10 text-cyan-400 group-hover:text-cyan-300 transition-colors" />
            <div className="absolute -top-1 -right-1 w-5 h-5 rounded-full bg-cyan-500/20 border border-cyan-400/40 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity">
              <ExternalLink className="w-3 h-3 text-cyan-300" />
            </div>
          </motion.div>
        </a>

        {/* Orbiting particles */}
        {[0, 1, 2, 3].map((i) => (
          <motion.div
            key={i}
            className="absolute w-2 h-2 rounded-full bg-cyan-400 pointer-events-none"
            style={{
              top: '50%',
              left: '50%',
              boxShadow: '0 0 6px rgba(6,182,212,0.8)',
            }}
            animate={{
              x: [
                Math.cos((i * Math.PI) / 2) * 40,
                Math.cos((i * Math.PI) / 2 + Math.PI / 2) * 40,
                Math.cos((i * Math.PI) / 2 + Math.PI) * 40,
                Math.cos((i * Math.PI) / 2 + (3 * Math.PI) / 2) * 40,
                Math.cos((i * Math.PI) / 2 + 2 * Math.PI) * 40,
              ],
              y: [
                Math.sin((i * Math.PI) / 2) * 40,
                Math.sin((i * Math.PI) / 2 + Math.PI / 2) * 40,
                Math.sin((i * Math.PI) / 2 + Math.PI) * 40,
                Math.sin((i * Math.PI) / 2 + (3 * Math.PI) / 2) * 40,
                Math.sin((i * Math.PI) / 2 + 2 * Math.PI) * 40,
              ],
            }}
            transition={{ duration: 6 + i, repeat: Infinity, ease: 'linear' }}
          />
        ))}
      </div>

      {/* Label */}
      <motion.div
        className="mt-4 text-center"
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.5 }}
      >
        <div className="text-sm font-bold text-cyan-300 tracking-wider">KNOWLEDGE GRAPH</div>
        <div className="text-[10px] text-omnibus-muted">Omnibus Oracle · Click to explore</div>
      </motion.div>
    </div>
  )
}
