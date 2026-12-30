export type Origin = 'legacy' | 'new';
export type Priority = 'P1' | 'P2' | 'P3' | 'P4' | 'P5' | 'P6';

export interface SourceRef {
  citation: string;
  badge?: string;
  verified?: boolean;
  url?: string;
}

export interface MediaRef {
  src: string;
  alt: string;
  sourceName?: string;
  license?: string;
  attributionUrl?: string;
  preserveUncropped?: boolean;
  caption?: string;
}

export interface BriefingTable {
  headers?: string[];
  rows?: string[][];
}

export interface BriefingChecklist {
  indications?: string[];
  contraindications?: string[];
  landmarks?: string[];
  steps?: string[];
  complications?: string[];
  postOpOrders?: string[];
}

export interface BriefingCard {
  id: string;
  title: string;
  body?: string;
  table?: BriefingTable;
  checklist?: BriefingChecklist;
  qualifiers?: string | string[];
  seniorTrap?: string;
  svgId?: string;
  sources?: SourceRef[];
  media?: MediaRef[];
}

export interface CaseChoice {
  label: string;
  nextNode?: string;
  feedback?: string;
  hint?: string;
  delta?: {
    stability?: number;
    trust?: number;
    clockMin?: number;
  };
  optimal?: boolean;
  fatal?: boolean;
}

export interface CaseNode {
  vitals?: string;
  prompt: string;
  image?: MediaRef;
  labs?: Record<string, string>;
  meters?: {
    stability?: number;
    trust?: number;
    clockMin?: number;
  };
  choices?: CaseChoice[];
  isEnd?: boolean;
  ending?: boolean;
  outcome?: string;
  outcomeType?: 'win' | 'partial' | 'fail' | string;
  teachingPoint?: string;
  summary?: string;
  debrief?: string;
}

export interface CaseDef {
  id: string;
  title: string;
  startNode: string;
  nodes: Record<string, CaseNode>;
  sources?: SourceRef[];
  moduleId?: string;
  origin?: Origin;
}

export interface BaseDrill {
  id: string;
  type: DrillType;
  testOnly?: boolean;
  deprecated?: boolean;
  sources?: SourceRef[];
  moduleId?: string;
  origin?: Origin;
  abbreviations?: string[];
}

export type DrillType =
  | 'mcq'
  | 'flashcard'
  | 'sequence'
  | 'loadout'
  | 'spotter'
  | 'viva'
  | 'lab_interp'
  | 'video_checkpoint';

export interface McqDrill extends BaseDrill {
  type: 'mcq';
  prompt: string;
  options: string[];
  answerIndex: number;
  rationale?: string;
  media?: MediaRef;
}

export interface FlashcardDrill extends BaseDrill {
  type: 'flashcard';
  front: string;
  back: string;
  media?: MediaRef;
}

export interface SequenceDrill extends BaseDrill {
  type: 'sequence';
  prompt: string;
  orderedItems: string[];
  rationale?: string;
}

export interface LoadoutSlot {
  key: string;
  label: string;
  options: string[];
}

export interface LoadoutDrill extends BaseDrill {
  type: 'loadout';
  scenario: string;
  slots: LoadoutSlot[];
  answerMap: Record<string, string>;
  rationale?: string;
}

export interface SpotterAnnotation {
  label: string;
  detail: string;
  xPct?: number;
  yPct?: number;
}

export interface SpotterDrill extends BaseDrill {
  type: 'spotter';
  category: 'Radiology' | 'CT' | 'USG' | 'ECG' | 'Derm' | 'Instruments' | 'Diagrams' | 'Clinical Photo' | 'Ophthalmology';
  prompt: string;
  media: MediaRef;
  options: string[];
  answerIndex: number;
  findingTitle: string;
  rationale: string;
  annotations?: SpotterAnnotation[];
  hotspot?: {
    xPct: number;
    yPct: number;
    radiusPct: number;
    hint: string;
  };
}

export interface VivaStage {
  label: string;
  prompt: string;
  modelAnswer: string;
  keyPoints: string[];
}

export interface VivaDrill extends BaseDrill {
  type: 'viva';
  title: string;
  specialty: string;
  openingStem: string;
  stages: VivaStage[];
  examinerTrap?: string;
}

export interface LabField {
  key: string;
  label: string;
  options: string[];
  correct: string;
}

export interface LabInterpDrill extends BaseDrill {
  type: 'lab_interp';
  title: string;
  vignette: string;
  values: { label: string; value: string; flag?: 'high' | 'low' | 'normal' | 'critical' }[];
  fields: LabField[];
  rationale: string;
  media?: MediaRef;
}

export interface VideoCheckpointDrill extends BaseDrill {
  type: 'video_checkpoint';
  title: string;
  videoId?: string;
  pauseLabel: string;
  prompt: string;
  options: string[];
  answerIndex: number;
  rationale: string;
  frameMedia?: MediaRef;
}

export type DrillItem =
  | McqDrill
  | FlashcardDrill
  | SequenceDrill
  | LoadoutDrill
  | SpotterDrill
  | VivaDrill
  | LabInterpDrill
  | VideoCheckpointDrill;

