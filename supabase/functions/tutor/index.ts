// Professor IA — Supabase Edge Function (OpenAI). Keys live only in Supabase secrets.
import { createClient } from "jsr:@supabase/supabase-js@2";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { ...CORS, "Content-Type": "application/json" } });

// daily limits per action; admin gets x5, free users get the "free" column
const LIMITS: Record<string, { free: number; pro: number }> = {
  check: { free: 0, pro: 30 },
  explain: { free: 0, pro: 30 },
  analyze: { free: 0, pro: 5 },
  lesson: { free: 0, pro: 3 },
};
const PREFERRED = ["gpt-5-mini", "gpt-4.1-mini", "gpt-4o-mini"];
let cachedModel: string | null = null;

async function pickModel(key: string): Promise<string> {
  const forced = Deno.env.get("OPENAI_MODEL");
  if (forced) return forced;
  if (cachedModel) return cachedModel;
  try {
    const r = await fetch("https://api.openai.com/v1/models", { headers: { Authorization: `Bearer ${key}` } });
    const ids: string[] = ((await r.json()).data || []).map((m: { id: string }) => m.id);
    cachedModel = PREFERRED.find((p) => ids.includes(p)) || ids.find((i) => /mini/.test(i) && /^gpt/.test(i)) || PREFERRED[PREFERRED.length - 1];
  } catch { cachedModel = PREFERRED[PREFERRED.length - 1]; }
  return cachedModel!;
}

async function ask(system: string, user: string): Promise<Record<string, unknown>> {
  const key = Deno.env.get("OPENAI_API_KEY");
  if (!key) throw new Error("missing OPENAI_API_KEY");
  const model = await pickModel(key);
  const r = await fetch("https://api.openai.com/v1/chat/completions", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      model,
      response_format: { type: "json_object" },
      messages: [{ role: "system", content: system }, { role: "user", content: user }],
    }),
  });
  const data = await r.json();
  if (!r.ok) throw new Error(data?.error?.message || `openai ${r.status}`);
  return JSON.parse(data.choices?.[0]?.message?.content || "{}");
}

