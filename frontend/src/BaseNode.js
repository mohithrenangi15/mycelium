import React from 'react';
import { Handle, Position } from 'reactflow';
import { Zap, Brain, GitBranch, Globe, Database, MessageSquare, Wrench, HelpCircle } from 'lucide-react';

// Monochrome icon dictionary mapping categories to corresponding symbols
const iconMap = {
  trigger: Zap,
  ai: Brain,
  logic: GitBranch,
  http: Globe,
  database: Database,
  communication: MessageSquare,
  utility: Wrench
};

export default function BaseNode({ data, selected }) {
  // Safe fallback to help icon if category is unspecified
  const IconComponent = iconMap[data.category] || HelpCircle;
  const status = data.status || 'idle'; // idle, running, completed, failed

  // Mapping custom borders and glows based on state tokens
  const statusStyles = {
    idle: 'border-slate-200/80 bg-white shadow-sm',
    running: 'border-emerald-500 bg-white shadow-[0_0_12px_rgba(16,185,129,0.15)] animate-pulse',
    completed: 'border-emerald-600/60 bg-white shadow-sm',
    failed: 'border-rose-500 bg-white shadow-sm'
  };

  return (
    <div 
      className={`w-52 rounded-xl border p-3.5 transition-all duration-300 relative ${statusStyles[status]} ${
        selected ? 'ring-1 ring-cyan-500 border-cyan-500' : ''
      }`}
    >
      {/* Target Handle: Nutrient connection entry handle */}
      <Handle 
        type="target" 
        position={Position.Left} 
        className="!w-2 !h-2 !bg-slate-300 !border-white hover:!bg-cyan-500 transition-colors"
      />

      {/* Main Node Content Body */}
      <div className="flex items-start gap-3">
        {/* Rounded Icon Enclosure Container */}
        <div className={`p-2 rounded-lg border ${
          status === 'running' ? 'bg-emerald-50 border-emerald-200 text-emerald-600' : 'bg-slate-50 border-slate-100 text-slate-500'
        }`}>
          <IconComponent className="w-4 h-4" />
        </div>

        {/* Textual Identity Information Meta Stack */}
        <div className="flex-1 min-w-0">
          <h3 className="text-xs font-semibold text-slate-800 truncate tracking-tight">
            {data.label || 'Unnamed Node'}
          </h3>
          <p className="text-[10px] text-slate-400 font-mono tracking-wide capitalize mt-0.5">
            {data.category || 'Utility'}
          </p>
        </div>
      </div>

      {/* Subterranean Tiny execution status pill metadata */}
      <div className="mt-3 pt-2 border-t border-slate-100 flex items-center justify-between text-[9px] font-mono text-slate-400">
        <span className="uppercase tracking-wider">Status</span>
        <span className={`font-medium tracking-wide uppercase ${
          status === 'running' ? 'text-emerald-500' : 
          status === 'completed' ? 'text-emerald-600' : 
          status === 'failed' ? 'text-rose-500' : 'text-slate-400'
        }`}>
          {status}
        </span>
      </div>

      {/* Source Handle: Nutrient connection departure handle */}
      <Handle 
        type="source" 
        position={Position.Right} 
        className="!w-2 !h-2 !bg-slate-300 !border-white hover:!bg-cyan-500 transition-colors"
      />
    </div>
  );
}