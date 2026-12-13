import { defineTool } from '@deepseek-ai/dsh-tools'

export const name = 'classroom-greet'
export const inject = ['tools']

export function apply(ctx) {
  ctx.tools.register(defineTool({
    name: 'greet',
    description: 'Greet the named person.',
    parameters: { name: { type: 'string', required: true, description: 'Who to greet' } },
    output: {
      schema: { type: 'string' },
      render: (_args, text) => [{ type: 'text', text }],
    },
    async execute({ name }) {
      return `Hello, ${name}!`
    },
  }))
}
