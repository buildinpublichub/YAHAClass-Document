import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Mood } from '../types'

const mood = atom({ plugin: 'pixel-buddy', key: 'mood' } as const, 'idle' as Mood)

const KEY = 'buddy'
const ROWS = 3
const WALK_KEY = 'walk'
const SUCCESS_MS = 4000
const HOLD_MS = 3000 // a tool's animation stays at least this long, so it never just flickers
const SLEEP_MS = 5 * 60 * 1000

const TOOL_MOODS: Record<string, Mood> = {
  Edit: 'coding',
  MultiEdit: 'coding',
  Write: 'coding',
  NotebookEdit: 'coding',
  Bash: 'terminal',
  Read: 'search',
  Grep: 'search',
  Glob: 'search',
  WebSearch: 'browse',
  WebFetch: 'browse',
  Agent: 'agents',
  Task: 'agents',
}

type Meta = Record<Mood | 'walk', { frames: number; ms: number; columns: number; subSteps?: number }>
type Timer = ReturnType<EngineInterface['clock']['every']>

const buddy: {
  meta: Meta | null
  current: Mood
  frame: number
  site: string | null
  ticker: Timer | null
  later: Timer | null
  walking: boolean
  walkFrame: number
  walkColumn: number
  walkSpan: number
  acting: boolean // while Claude works: true shows the mood's animation, false walks the dog
  running: number // tool calls still running
  isHeld: boolean // the mood has not yet stayed HOLD_MS
  hold: Timer | null
} = {
  meta: null, current: 'idle', frame: 0, site: null, ticker: null, later: null,
  walking: false, walkFrame: 0, walkColumn: 0, walkSpan: 0,
  acting: false, running: 0, isHeld: false, hold: null,
}

// What the idle character says: lines the person keeps in ~/.claude/pixel-buddy.json,
// read again before each new line, so an edit shows within a few seconds.
type Talk = {
  idleMessages: string[]
  intervalSeconds: number
  order: 'random' | 'sequence'
  typewriter: boolean
  textColor: string
  font: 'system' | 'terminal'
  textSize: number
}
const TALK_DEFAULTS: Talk = {
  idleMessages: ['等你发号施令～'],
  intervalSeconds: 8,
  order: 'random',
  typewriter: true,
  textColor: '#d97757',
  font: 'system',
  textSize: 1.1,
}
// A line drawn in the system font: PNGs one row tall, k.png the first k characters.
type Drawn = { dir: string; columns: number; count: number; rows: number }
const SAY_KEY = 'say'
const ROW_PX = 64
const talk: {
  config: Talk
  path: string | null
  cache: string | null
  canDraw: boolean // false once drawing has failed here (not macOS): plain terminal text from then on
  request: number
  index: number
  text: string
  drawn: Drawn | null
  shown: number
  seconds: number
  timer: Timer | null
} = {
  config: TALK_DEFAULTS, path: null, cache: null, canDraw: true, request: 0,
  index: -1, text: '', drawn: null, shown: 0, seconds: 0, timer: null,
}

async function loadTalk($: EngineInterface): Promise<void> {
  if (talk.path === null) {
    const home = await $.env.get('HOME')
    if (home === undefined) return
    talk.path = `${home}/.claude/pixel-buddy.json`
    talk.cache = `${home}/Library/Caches/pixel-buddy`
  }
  let raw: string
  try {
    raw = await $.fs.read(talk.path)
  } catch {
    // first run: lay down the defaults where the person can edit them
    raw = await $.fs.read(`${$.plugin.root}/config.default.json`)
    await $.fs.write(talk.path, raw).catch(() => undefined)
  }
  try {
    const c = JSON.parse(raw) as Partial<Talk>
    const lines = Array.isArray(c.idleMessages)
      ? c.idleMessages.filter((m): m is string => typeof m === 'string' && m.trim() !== '')
      : []
    talk.config = {
      idleMessages: lines.length > 0 ? lines : TALK_DEFAULTS.idleMessages,
      intervalSeconds:
        typeof c.intervalSeconds === 'number' && c.intervalSeconds >= 1 ? c.intervalSeconds : TALK_DEFAULTS.intervalSeconds,
      order: c.order === 'sequence' ? 'sequence' : 'random',
      typewriter: c.typewriter !== false,
      textColor: typeof c.textColor === 'string' && c.textColor !== '' ? c.textColor : TALK_DEFAULTS.textColor,
      font: c.font === 'terminal' ? 'terminal' : 'system',
      textSize: typeof c.textSize === 'number' ? Math.min(3, Math.max(0.5, c.textSize)) : TALK_DEFAULTS.textSize,
    }
  } catch {
    // a file mid-edit or not valid JSON: keep the last good settings
  }
}

function hash(text: string): string {
  let h = 5381
  for (const c of text) h = ((h * 33) ^ (c.codePointAt(0) ?? 0)) >>> 0
  return h.toString(16)
}

