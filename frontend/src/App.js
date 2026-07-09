import React, { useMemo } from 'react';
import ReactFlow, { Background, Controls } from 'reactflow';
import TopNav from './TopNav';
import LeftSidebar from './LeftSidebar';
import BaseNode from './BaseNode';

// Crucial layout style injection
import 'reactflow/dist/style.css';

export default function App() {
  const nodeTypes = useMemo(() => ({ custom: BaseNode }), []);

  const initialNodes = [
    {
      id: 'node-1',
      type: 'custom',
      position: { x: 100, y: 100 },
      data: { label: 'Webhook Trigger', category: 'trigger', status: 'completed' }
    },
    {
      id: 'node-2',
      type: 'custom',
      position: { x: 400, y: 100 },
      data: { label: 'Gemini Summary', category: 'ai', status: 'running' }
    },
    {
      id: 'node-3',
      type: 'custom',
      position: { x: 700, y: 100 },
      data: { label: 'Database Vector', category: 'database', status: 'idle' }
    }
  ];

  const initialEdges = [
    { id: 'e1-2', source: 'node-1', target: 'node-2', animated: true, style: { stroke: '#10b981' } },
    { id: 'e2-3', source: 'node-2', target: 'node-3', animated: false, style: { stroke: '#cbd5e1' } }
  ];

  return (
    // Explicit full screen viewport boundaries to force dimensions down to child nodes
    <div className="w-screen h-screen flex flex-col bg-[#FCFBFA] text-[#1F2937] font-sans overflow-hidden select-none">
      <TopNav />

      <div className="flex-1 flex overflow-hidden w-full h-full">
        <LeftSidebar />

        {/* This main container wrapper must have absolute dimension traits to show the canvas */}
        <main className="flex-1 h-full w-full relative bg-[#FCFBFA]">
          <div className="absolute inset-0 w-full h-full">
            <ReactFlow
              nodes={initialNodes}
              edges={initialEdges}
              nodeTypes={nodeTypes}
              fitView
            >
              <Background color="#cbd5e1" gap={16} size={1} />
              <Controls className="!bg-white !border-slate-200/60 !shadow-sm !rounded-lg" />
            </ReactFlow>
          </div>
        </main>
      </div>
    </div>
  );
}