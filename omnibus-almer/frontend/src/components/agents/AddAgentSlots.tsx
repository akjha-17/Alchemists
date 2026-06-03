import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Plus, X, Bot, Loader2 } from 'lucide-react'
import { api } from '../../lib/api'

interface Props {
  /** Positions of the "+" buttons — midpoints between consecutive agents */
  slots: { x: number; y: number; betweenA: string; betweenB: string }[]
  onAddAgent: (name: string, description: string, betweenA: string, betweenB: string) => void
}

export default function AddAgentSlots({ slots, onAddAgent }: Props) {
  const [activeSlot, setActiveSlot] = useState<number | null>(null)
  const [form, setForm] = useState({
    name: '',
    description: '',
    execution_mode: 'llm',
    trigger: 'manual',
  })
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState('')

  const submit = async () => {
    if (!form.name.trim()) return
    const slot = slots[activeSlot!]
    setSaving(true)
    setError('')

    try {
      // Register with backend → persists to Neo4j
      await api.registerAgent({
        name: form.name.trim(),
        display_name: form.name.trim(),
        description: form.description.trim(),
        execution_mode: form.execution_mode,
        trigger: form.trigger,
        position_after: slot.betweenA,
        position_before: slot.betweenB,
        policy_gate: 'omnibus/actions',
      })
      // Update frontend state
      onAddAgent(form.name.trim(), form.description.trim(), slot.betweenA, slot.betweenB)
      setForm({ name: '', description: '', execution_mode: 'llm', trigger: 'manual' })
      setActiveSlot(null)
    } catch (e: any) {
      setError(e.message || 'Failed to register agent')
    } finally {
      setSaving(false)
    }
  }

  return (
    <>
      {/* Floating "+" buttons at midpoints */}
      {slots.map((slot, i) => (
        <motion.div
          key={i}
          className="absolute z-20"
          style={{ left: slot.x, top: slot.y, transform: 'translate(-50%, -50%)' }}
          initial={{ opacity: 0, scale: 0 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ delay: 1.5 + i * 0.1 }}
        >
          <motion.button
            className="w-7 h-7 rounded-full flex items-center justify-center bg-white/5 border border-dashed border-white/20 text-white/40 hover:text-white hover:bg-indigo-500/20 hover:border-indigo-400/50 transition-all"
            whileHover={{ scale: 1.3 }}
            whileTap={{ scale: 0.9 }}
            onClick={() => setActiveSlot(i)}
            title={`Add agent between ${slot.betweenA} and ${slot.betweenB}`}
          >
            <Plus className="w-3.5 h-3.5" />
          </motion.button>
        </motion.div>
      ))}

      {/* Add Agent Modal */}
      <AnimatePresence>
        {activeSlot !== null && (
          <>
            <motion.div
              className="fixed inset-0 bg-black/50 backdrop-blur-sm z-[60]"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              onClick={() => setActiveSlot(null)}
            />
            <motion.div
              className="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 z-[70] w-[400px] rounded-2xl p-6"
              style={{
                background: 'linear-gradient(135deg, rgba(26,34,53,0.98), rgba(10,14,26,0.98))',
                border: '1px solid rgba(99,102,241,0.3)',
                boxShadow: '0 0 60px rgba(99,102,241,0.15), 0 25px 50px rgba(0,0,0,0.5)',
              }}
              initial={{ opacity: 0, scale: 0.8, y: 20 }}
              animate={{ opacity: 1, scale: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.9 }}
            >
              <div className="flex items-center justify-between mb-5">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 rounded-lg bg-indigo-500/20 border border-indigo-500/30 flex items-center justify-center">
                    <Bot className="w-5 h-5 text-indigo-400" />
                  </div>
                  <div>
                    <h3 className="text-lg font-semibold text-white">Introduce Agent</h3>
                    <p className="text-[11px] text-omnibus-muted">
                      Between {slots[activeSlot].betweenA} & {slots[activeSlot].betweenB}
                    </p>
                  </div>
                </div>
                <button
                  onClick={() => setActiveSlot(null)}
                  className="p-1.5 rounded-lg hover:bg-white/10 text-omnibus-muted hover:text-white"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>

              <div className="space-y-4">
                <div>
                  <label className="text-xs text-omnibus-muted uppercase tracking-wider mb-1 block">
                    Agent Name
                  </label>
                  <input
                    className="input-dark text-sm"
                    placeholder="e.g. ArchitectureReviewer"
                    value={form.name}
                    onChange={(e) => setForm({ ...form, name: e.target.value })}
                    autoFocus
                  />
                </div>
                <div>
                  <label className="text-xs text-omnibus-muted uppercase tracking-wider mb-1 block">
                    Description
                  </label>
                  <input
                    className="input-dark text-sm"
                    placeholder="What does this agent do?"
                    value={form.description}
                    onChange={(e) => setForm({ ...form, description: e.target.value })}
                  />
                </div>
                <div className="grid grid-cols-2 gap-3">
                  <div>
                    <label className="text-xs text-omnibus-muted uppercase tracking-wider mb-1 block">
                      Execution Mode
                    </label>
                    <select
                      className="input-dark text-sm w-full"
                      value={form.execution_mode}
                      onChange={(e) => setForm({ ...form, execution_mode: e.target.value })}
                    >
                      <option value="llm">LLM-Powered</option>
                      <option value="rule">Rule-Based</option>
                      <option value="webhook">External Webhook</option>
                    </select>
                  </div>
                  <div>
                    <label className="text-xs text-omnibus-muted uppercase tracking-wider mb-1 block">
                      Trigger
                    </label>
                    <select
                      className="input-dark text-sm w-full"
                      value={form.trigger}
                      onChange={(e) => setForm({ ...form, trigger: e.target.value })}
                    >
                      <option value="manual">Manual</option>
                      <option value="on_pr">On PR Created</option>
                      <option value="on_work_item">On Work Item</option>
                      <option value="scheduled">Scheduled</option>
                    </select>
                  </div>
                </div>

                {error && (
                  <p className="text-xs text-red-400 bg-red-500/10 rounded-lg px-3 py-2">{error}</p>
                )}

                <button
                  onClick={submit}
                  disabled={!form.name.trim() || saving}
                  className="w-full py-2.5 rounded-xl bg-indigo-500/20 hover:bg-indigo-500/30 border border-indigo-500/40 text-indigo-200 font-medium text-sm disabled:opacity-40 disabled:cursor-not-allowed transition-all flex items-center justify-center gap-2"
                >
                  {saving ? (
                    <Loader2 className="w-4 h-4 animate-spin" />
                  ) : (
                    <Plus className="w-4 h-4" />
                  )}
                  {saving ? 'Registering...' : 'Register & Add to Network'}
                </button>
              </div>

            </motion.div>
          </>
        )}
      </AnimatePresence>
    </>
  )
}
