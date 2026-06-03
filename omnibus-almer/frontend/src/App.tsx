import { Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import Dashboard from './pages/Dashboard'
import AgentsPage from './pages/AgentsPageNew'
import AgentExecute from './pages/AgentExecute'
import LogsPage from './pages/LogsPage'
import PoliciesPage from './pages/PoliciesPage'
import GraphExplorer from './pages/GraphExplorer'
import FlowAnalytics from './pages/FlowAnalytics'

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route path="/" element={<Dashboard />} />
        <Route path="/agents" element={<AgentsPage />} />
        <Route path="/agents/:agentName" element={<AgentExecute />} />
        <Route path="/logs" element={<LogsPage />} />
        <Route path="/policies" element={<PoliciesPage />} />
        <Route path="/graph" element={<GraphExplorer />} />
        <Route path="/flows" element={<FlowAnalytics />} />
      </Route>
    </Routes>
  )
}
