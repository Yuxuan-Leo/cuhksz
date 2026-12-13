import { Context } from '@deepseek-ai/cordis'
import SystemPrompt from '@deepseek-ai/dsh-system-prompt'
import Tools from '@deepseek-ai/dsh-tools'
import * as GreetPlugin from './greet-tool.mjs'

const ctx = new Context()
try {
  await ctx.plugin(SystemPrompt)
  await ctx.plugin(Tools)
  await ctx.plugin(GreetPlugin)
  ctx.on('tools/result', (call, result) => {
    console.log('Tool returned:', call.name, result.content)
  })
  const args = { name: process.argv[2] ?? 'Ada' }
  console.log('Calling greet with', args)
  const result = await ctx.tools.execute({
    callId: 'demo-1', name: 'greet', arguments: args,
    signal: new AbortController().signal,
  })
  if (result.isError || !result.content.some(block => block.type === 'text' && block.text)) {
    throw new Error('The greet tool did not return a greeting')
  }
} finally {
  await ctx.fiber.dispose()
}
