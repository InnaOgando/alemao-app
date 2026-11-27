// Create an account with email + password, already confirmed (no email needed).
import { createClient } from "jsr:@supabase/supabase-js@2";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { ...CORS, "Content-Type": "application/json" } });

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  try {
    const { email, password } = await req.json();
    const e = String(email || "").trim().toLowerCase();
    const p = String(password || "");
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e) || e.length > 200) return json({ error: "bad_email" }, 400);
    if (p.length < 6 || p.length > 200) return json({ error: "bad_password" }, 400);
    const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    const { error } = await admin.auth.admin.createUser({ email: e, password: p, email_confirm: true });
    if (error) {
      const exists = /already|registered|exists/i.test(error.message);
      return json({ error: exists ? "exists" : "failed" }, exists ? 409 : 400);
    }
    return json({ ok: true });
  } catch (_e) {
    return json({ error: "failed" }, 500);
  }
});
