import { useMemo } from 'react'

interface GraphNode {
  id: string
  label: string
  type: string
  x: number
  y: number
}

interface GraphEdge {
  source: string
  target: string
  label: string
}

const TYPE_COLORS: Record<string, string> = {
  WorkItem: '#818cf8',
  PullRequest: '#a78bfa',
  Commit: '#f59e0b',
  File: '#10b981',
  Class: '#06b6d4',
  Method: '#ec4899',
  Test: '#34d399',
  Security: '#ef4444',
  Document: '#6366f1',
}

const TYPE_RADIUS: Record<string, number> = {
  WorkItem: 24,
  PullRequest: 20,
  Commit: 16,
  File: 16,
  Class: 18,
  Method: 14,
  Test: 14,
  Security: 14,
  Document: 16,
}

export default function TraceabilityGraph({ data }: { data: any[] }) {
  const { nodes, edges } = useMemo(() => {
    const nodeMap = new Map<string, GraphNode>()
    const edgeList: GraphEdge[] = []

    // Layout: layered left-to-right
    const layers = {
      WorkItem: 0,
      Document: 0.5,
      PullRequest: 1,
      Commit: 2,
      File: 3,
      Class: 4,
      Method: 5,
      Test: 6,
      Security: 6,
    }

    const layerCounts: Record<number, number> = {}

    const addNode = (id: string, label: string, type: string) => {
      if (nodeMap.has(id) || !id) return
      const layer = layers[type as keyof typeof layers] ?? 3
      layerCounts[layer] = (layerCounts[layer] || 0) + 1
      const y = layerCounts[layer] * 60
      const x = layer * 160 + 60
      nodeMap.set(id, { id, label, type, x, y })
    }

    const addEdge = (source: string, target: string, label: string) => {
      if (source && target && source !== target) {
        edgeList.push({ source, target, label })
      }
    }

    for (const record of data) {
      const wiId = record.wi_id || ''
      const prId = record.pr_id || ''
      const commitId = record.commit_hash?.slice(0, 7) || ''
      const filePath = record.file_path || ''
      const className = record.class_name || ''
      const methodName = record.method_name || ''
      const testName = record.test_name || ''
      const secFinding = record.security_finding || ''
      const docSection = record.doc_section || ''

      if (wiId) addNode(wiId, record.wi_title || wiId, 'WorkItem')
      if (docSection) addNode(`doc_${docSection}`, docSection, 'Document')
      if (prId) addNode(prId, record.pr_title || prId, 'PullRequest')
      if (commitId) addNode(commitId, commitId, 'Commit')
      if (filePath) addNode(filePath, filePath.split('/').pop() || filePath, 'File')
      if (className) addNode(className, className, 'Class')
      if (methodName) addNode(`${className}.${methodName}`, methodName, 'Method')
      if (testName) addNode(`test_${testName}`, testName, 'Test')
      if (secFinding) addNode(`sec_${secFinding}`, secFinding, 'Security')

      // Edges
      if (wiId && docSection) addEdge(wiId, `doc_${docSection}`, 'REFERENCES')
      if (wiId && prId) addEdge(wiId, prId, 'ASSOCIATED_WITH')
      if (prId && commitId) addEdge(prId, commitId, 'CONTAINS')
      if (commitId && filePath) addEdge(commitId, filePath, 'MODIFIES')
      if (filePath && className) addEdge(filePath, className, 'CONTAINS')
      if (className && methodName) addEdge(className, `${className}.${methodName}`, 'CONTAINS')
      if (methodName && testName) addEdge(`${className}.${methodName}`, `test_${testName}`, 'TESTS')
      if (methodName && secFinding) addEdge(`${className}.${methodName}`, `sec_${secFinding}`, 'HAS_FINDING')
    }

    return { nodes: Array.from(nodeMap.values()), edges: edgeList }
  }, [data])

  if (nodes.length === 0) {
    return <p className="text-omnibus-muted text-center py-8">Select a work item to visualize its traceability graph.</p>
  }

  const width = Math.max(1100, ...nodes.map((n) => n.x + 100))
  const height = Math.max(400, ...nodes.map((n) => n.y + 60))

  return (
    <div className="overflow-auto rounded-xl border border-omnibus-border/20 bg-omnibus-bg/30">
      <svg width={width} height={height} className="min-w-full">
        <defs>
          <marker id="arrowhead" markerWidth="8" markerHeight="6" refX="8" refY="3" orient="auto">
            <polygon points="0 0, 8 3, 0 6" fill="#64748b" />
          </marker>
        </defs>

        {/* Edges */}
        {edges.map((edge, i) => {
          const source = nodes.find((n) => n.id === edge.source)
          const target = nodes.find((n) => n.id === edge.target)
          if (!source || !target) return null
          return (
            <g key={i}>
              <line
                x1={source.x}
                y1={source.y}
                x2={target.x}
                y2={target.y}
                stroke="#475569"
                strokeWidth={1.5}
                markerEnd="url(#arrowhead)"
                opacity={0.6}
              />
            </g>
          )
        })}

        {/* Nodes */}
        {nodes.map((node) => {
          const radius = TYPE_RADIUS[node.type] || 14
          const color = TYPE_COLORS[node.type] || '#64748b'
          return (
            <g key={node.id}>
              <circle
                cx={node.x}
                cy={node.y}
                r={radius}
                fill={color}
                opacity={0.8}
                stroke={color}
                strokeWidth={2}
                strokeOpacity={0.4}
              />
              <text
                x={node.x}
                y={node.y + radius + 14}
                textAnchor="middle"
                fontSize={10}
                fill="#94a3b8"
                className="select-none"
              >
                {node.label.length > 15 ? node.label.slice(0, 15) + '…' : node.label}
              </text>
            </g>
          )
        })}
      </svg>

      {/* Legend */}
      <div className="flex flex-wrap gap-3 p-3 border-t border-omnibus-border/20">
        {Object.entries(TYPE_COLORS).map(([type, color]) => (
          <div key={type} className="flex items-center gap-1.5 text-xs text-omnibus-muted">
            <div className="w-3 h-3 rounded-full" style={{ backgroundColor: color }} />
            {type}
          </div>
        ))}
      </div>
    </div>
  )
}
