import { Outlet, NavLink } from 'react-router-dom'
import { 
  LayoutDashboard, Bot, ScrollText, Shield, GitBranch, Activity, 
  Zap, Database
} from 'lucide-react'
import clsx from 'clsx'

const navItems = [
  { to: '/', icon: LayoutDashboard, label: 'Dashboard' },
  { to: '/agents', icon: Bot, label: 'Agents' },
  { to: '/graph', icon: Database, label: 'Knowledge Graph' },
  { to: '/flows', icon: Activity, label: 'Flow Analytics' },
  { to: '/policies', icon: Shield, label: 'Governance' },
  { to: '/logs', icon: ScrollText, label: 'Audit Trail' },
]

export default function Layout() {
  return (
    <div className="flex h-screen overflow-hidden">
      {/* Sidebar */}
      <aside className="w-72 border-r border-omnibus-border/50 bg-omnibus-surface/50 backdrop-blur-xl flex flex-col">
        {/* Logo */}
        <div className="p-6 border-b border-omnibus-border/30">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center shadow-lg shadow-indigo-500/20">
              <Zap className="w-5 h-5 text-white" />
            </div>
            <div>
              <h1 className="text-lg font-bold text-white tracking-tight">Omnibus ALMer</h1>
              <p className="text-[10px] uppercase tracking-[0.2em] text-omnibus-muted">Knowledge Graph ALM</p>
            </div>
          </div>
        </div>

        {/* Navigation */}
        <nav className="flex-1 p-4 space-y-1">
          {navItems.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              end={item.to === '/'}
              className={({ isActive }) =>
                clsx(
                  'flex items-center gap-3 px-4 py-3 rounded-xl text-sm font-medium transition-all duration-200',
                  isActive
                    ? 'bg-omnibus-accent/10 text-omnibus-accent-glow border border-omnibus-accent/20 shadow-sm shadow-omnibus-accent/10'
                    : 'text-omnibus-muted hover:text-white hover:bg-white/5'
                )
              }
            >
              <item.icon className="w-5 h-5" />
              {item.label}
            </NavLink>
          ))}
        </nav>

        {/* Bottom section */}
        <div className="p-4 border-t border-omnibus-border/30">
          <div className="glass-card p-4">
            <div className="flex items-center gap-2 mb-2">
              <div className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
              <span className="text-xs text-omnibus-muted">System Status</span>
            </div>
            <div className="grid grid-cols-3 gap-2 text-center">
              <div>
                <div className="text-xs text-emerald-400 font-mono">API</div>
                <div className="text-[10px] text-omnibus-muted">Online</div>
              </div>
              <div>
                <div className="text-xs text-emerald-400 font-mono">Neo4j</div>
                <div className="text-[10px] text-omnibus-muted">Online</div>
              </div>
              <div>
                <div className="text-xs text-emerald-400 font-mono">OPA</div>
                <div className="text-[10px] text-omnibus-muted">Online</div>
              </div>
            </div>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto bg-hero-glow">
        <div className="p-8">
          <Outlet />
        </div>
      </main>
    </div>
  )
}