export interface PhraseEntry {
  intent: string;
  en: string;
  hi?: string;
  lang?: string;
  native?: string;
  romanized?: string;
  cue?: string;
  region?: string;
}

export interface ModuleDef {
  id: string;
  title: string;
  subject?: string;
  wing?: string;
  priority: Priority;
  origin: Origin;
  regionTags?: string[];
  estMinutes?: number;
  briefing: BriefingCard[];
  cases: CaseDef[];
  drills: DrillItem[];
  testPoolIds?: string[];
  phrases?: PhraseEntry[];
  cheatCard?: string[];
  abbreviations?: string[];
  packId?: string;
  packTitle?: string;
  svgLibrary?: Record<string, string>;
}

export interface ContentPack {
  schemaVersion: string;
  packId: string;
  packVersion: string;
  title: string;
  priority: Priority;
  origin: Origin;
  svgLibrary?: Record<string, string>;
  modules: ModuleDef[];
}

export interface RegistryEntry {
  packId: string;
  title: string;
  priority: Priority;
  path: string;
  origin: Origin;
  expectedModules?: number;
  summary?: string;
}

export interface VideoChapter {
  time: string;
  title: string;
  note: string;
}

export interface StoryboardFrame {
  step: number;
  title: string;
  caption: string;
  image?: string;
  tip?: string;
}

export interface VideoEntry {
  id: string;
  title: string;
  category: 'Bedside Skills' | 'Trauma & ER' | 'Laparoscopic & OT' | 'Ultrasound' | 'Exam & OSCE';
  wing: string;
  sourceName: string;
  licenseNote: string;
  accessType: 'external-hub' | 'youtube' | 'mp4' | 'storyboard';
  url?: string;
  youtubeId?: string;
  mp4Url?: string;
  durationLabel: string;
  moduleIds: string[];
  searchQuery?: string;
  chapters: VideoChapter[];
  storyboard: StoryboardFrame[];
  checkpoint?: {
    prompt: string;
    options: string[];
    answerIndex: number;
    rationale: string;
  };
  custom?: boolean;
}

export interface AbbreviationEntry {
  term: string;
  full: string;
  category: string;
  note?: string;
}

export interface ItemProgress {
  read?: boolean;
  readAt?: string;
  completed?: boolean;
  bestStability?: number;
  bestTrust?: number;
  attempts?: number;
  correctStreak?: number;
  redTagged?: boolean;
  nextReviewAt?: string | null;
  mastered?: boolean;
  lastAttemptAt?: string;
  cleared?: boolean;
  bestPct?: number;
  bestScore?: number;
}

export interface DailyLogEntry {
  actions: number;
  modulesTouched: string[];
  modulesCleared: string[];
  xpEarned?: number;
}

export interface ShiftRecord {
  id: string;
  date: string;
  mode: string;
  score: number;
  maxScore: number;
  grade: string;
  xpEarned: number;
  itemsCount: number;
  maxCombo: number;
}

export interface UserSettings {
  priorityFilter: string;
  prepPriorityFilter: string;
  region: string;
  timerEnabled: boolean;
  soundEnabled: boolean;
  hapticsEnabled: boolean;
  dailyTargetEnabled: boolean;
  dailyTargetModules: number;
  geminiModel: string;
  theme: 'dark' | 'light';
  originFilter: 'all' | 'legacy' | 'new';
}

export interface Day1Skill {
  id: string;
  order: number;
  tier: string;
  category: 'Tubes & Lines' | 'Sampling & Labs' | 'Wounds & OT' | 'Ward Safety & Law';
  title: string;
  subtitle: string;
  gaugePill: string;
  bmwBin: string;
  bmwNote: string;
  linkedModuleId: string;
  targets: { observed: number; supervised: number; independent: number };
  videoIds: string[];
  media: MediaRef[];
  beforeYouTouch: string[];
  tray: string[];
  steps: string[];
  indianWardPitfalls: string[];
}

export interface Day1AdvancedLink {
  title: string;
  moduleId: string;
  videoId: string;
  tag: string;
}

export interface Day1SkillLog {
  observed: number;
  supervised: number;
  independent: number;
  trayChecked: string[];
  lastPracticedAt?: string;
}

export interface GameState {
  saveSchemaVersion: string;
  lastBackupAt: string | null;
  firstActivityAt: string | null;
  lastActivityAt: string | null;
  installedPacks: Record<string, string>;
  progress: Record<string, ItemProgress>;
  streak: { days: number; lastActiveDate: string | null };
  dailyLog: Record<string, DailyLogEntry>;
  parkingLot: { id: string; text: string; createdAt: string; moduleId?: string }[];
  settings: UserSettings;
  xp: number;
  shiftHistory: ShiftRecord[];
  badges: string[];
  customVideos: VideoEntry[];
  day1Log?: Record<string, Day1SkillLog>;
  importedFromLegacyAt?: string | null;
}

export type NavTab =
  | 'dashboard'
  | 'day1'
  | 'shift'
  | 'syllabus'
  | 'spotters'
  | 'videos'
  | 'viva'
  | 'redtag'
  | 'settings';