// Draws the line in the macOS system font (cached by its text and color), or null where
// that cannot be done, and the line is then shown as terminal text.
async function draw($: EngineInterface, text: string): Promise<Drawn | null> {
  if (talk.config.font !== 'system' || !talk.canDraw || talk.cache === null) return null
  const size = talk.config.textSize
  const dir = `${talk.cache}/${hash(`${text}\n${talk.config.textColor}\n${ROW_PX}\n${size}\nfeet`)}`
  try {
    const [columns, count, rows] = (await $.fs.read(`${dir}/info.txt`)).split(' ').map(Number)
    if (columns && rows && count !== undefined && !Number.isNaN(count)) return { dir, columns, count, rows }
  } catch {
    // not drawn yet
  }
  try {
    const ran = await $.process.run(
      ['/usr/bin/osascript', '-l', 'JavaScript', `${$.plugin.root}/scripts/render-text.js`, text, talk.config.textColor, dir, String(ROW_PX), String(size)],
      { timeoutMs: 15000 },
    )
    const [columns, count, rows] = ran.stdout.trim().split(' ').map(Number)
    if (ran.exitCode !== 0 || !columns || !rows || count === undefined || Number.isNaN(count)) throw new Error(ran.stderr)
    await $.fs.write(`${dir}/info.txt`, `${columns} ${count} ${rows}`).catch(() => undefined)
    return { dir, columns, count, rows }
  } catch {
    talk.canDraw = false
    return null
  }
}

async function showLine($: EngineInterface): Promise<void> {
  const lines = talk.config.idleMessages
  let i = talk.config.order === 'sequence' ? (talk.index + 1) % lines.length : Math.floor(Math.random() * lines.length)
  if (talk.config.order === 'random' && lines.length > 1 && i === talk.index) i = (i + 1) % lines.length
  const request = ++talk.request
  const text = lines[i] ?? ''
  talk.seconds = 0
  const drawn = await draw($, text)
  if (request !== talk.request) return // a newer line was asked for meanwhile
  talk.index = i
  talk.text = text
  talk.drawn = drawn
  talk.shown = talk.config.typewriter ? 0 : [...text].length
  talk.seconds = 0
  $.ui.invalidate('ui.render')
}

function nextLine($: EngineInterface): void {
  showLine($).catch(() => undefined)
}

function saySource(drawn: Drawn) {
  return { file: `${drawn.dir}/${Math.min(talk.shown, drawn.count)}.png`, format: 'png' as const }
}

async function talkTick($: EngineInterface): Promise<void> {
  if (buddy.current !== 'idle') return
  talk.seconds += 1
  if (talk.seconds < talk.config.intervalSeconds) return
  await loadTalk($)
  nextLine($)
}

function source(root: string) {
  const frame = String(buddy.frame).padStart(3, '0')

  return { file: `${root}/assets/${buddy.current}/${frame}.png`, format: 'png' as const }
}

function walkSource(root: string) {
  const frame = String(buddy.walkFrame).padStart(3, '0')

  return { file: `${root}/assets/walk/${frame}.png`, format: 'png' as const }
}

async function setMood($: EngineInterface, next: Mood): Promise<void> {
  buddy.later?.cancel()
  buddy.later = null
  if (next !== buddy.current) {
    buddy.current = next
    buddy.frame = 0
    await update($, mood, () => next)
  }
  if (next === 'success') {
    buddy.later = $.clock.after(SUCCESS_MS, () => void setMood($, 'idle'))
  } else if (next === 'idle') {
    buddy.later = $.clock.after(SLEEP_MS, () => void setMood($, 'sleep'))
    nextLine($)
  }
}

// The animation never holds Claude up: moods are set without waiting, and a failure is dropped.
function mark($: EngineInterface, next: Mood): void {
  setMood($, next).catch(() => undefined)
}

// While Claude works, a mood is acted out for at least HOLD_MS and as long as a tool runs;
// then the dog walk takes over until the next mood.
function act($: EngineInterface, next: Mood): void {
  mark($, next)
  buddy.acting = true
  buddy.isHeld = true
  buddy.hold?.cancel()
  buddy.hold = $.clock.after(HOLD_MS, () => {
    buddy.isHeld = false
    settle($)
  })
  $.ui.invalidate('ui.render')
}

function settle($: EngineInterface): void {
  if (!buddy.acting || buddy.isHeld || buddy.running > 0) return
  buddy.acting = false
  $.ui.invalidate('ui.render')
}

function stopActing(): void {
  buddy.hold?.cancel()
  buddy.hold = null
  buddy.acting = false
  buddy.isHeld = false
  buddy.running = 0
}

