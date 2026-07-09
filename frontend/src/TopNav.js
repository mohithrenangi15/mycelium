import React from 'react';
import { Play, Save, CloudUpload, Settings, User, Activity } from 'lucide-react';

export default function TopNav() {
  return (
    <header className="h-14 w-full border-b border-slate-200/60 bg-white flex items-center justify-between px-6 z-50">
      
      {/* Left Side: Branding, Context & Version */}
      <div className="flex items-center gap-3">
        <div className="w-6 h-6 rounded bg-slate-900 flex items-center justify-center shadow-sm">
          <Activity className="w-3.5 h-3.5 text-white" />
        </div>
        <span className="font-semibold text-slate-900 tracking-tight text-sm">Mycelium</span>
        <span className="text-slate-300 mx-1">/</span>
        <span className="text-slate-500 text-sm font-medium">Core Workspace</span>
        <span className="ml-3 px-2 py-0.5 rounded-full bg-slate-50 border border-slate-200/60 text-[10px] text-slate-400 font-mono tracking-wider">
          v1.0.0
        </span>
      </div>

      {/* Right Side: Execution Actions & System Profiles */}
      <div className="flex items-center gap-4">
        <div className="flex items-center gap-2 border-r border-slate-200/60 pr-4">
          <button className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium text-slate-600 hover:text-slate-900 hover:bg-slate-50 rounded-md transition-colors">
            <Save className="w-3.5 h-3.5" />
            Save
          </button>
          <button className="flex items-center gap-1.5 px-3 py-1.5 text-xs font-medium text-slate-600 hover:text-slate-900 hover:bg-slate-50 rounded-md transition-colors">
            <CloudUpload className="w-3.5 h-3.5" />
            Deploy
          </button>
          
          {/* Primary Call-to-Action: Run Loop */}
          <button className="flex items-center gap-1.5 px-4 py-1.5 text-xs font-medium bg-slate-900 text-white hover:bg-slate-800 rounded-md shadow-sm transition-all ml-1">
            <Play className="w-3.5 h-3.5 fill-current" />
            Run
          </button>
        </div>
        
        {/* Secondary Navigation Assets */}
        <div className="flex items-center gap-3 text-slate-400">
          <button className="hover:text-slate-900 transition-colors">
            <Settings className="w-4 h-4" />
          </button>
          <button className="hover:text-slate-900 transition-colors">
            <User className="w-4 h-4" />
          </button>
        </div>
      </div>

    </header>
  );
}