const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export async function fetchApi<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { 'Content-Type': 'application/json', ...options?.headers },
    ...options,
  });
  if (!res.ok) throw new Error(`API Error: ${res.status} ${res.statusText}`);
  return res.json();
}

export const api = {
  // Agents
  getAgents: () => fetchApi<any[]>('/api/agents/'),
  executeAgent: (agentName: string, inputData: any) =>
    fetchApi<any>('/api/agents/execute', {
      method: 'POST',
      body: JSON.stringify({ agent_name: agentName, input_data: inputData }),
    }),

  // Logs
  getLogs: (limit = 50) => fetchApi<any>(`/api/logs/?limit=${limit}`),
  getLogStats: () => fetchApi<any[]>('/api/logs/stats'),
  getLog: (id: string) => fetchApi<any>(`/api/logs/${id}`),

  // Policies
  getPolicies: () => fetchApi<any>('/api/policies/'),
  testPolicies: () => fetchApi<any>('/api/policies/test', { method: 'POST' }),
  evaluatePolicy: (policyName: string, input: any) =>
    fetchApi<any>(`/api/policies/evaluate?policy_name=${policyName}`, {
      method: 'POST',
      body: JSON.stringify(input),
    }),

  // Graph
  getGraphStats: () => fetchApi<any>('/api/graph/stats'),
  getWorkItems: () => fetchApi<any[]>('/api/graph/work-items'),
  getWorkItemDetail: (id: string) => fetchApi<any[]>(`/api/graph/work-items/${id}`),
  getPullRequests: () => fetchApi<any[]>('/api/graph/pull-requests'),
  getFlows: (environment?: string) =>
    fetchApi<any[]>(`/api/graph/flows${environment ? `?environment=${encodeURIComponent(environment)}` : ''}`),
  getEnvironments: () => fetchApi<any[]>('/api/graph/environments'),
  getSecurityFindings: () => fetchApi<any[]>('/api/graph/security-findings'),
  getIterations: () => fetchApi<any[]>('/api/graph/iterations'),
  getIncidents: () => fetchApi<any[]>('/api/graph/incidents'),
  getNodesByLabel: (label: string, limit = 25) =>
    fetchApi<any[]>(`/api/graph/nodes/${encodeURIComponent(label)}?limit=${limit}`),
  getTestCoverage: () => fetchApi<any>('/api/graph/test-coverage'),
  getFlowMetrics: (flowName: string, periodType: string = 'DAILY', environment?: string) =>
    fetchApi<any[]>(`/api/graph/flows/${encodeURIComponent(flowName)}/metrics?period_type=${periodType}${environment ? `&environment=${encodeURIComponent(environment)}` : ''}`),

  // Live demo: governance injection
  injectCriticalFinding: (prId: string) =>
    fetchApi<any>(`/api/graph/inject-critical-finding?pr_id=${encodeURIComponent(prId)}`, {
      method: 'POST',
    }),
  clearInjectedFindings: () =>
    fetchApi<any>('/api/graph/injected-findings', { method: 'DELETE' }),
  executeAgentDirect: (agentName: string, inputData: any) =>
    fetchApi<any>(`/api/agents/execute/${encodeURIComponent(agentName)}`, {
      method: 'POST',
      body: JSON.stringify(inputData),
    }),

  // Health
  getHealth: () => fetchApi<any>('/health'),

  // Agent Registry — dynamic agents
  registerAgent: (data: {
    name: string
    display_name?: string
    description?: string
    execution_mode?: string
    trigger?: string
    input_requirements?: string[]
    policy_gate?: string
    position_after?: string
    position_before?: string
    system_prompt?: string
  }) =>
    fetchApi<any>('/api/agents/registry/register', {
      method: 'POST',
      body: JSON.stringify(data),
    }),

  unregisterAgent: (agentId: string) =>
    fetchApi<any>(`/api/agents/registry/${encodeURIComponent(agentId)}`, {
      method: 'DELETE',
    }),

  updateSubAgents: (agentId: string, subAgents: { id: string; name: string; description: string; connected_to: string[] }[]) =>
    fetchApi<any>(`/api/agents/registry/${encodeURIComponent(agentId)}/sub-agents`, {
      method: 'PUT',
      body: JSON.stringify({ sub_agents: subAgents }),
    }),

  getSubAgents: (agentId: string) =>
    fetchApi<any[]>(`/api/agents/registry/${encodeURIComponent(agentId)}/sub-agents`),

  executeSubAgents: (agentName: string, inputData: any) =>
    fetchApi<any>(`/api/agents/execute/${encodeURIComponent(agentName)}/sub-agents`, {
      method: 'POST',
      body: JSON.stringify(inputData),
    }),
};
