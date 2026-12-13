import { writeFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

const plugin = fileURLToPath(new URL('./greet-tool.mjs', import.meta.url))
const overlay = new URL('./cordis.local.yml', import.meta.url)
writeFileSync(overlay, `- insert:\n    - id: classroom-greet\n      name: ${JSON.stringify(plugin)}\n`)
console.log('Wrote classroom/cordis.local.yml for this computer.')
