export type Mood =
  | 'idle' | 'thinking' | 'coding' | 'terminal' | 'search' | 'browse'
  | 'agents' | 'tools' | 'bug' | 'success' | 'sleep'

declare module 'claude-code' {
  interface PluginState {
    'pixel-buddy': { mood: Mood }
  }
}
