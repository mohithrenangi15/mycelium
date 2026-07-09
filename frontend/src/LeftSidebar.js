import React from 'react';
import { Search, Zap, Brain, GitBranch, Globe, Database, MessageSquare, Wrench } from 'lucide-react';

// Unified Mycelium Node Catalog Data
const categories = [
  { name: 'Trigger Nodes', icon: Zap, count: 2 },
  { name: 'AI Models', icon: Brain, count: 4 },
  { name: 'Logic & Branching', icon: GitBranch, count: 3 },
  { name: 'HTTP Webhooks', icon: Globe, count: 1 },
  { name: 'Database / Vectors', icon: Database, count: 3 },
  { name: 'Communications', icon: MessageSquare, count: 2 },
  { name: 'Utility Helpers', icon: Wrench, count: 5 },
];

export default function LeftSidebar() {
  return (
    <aside className="w-64 h-full border-r border-slate-200/60 bg-white flex flex-col z-40">
      
      {/* 1. Fluid Catalog Search Input */}
      <div className="p-4 border-b border-slate-200/60">
        <div className="relative">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400" />
          <input 
            type="text"
            placeholder="Search catalog..."
            className="w-full pl-9 pr-3 py-1.5 bg-[#FCFBFA] border border-slate-200/60 rounded-lg text-xs text-slate-700 placeholder:text-slate-400 focus:outline-none focus:border-slate-400 transition-all"
          />
        </div>
      </div>

      {/* 2. Microscopic Category Indexer */}
      <div className="flex-1 overflow-y-auto p-3 space-y-1">
        <div className="px-2 py-1.5 text-[10px] font-mono font-semibold uppercase tracking-wider text-slate-400">
          Node Categories
        </div>
        
        {categories.map((cat, index) => {
          const Icon = cat.icon;
          return (
            <button 
              key={index}
              className="w-full flex items-center justify-between px-3 py-2.5 rounded-xl hover:bg-[#FCFBFA] hover:border-slate-200/60 border border-transparent transition-all group text-left"
            >
              <div className="flex items-center gap-3">
                <Icon className="w-4 h-4 text-slate-400 group-hover:text-slate-700 transition-colors" />
                <span className="text-xs font-medium text-slate-600 group-hover:text-slate-900">
                  {cat.name}
                </span>
              </div>
              <span className="text-[10px] font-mono text-slate-300 group-hover:text-slate-400">
                {cat.count}
              </span>
            </button>
          );
        })}
      </div>

      {/* 3. Subterranean Canvas Heartbeat Status */}
      <div className="p-4 border-t border-slate-200/60 bg-[#FCFBFA]/50">
        <div className="flex items-center gap-2">
          <div className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
          <span className="text-[9px] font-mono tracking-widest text-slate-400 uppercase">
            Canvas Synced
          </span>
        </div>
      </div>
      
    </aside>
  );
}