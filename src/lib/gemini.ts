import { getApiKey } from './storage';

export interface VivaGradeResult {
  score: number;
  maxScore: number;
  verdict: string;
  hitPoints: string[];
  missedPoints: string[];
  followUpTrap: string;
}

/**
 * Calls Google Gemini directly from the browser using the user's strictly local
 * `jr1_local_api_key`. Never sends data to any third-party backend or commits keys.
 */
export async function gradeVivaWithGemini(params: {
  stationTitle: string;
  stem: string;
  rubricPoints: string[];
  userAnswer: string;
  model?: string;
}): Promise<VivaGradeResult> {
  const apiKey = getApiKey();
  if (!apiKey) {
    throw new Error('Add your optional Gemini API key in Settings first.');
  }
  const model = params.model || 'gemini-2.0-flash';
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(apiKey)}`;

  const prompt = `You are a sharp, fair Indian General Surgery Senior Resident / MS Viva Examiner.
Grade the trainee's oral answer strictly against the rubric points below. Respond ONLY with valid JSON (no markdown fences):
{
  "score": <integer 0-10>,
  "maxScore": 10,
  "verdict": "<1 short encouraging/direct sentence>",
  "hitPoints": ["<point accurately covered>"],
  "missedPoints": ["<crucial rubric point missed or wrong>"],
  "followUpTrap": "<1 classic follow-up viva trap question>"
}

Station: ${params.stationTitle}
Case Stem: ${params.stem}
Expected Rubric Points:
${params.rubricPoints.map((p, i) => `${i + 1}. ${p}`).join('\n')}

Trainee's Answer:
${params.userAnswer}`;

  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      contents: [{ parts: [{ text: prompt }] }],
      generationConfig: { temperature: 0.3, responseMimeType: 'application/json' },
    }),
  });

  if (!res.ok) {
    const errText = await res.text().catch(() => '');
    throw new Error(`Gemini API ${res.status}: ${errText.slice(0, 140) || 'check API key / model'}`);
  }

  const data = (await res.json()) as {
    candidates?: { content?: { parts?: { text?: string }[] } }[];
  };
  const raw = data.candidates?.[0]?.content?.parts?.[0]?.text || '';
  const cleaned = raw.replace(/^```json\s*/i, '').replace(/```\s*$/, '').trim();
  const parsed = JSON.parse(cleaned) as Partial<VivaGradeResult>;
  return {
    score: Math.max(0, Math.min(10, Math.round(Number(parsed.score ?? 0)))),
    maxScore: 10,
    verdict: String(parsed.verdict || 'Reviewed by AI Examiner.'),
    hitPoints: Array.isArray(parsed.hitPoints) ? parsed.hitPoints.map(String) : [],
    missedPoints: Array.isArray(parsed.missedPoints) ? parsed.missedPoints.map(String) : [],
    followUpTrap: String(parsed.followUpTrap || ''),
  };
}