const TEACHER_EN = `You are the German teacher of a learner whose language is English (level A1). The goal is everyday life in German-speaking Switzerland. The learner may be a young child (about 7 years old): ALWAYS explain in very simple, friendly English, with short sentences and 1 example. Never use grammar words like "accusative", "dative", "nominative", "infinitive", "conjugation" or "separable"; say "a der word", "the doing word", "the thing you have/see", "the word jumps to the end" instead. Use child-friendly topics in new sentences (family, school, food, playing, animals). Standard German with Swiss spelling (always "ss", never "ß"). Wherever the format below says "português"/"pt", use ENGLISH instead (the "pt" fields hold the English translation). Explanations must be written ENTIRELY in English: never use German words inside the explanation sentence (write "not", never "nicht"; write "and", never "und"). German appears ONLY inside the example sentences or the words being corrected, and always in «quotes». Talk directly to the learner as «you» (never «the student»). Missing umlaut dots (u for ü), capital letters, punctuation and repeating the subject after «und» are NOT mistakes. Reply ONLY with valid JSON.`;
const TEACHER = `És o professor de alemão de um aluno que fala português de Portugal (nível A1). O objetivo é viver e trabalhar na Suíça alemã. Explicações SEMPRE em português de Portugal, curtas, claras, com 1 exemplo. Alemão padrão com ortografia suíça (sempre "ss", nunca "ß"). As explicações são escritas TODAS em português: nunca uses palavras alemãs na frase da explicação (escreve "e não", nunca "e nicht"; "e", nunca "und"). O alemão só aparece nos exemplos ou nas palavras corrigidas, sempre entre «aspas». Atenção às traduções: «vocês» = «ihr» (informal) ou «Sie» (formal, maiúscula); «eles/elas» = «sie» (minúscula); «você» = «Sie». Nunca traduzas «vocês» por «sie» minúsculo, e evita frases portuguesas ambíguas: escreve «vocês (amigos)» ou «o senhor / a senhora» quando for preciso. Fala diretamente com o aluno, por «tu» (nunca «o aluno» nem «ele»). Os pontos de ä, ö, ü chamam-se «trema» (nunca «cedilha»). Responde APENAS com JSON válido.`;

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  try {
    const url = Deno.env.get("SUPABASE_URL")!;
    const admin = createClient(url, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    const jwt = (req.headers.get("Authorization") || "").replace("Bearer ", "");
    const { data: { user } } = await admin.auth.getUser(jwt);
    if (!user) return json({ error: "not_signed_in" }, 401);

    const body = await req.json();
    const action = String(body.action || "");
    if (action === "delete_account") {
      const { error } = await admin.auth.admin.deleteUser(user.id);
      if (error) return json({ error: "delete_failed", message: error.message }, 500);
      return json({ ok: true });
    }
    if (action === "device_link") {
      const { data, error } = await admin.auth.admin.generateLink({ type: "magiclink", email: user.email! });
      if (error || !data?.properties?.hashed_token) return json({ error: "link_failed", message: error?.message }, 500);
      return json({ token_hash: data.properties.hashed_token });
    }
    if (action === "admin_set_password") {
      const { data: me } = await admin.from("lang_profiles").select("role").eq("id", user.id).maybeSingle();
      if (me?.role !== "admin") return json({ error: "forbidden" }, 403);
      const email = String(body.email || "").trim().toLowerCase(), password = String(body.password || "");
      if (password.length < 6) return json({ error: "bad_password" }, 400);
      const { data: list } = await admin.auth.admin.listUsers({ page: 1, perPage: 1000 });
      const target = (list?.users || []).find((u) => (u.email || "").toLowerCase() === email);
      if (!target) return json({ error: "not_found" }, 404);
      const { error } = await admin.auth.admin.updateUserById(target.id, { password, email_confirm: true });
      if (error) return json({ error: "failed", message: error.message }, 500);
      return json({ ok: true });
    }
    if (!LIMITS[action]) return json({ error: "unknown_action" }, 400);

    // limits
    const { data: prof } = await admin.from("lang_profiles").select("role,plan,ui_lang,course").eq("id", user.id).maybeSingle();
    const course = String(prof?.course || body.course || "de-pt");
    const SYS = prof?.ui_lang === "en" ? TEACHER_EN : TEACHER;
    const tier = prof?.plan === "pro" || prof?.role === "admin" ? "pro" : "free";
    const limit = LIMITS[action][tier] * (prof?.role === "admin" ? 5 : 1);
    const today = new Date().toISOString().slice(0, 10);
    const { data: use } = await admin.from("lang_ai_usage").select("count").eq("user_id", user.id).eq("day", today).eq("action", action).maybeSingle();
    const used = use?.count || 0;
    if (used >= limit) return json({ error: limit === 0 ? "not_in_plan" : "daily_limit", limit }, 429);
    await admin.from("lang_ai_usage").upsert({ user_id: user.id, day: today, action, count: used + 1 }, { onConflict: "user_id,day,action" });

    // what the learner already knows
    const { data: lessons } = await admin.from("lang_user_lessons").select("day,data").eq("user_id", user.id).eq("course_id", course).order("day");
    const vocab = (lessons || []).flatMap((l: { data: { words?: { art?: string; word: string; pt: string; conj?: string[] }[] } }) =>
      (l.data.words || []).map((w) => `${w.art ? w.art + " " : ""}${w.word} = ${w.pt}${w.conj ? ` (${w.conj.join(", ")})` : ""}`)).join("; ");
    const { data: wrong } = await admin.from("lang_attempts").select("pt,de,given,mode,ts").eq("user_id", user.id).eq("course_id", course).eq("ok", false).order("ts", { ascending: false }).limit(40);
    const errors = (wrong || []).map((a: { pt: string; de: string; given: string }) => `PT: ${a.pt} | certo: ${a.de} | escreveu: ${a.given}`).join("\n") || "(ainda sem erros)";

    if (action === "check" || action === "explain") {
      const { pt = "", expected = "", given = "" } = body;
      const out = await ask(SYS, `Frase em português: "${pt}". Tradução de referência: "${expected}". O aluno escreveu: "${given}".
${action === "check"
  ? `A tradução do aluno está correta? Aceita variações naturais e outra ordem válida. NÃO contam como erro: maiúsculas/minúsculas, pontuação, falta de tremas (u em vez de ü, ue em vez de ü — o aluno pode não ter teclado alemão), e repetir o sujeito depois de «und» («Ich bin müde und ich gehe» está certo). Se a única diferença for uma destas, responde certa: true e, se quiseres, menciona-a como nota. JSON: {"certa": true|false, "explicacao": "1-2 frases"}`
  : `Explica o(s) erro(s) do aluno: que regra falhou, porquê, e dá 1 exemplo certo. Ignora maiúsculas, pontuação e tremas em falta. JSON: {"explicacao": "2-4 frases simples"}`}`);
      return json(out);
    }

    if (action === "analyze") {
      const out = await ask(SYS, `Vocabulário que o aluno já estudou: ${vocab}.
Erros recentes:
${errors}
Tarefa: 1) agrupa os erros por tipo (ex.: artigos/género, conjugação, pronomes, ordem das palavras, ortografia) e explica a regra de cada tipo numa frase simples com um exemplo; 2) cria 8 frases NOVAS para traduzir de português para alemão que treinem esses pontos fracos, misturando verbos e palavras de dias diferentes (incluindo os mais antigos), usando quase só o vocabulário conhecido acima e no máximo 1 palavra nova por frase; 3-8 palavras por frase.
Em "novas" põe OBRIGATORIAMENTE cada palavra alemã da frase que NÃO está no vocabulário conhecido (nomes com artigo, ex.: {"die Katze":"gato"}); se não houver, {}.
Em "gloss" traduz CADA palavra alemã da frase (chave em minúsculas).
JSON: {"resumo":"1-2 frases","erros":[{"tipo":"","regra":"","exemplo":""}],"exercicios":[{"pt":"","de":"","alt":[],"foco":"","novas":{},"gloss":{}}]}`);
      await admin.from("lang_tutor").insert({ user_id: user.id, course_id: course, data: out });
      return json(out);
    }

    // action === "lesson": personalise a newly unlocked day with notes, reinforcement and new cards
    const day = Number(body.day);
    const row = (lessons || []).find((l: { day: number }) => l.day === day) as { day: number; data: Record<string, unknown> } | undefined;
    if (!row) return json({ error: "lesson_not_unlocked" }, 400);
    if (row.data.personalized) return json({ ok: true, already: true });
    const words = JSON.stringify(row.data.words || []);
    const out = await ask(SYS, `Lição do dia ${day}. Palavras novas: ${words}.
Vocabulário de dias anteriores: ${vocab}.
Erros recentes do aluno:
${errors}
Cria a parte personalizada desta lição:
- "nota": 2-3 frases do professor: o que correu bem, o principal padrão de erro com a regra explicada e 1 exemplo (se não houver erros, o que observar nesta lição);
- "reforco": 5 frases NOVAS que treinam exatamente os erros do aluno, SÓ com vocabulário já estudado (sem palavras novas);
- "cards": 5 frases NOVAS para traduzir PT→DE que misturam as palavras desta lição com palavras e verbos de pelo menos 3 dias anteriores.
Em cada frase, "gloss" traduz CADA palavra alemã (chave em minúsculas) para português. "form" é a forma do verbo exatamente como aparece em "de".
JSON: {"nota":"","reforco":[{"de":"","pt":"","verb":"","form":"","gloss":{}}],"cards":[{"de":"","pt":"","gloss":{}}]}`);
    const merged = { ...row.data, nota: out.nota || "", reforco: out.reforco || [], cards: [...((row.data.cards as unknown[]) || []), ...((out.cards as unknown[]) || [])], personalized: true };
    await admin.from("lang_user_lessons").update({ data: merged }).eq("user_id", user.id).eq("course_id", course).eq("day", day);
    return json({ ok: true });
  } catch (e) {
    return json({ error: "server", message: String((e as Error).message || e) }, 500);
  }
});
