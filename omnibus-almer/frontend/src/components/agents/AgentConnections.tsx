import { useEffect, useRef } from 'react'

interface Connection {
  fromX: number
  fromY: number
  toX: number
  toY: number
  color: string
}

interface Props {
  connections: Connection[]
  width: number
  height: number
}

export default function AgentConnections({ connections, width, height }: Props) {
  const canvasRef = useRef<HTMLCanvasElement>(null)
  const animRef = useRef<number>(0)
  const particlesRef = useRef<Particle[]>([])

  interface Particle {
    connIdx: number
    t: number
    speed: number
    size: number
  }

  useEffect(() => {
    // Initialize particles - 3 per connection
    const particles: Particle[] = []
    connections.forEach((_, i) => {
      for (let p = 0; p < 3; p++) {
        particles.push({
          connIdx: i,
          t: Math.random(),
          speed: 0.002 + Math.random() * 0.003,
          size: 1.5 + Math.random() * 1.5,
        })
      }
    })
    particlesRef.current = particles
  }, [connections])

  useEffect(() => {
    const canvas = canvasRef.current
    if (!canvas) return
    const ctx = canvas.getContext('2d')
    if (!ctx) return

    canvas.width = width * window.devicePixelRatio
    canvas.height = height * window.devicePixelRatio
    ctx.scale(window.devicePixelRatio, window.devicePixelRatio)

    const animate = () => {
      ctx.clearRect(0, 0, width, height)

      // Draw connection lines
      connections.forEach((conn) => {
        const gradient = ctx.createLinearGradient(conn.fromX, conn.fromY, conn.toX, conn.toY)
        gradient.addColorStop(0, conn.color + '40')
        gradient.addColorStop(0.5, conn.color + '80')
        gradient.addColorStop(1, conn.color + '40')

        ctx.beginPath()
        ctx.moveTo(conn.fromX, conn.fromY)
        // Curved line via midpoint offset
        const mx = (conn.fromX + conn.toX) / 2
        const my = (conn.fromY + conn.toY) / 2
        const dx = conn.toX - conn.fromX
        const dy = conn.toY - conn.fromY
        const nx = -dy * 0.1
        const ny = dx * 0.1
        ctx.quadraticCurveTo(mx + nx, my + ny, conn.toX, conn.toY)
        ctx.strokeStyle = gradient
        ctx.lineWidth = 1
        ctx.stroke()
      })

      // Animate particles
      particlesRef.current.forEach((p) => {
        p.t += p.speed
        if (p.t > 1) p.t = 0

        const conn = connections[p.connIdx]
        if (!conn) return

        const mx = (conn.fromX + conn.toX) / 2
        const my = (conn.fromY + conn.toY) / 2
        const dx = conn.toX - conn.fromX
        const dy = conn.toY - conn.fromY
        const nx = -dy * 0.1
        const ny = dx * 0.1

        // Quadratic bezier point
        const t = p.t
        const x = (1 - t) * (1 - t) * conn.fromX + 2 * (1 - t) * t * (mx + nx) + t * t * conn.toX
        const y = (1 - t) * (1 - t) * conn.fromY + 2 * (1 - t) * t * (my + ny) + t * t * conn.toY

        ctx.beginPath()
        ctx.arc(x, y, p.size, 0, Math.PI * 2)
        ctx.fillStyle = conn.color
        ctx.shadowColor = conn.color
        ctx.shadowBlur = 8
        ctx.fill()
        ctx.shadowBlur = 0
      })

      animRef.current = requestAnimationFrame(animate)
    }

    animate()
    return () => cancelAnimationFrame(animRef.current)
  }, [connections, width, height])

  return (
    <canvas
      ref={canvasRef}
      className="absolute inset-0 pointer-events-none"
      style={{ width, height }}
    />
  )
}