function tick($: EngineInterface): void {
  const { meta, site } = buddy
  if (meta === null || site === null) return
  if (buddy.walking) {
    // Each frame is drawn a fraction of a column further right inside the image; when the
    // fractions add up to a column, the frame starts over at the left of the image and the
    // image itself moves one column, in one redraw, so nothing jumps back.
    buddy.walkFrame = (buddy.walkFrame + 1) % meta.walk.frames
    if (buddy.walkFrame % (meta.walk.subSteps ?? 1) === 0) {
      buddy.walkColumn = buddy.walkColumn >= buddy.walkSpan ? 0 : buddy.walkColumn + 1
      $.ui.invalidate('ui.render')
    } else {
      void $.ui.blit({ requestId: site, key: WALK_KEY, source: walkSource($.plugin.root) })
    }
    return
  }
  buddy.frame = (buddy.frame + 1) % meta[buddy.current].frames
  if (buddy.current === 'idle' && talk.shown < [...talk.text].length && buddy.frame % 2 === 0) {
    talk.shown += 1 // typed out, a character every other frame
    if (talk.drawn === null) $.ui.invalidate('ui.render')
    else void $.ui.blit({ requestId: site, key: SAY_KEY, source: saySource(talk.drawn) }) // same size: swapped in place
  }
  void $.ui.blit({ requestId: site, key: KEY, source: source($.plugin.root) })
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    try {
      buddy.meta = JSON.parse(await $.fs.read(`${$.plugin.root}/assets/frames.json`)) as Meta
      buddy.ticker?.cancel()
      buddy.ticker = $.clock.every(buddy.meta.idle.ms, () => tick($))
      await loadTalk($)
      talk.timer?.cancel()
      talk.timer = $.clock.every(1000, () => void talkTick($).catch(() => undefined))
      // Start (or reload) at idle: the stored mood outlives a reload, the timers that would
      // have moved it on do not, so set both rather than trust what is left.
      stopActing()
      buddy.current = 'idle'
      buddy.frame = 0
      await update($, mood, () => 'idle')
      await setMood($, 'idle')
    } catch {
      buddy.meta = null // without its frames the band stays empty
    }

    return next(e)
  })

  on('prompt.submit', ($, e, next) => {
    try {
      stopActing()
      buddy.walkColumn = 0 // each turn's walk starts at the left
      buddy.walkFrame = 0
      act($, 'thinking')
    } catch {
      // never holds the prompt up
    }

    return next(e)
  }).catch(($, e, next) => next(e))

  on('tool.call', async ($, e, next) => {
    buddy.running += 1
    try {
      act($, TOOL_MOODS[e.tool] ?? 'tools')
    } catch {
      // the animation never stands between Claude and its tools
    }
    let ran
    try {
      ran = await next(e)
    } finally {
      buddy.running = Math.max(0, buddy.running - 1)
    }
    try {
      if (ran.deny === undefined && ran.isError === true) act($, 'bug')
      else settle($)
    } catch {
      // as above: the result goes back untouched
    }

    return ran
  }).catch(($, e, next) => next(e))

  on('turn.complete', ($, e, next) => {
    if (e.agentId === undefined) {
      stopActing()
      mark($, e.isAborted ? 'idle' : e.reason === 'answer' ? 'success' : 'bug')
    }

    return next(e)
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    if (e.surface !== 'terminal' || e.props.hasSurvey || buddy.meta === null) return next(e)
    buddy.site = e.requestId
    await read($, mood) // redraws when the mood changes
    const shown = buddy.current // what the frames are drawn from, so size and picture agree
    const { Box, Image, Text } = $.ui.resolve(e)

    // While Claude works and no mood is being acted out, it walks its dog from left to right.
    if (e.props.isWorking && !buddy.acting) {
      const columns = buddy.meta.walk.columns
      buddy.walking = true
      buddy.walkSpan = Math.max(0, e.props.bodyColumns - columns)
      const column = Math.min(buddy.walkColumn, buddy.walkSpan)

      return (
        <Box flexDirection="row" paddingLeft={column}>
          <Image key={WALK_KEY} source={walkSource($.plugin.root)} columns={columns} rows={ROWS} alt=" " />
        </Box>
      )
    }
    buddy.walking = false
    const image = (
      <Image key={KEY} source={source($.plugin.root)} columns={buddy.meta[shown].columns} rows={ROWS} alt=" " />
    )
    const chars = [...talk.text]
    if (shown !== 'idle' || chars.length === 0) return <Box flexDirection="row">{image}</Box>
    const isTyping = talk.shown < chars.length
    if (talk.drawn !== null) {
      // drawn in the system font; a terminal without images shows the words as its alt
      return (
        <Box flexDirection="row">
          {image}
          <Box flexDirection="column" justifyContent="flex-end" height={ROWS} paddingLeft={2}>
            <Image key={SAY_KEY} source={saySource(talk.drawn)} columns={talk.drawn.columns} rows={talk.drawn.rows} alt={talk.text} />
          </Box>
        </Box>
      )
    }

    return (
      <Box flexDirection="row">
        {image}
        <Box flexDirection="column" justifyContent="flex-end" height={ROWS}>
          <Text color={talk.config.textColor}>
            {'  ' + chars.slice(0, talk.shown).join('') + (isTyping ? '▌' : '')}
          </Text>
        </Box>
      </Box>
    )
  })
}
