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
  getFlows: () => fetchApi<any[]>('/api/graph/flows'),
  getSecurityFindings: () => fetchApi<any[]>('/api/graph/security-findings'),
  getIterations: () => fetchApi<any[]>('/api/graph/iterations'),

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
};
