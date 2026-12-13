import path from 'node:path';
import fs from 'node:fs';
export default function(pi:any){
 pi.on('tool_call',async(e:any,ctx:any)=>{
  if(fs.existsSync(path.join(ctx.cwd,'.auto/completion.json')) && (['write','edit','run_experiment','init_experiment','log_experiment','subagent'].includes(e.toolName) || (e.toolName==='bash' && e.input.command.trim()==='bash .auto/measure.sh'))) return {block:true,reason:'This experiment is complete. Summarize the saved results. Use /research-phase speed to explicitly open a new research phase while preserving history.'};
  if(['write','edit'].includes(e.toolName)&&path.resolve(ctx.cwd,e.input.path)!==path.join(ctx.cwd,'candidate.json'))return {block:true,reason:'Only candidate.json is editable in both comparison arms.'};
  if(e.toolName==='bash'&&!['bash .auto/measure.sh','bash .auto/checks.sh','git rev-parse --short HEAD'].includes(e.input.command.trim()))return {block:true,reason:'Use the shared measurement/check commands or git rev-parse --short HEAD.'};
  if(e.toolName==='run_experiment'&&e.input.command.trim()!=='bash .auto/measure.sh')return {block:true,reason:'Use the shared fixed measurement command.'};
 });
}
