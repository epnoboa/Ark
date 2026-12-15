// Vasos de agua: cuenta los vasos del día, meta de 8, vuelve a 0 a medianoche.
const GOAL = 8;
const P = (light, dark) => ({ light, dark });
const GROUND = P("#FFFFFF", "#16191F"), INK = P("#16202E", "#EEF3FA"), SOFT = P("#16202EB3", "#EEF3FAB3");
const ACCENT = P("#1763D1", "#5AA2FF"), ON_ACCENT = P("#FFFFFF", "#0B1A33"), WAVE = P("#1763D114", "#5AA2FF1A");
const FAINT = { color: INK, opacity: 0.15 };

const dayKey = (ms, tz) => new Intl.DateTimeFormat("en-CA", { timeZone: tz }).format(new Date(ms));
const hourOf = (ms, tz) => Number(new Intl.DateTimeFormat("en-US", { timeZone: tz, hour: "numeric", hourCycle: "h23" }).format(new Date(ms)));
const today = ctx => ctx.state.log[dayKey(ctx.now, ctx.timeZone)] ?? 0;
const due = ctx => Math.max(0, Math.min(GOAL, Math.floor(((hourOf(ctx.now, ctx.timeZone) - 8) / 14) * GOAL) + 1));
function verdict(ctx, n) {
  if (n >= GOAL) return "Meta cumplida";
  if (n === 0) return "Primer vaso";
  return n >= due(ctx) ? "Vas al día" : "Vas " + (due(ctx) - n) + " atrás";
}
function nextBy(ctx, n) {
  if (n >= GOAL) return "Hasta mañana";
  const d = new Date(ctx.now); d.setHours(8 + Math.ceil(((n + 1) * 14) / GOAL), 0, 0, 0);
  if (d.getTime() <= ctx.now) return "Toma uno ahora";
  return "Otro: " + new Intl.DateTimeFormat(ctx.locale, ctx.units.hours === 12 ? { hour: "numeric", hour12: true } : { hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(d);
}

const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const system = ({ ground = { light: "#FFFFFF", dark: "#1F1F1F" }, well = { light: "#F4F4F4", dark: "#2C2C2C" }, ink = { light: "#1A1A1A", dark: "#EFEFEF" }, gray = { light: "#1A1A1AB3", dark: "#EFEFEFB3" }, accent = ink, muted = { light: "#1A1A1A9E", dark: "#EFEFEF8C" } } = {}) => {
  const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: ink, lineLimit: 1, ...o });
  return { t, second: (s, font = 15, o = {}) => t(s, font, "regular", { color: gray, ...o }),
    hero: (label, value, font = 34, o = {}) => VStack({ align: "leading", spacing: 2 }, t(label, 15, "regular", { color: gray }), t(value, font, "bold", { contentTransition: "numericText", accentable: true, ...o })),
    pair: (title, line, font = 15, o = {}) => VStack({ align: "leading", spacing: font > 13 ? 6 : 4, maxWidth: "infinity", frameAlign: "leading" }, t(title, font, "semibold", o), line ? t(line, font, "regular", { color: gray, ...o }) : null),
    root: { containerBackground: { linear: [ground, ground] }, tint: accent, color: ink, lineGap: 3, padding: 4, ...FULL } };
};

const { t, second, hero, pair, root } = system({ ground: GROUND, ink: INK, gray: SOFT, accent: ACCENT });
const LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const value = (label, n) => hero(label, n ? n + " de " + GOAL : GOAL + " al día", 34, { minScale: 0.8, ...LEFT });
const add = word => Button({ action: "add" }, HStack({ spacing: 6, maxWidth: "infinity", height: 40, background: ACCENT, clip: "capsule" },
  Icon("plus", { ...(word ? {} : { label: "Sumar un vaso" }), font: 17, weight: "semibold", color: ON_ACCENT }), word ? t("Vaso", 15, "semibold", { color: ON_ACCENT, padding: { trailing: 4 } }) : null));
const undo = n => Button({ action: "undo", hidden: n === 0 }, Icon("arrow-bend-up-left", { label: "Deshacer", font: 17, weight: "semibold", color: INK, width: 40, height: 40, border: { color: { color: INK, opacity: 0.3 }, width: 1 }, clip: "circle" }));
const buttons = (n, word, o) => HStack({ spacing: 8, margin: { horizontal: -4, bottom: -4 }, ...o }, word ? [undo(n), add(word)] : [add(), undo(n)]);
// El nivel del agua: bajo sin vasos, arriba con 8.
const wave = (y, a) => Path({ d: [["M", 0, y], ["C", 0.2, y - a, 0.3, y - a, 0.5, y], ["C", 0.7, y + a, 0.8, y + a, 1, y], ["L", 1, 1], ["L", 0, 1], ["Z"]], fill: WAVE, ...FULL });
const level = (ctx, n) => { const a = 12 / ctx.height, low = 1 - a * (ctx.height > 200 ? 6.6 : 2.4), y = low - (low - a) * Math.min(n, GOAL) / GOAL; return [wave(y - a / 2, -a), wave(y + a / 2, a)]; };

// La semana: una barra por día, tan llena como el día.
function week(ctx, n, h) {
  const days = ["Domingo", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"], dow = new Date(ctx.now).getDay();
  return HStack({ spacing: 0 }, days.map((day, i) => {
    const got = i === dow ? n : i < dow ? (ctx.state.log[dayKey(ctx.now - (dow - i) * 86400000, ctx.timeZone)] ?? 0) : 0;
    return [i ? Spacer({ minLength: 0 }) : null, VStack({ spacing: 6, width: 30 },
      ZStack({ align: "bottom", width: 18, height: h, clip: "capsule" }, Rectangle({ fill: FAINT }), Rectangle({ fill: ACCENT, height: h * Math.min(got, GOAL) / GOAL })),
      t(day[0], 13, i === dow ? "semibold" : "regular", { label: day + ", " + got + " de " + GOAL, color: i === dow ? INK : SOFT }))];
  }));
}

// El plan del día: 8 vasos de 8 a 22 h.
function plan(ctx, n, rows) {
  const marks = Array.from({ length: GOAL }, (_, i) => {
    const at = 8 + 2 * i, label = ctx.units.hours === 12 ? String(((at + 11) % 12) + 1) : String(at);
    return VStack({ spacing: 4, maxWidth: "infinity" }, Capsule({ height: rows ? 16 : 10, maxWidth: "infinity", fill: i < n ? ACCENT : FAINT, accentable: i < n }), second(label, 13));
  });
  return rows ? VStack({ spacing: 8 }, HStack({ spacing: 8 }, marks.slice(0, 4)), HStack({ spacing: 8 }, marks.slice(4))) : HStack({ spacing: 8 }, marks);
}

widget = {
  layout: 2,
  initialState: { log: {} }, refreshMinutes: 360,
  timeline(ctx) { const d = new Date(ctx.now); return Array.from({ length: 24 }, (_, i) => new Date(d.getFullYear(), d.getMonth(), d.getDate(), d.getHours() + i + 1)).filter(at => at.getHours() === 0 || at.getHours() >= 8).map(at => ({ at: at.getTime() + 1000, state: {} })); },
  actions: {
    add(ctx) { ctx.state.log[dayKey(ctx.now, ctx.timeZone)] = Math.min(99, today(ctx) + 1); },
    undo(ctx) { if (today(ctx) > 0) ctx.state.log[dayKey(ctx.now, ctx.timeZone)] = today(ctx) - 1; },
  },
  lockScreen: {
    circular: ctx => Gauge({ value: Math.min(today(ctx), GOAL), max: GOAL, valueLabel: String(today(ctx)), label: "Vasos", style: "circularCapacity" }),
    rectangular: ctx => VStack({ align: "leading", spacing: 3, maxWidth: "infinity", frameAlign: "leading" },
      HStack({ spacing: 4 }, Icon("drop", { font: 14, style: "fill" }), Text("Agua", { font: 15, weight: "semibold" })),
      Text(today(ctx) + " de " + GOAL + " vasos", { font: 15, lineLimit: 1 }),
      Progress({ value: Math.min(today(ctx), GOAL), total: GOAL })),
    inline: ctx => Text(today(ctx) + " de " + GOAL + " vasos de agua"),
  },
  control: ctx => ({ title: "Sumar vaso", value: today(ctx) + " de " + GOAL, icon: "drop", action: "add" }),
  render(ctx) {
    const n = today(ctx), f = ctx.family, big = f === "extraLarge", gap = Spacer({ minLength: 8 });
    const days = Object.values(ctx.state.log).filter(v => v >= GOAL).length;
    const words = pair(verdict(ctx, n), nextBy(ctx, n)), count = value(n ? "Vasos de agua hoy" : "Vasos de agua", n), head = s => t(s, 17, "semibold", { ...LEFT, padding: { bottom: 12 } });
    const foot = HStack({ spacing: 16, align: "bottom" }, words, buttons(n, true, { width: 156, margin: { trailing: -4, bottom: -4 } }));
    const past = Object.keys(ctx.state.log).some(day => day < dayKey(ctx.now, ctx.timeZone) && ctx.state.log[day] > 0);
    const body = f === "small" ? [value(n ? "Vasos hoy" : "Vasos de agua", n), gap, buttons(n)] : f === "medium" ? [count, gap, foot] : [count, gap,
      big ? head("Plan de hoy") : null, plan(ctx, n, big || !past), gap,
      past ? [big ? head("Esta semana") : null, week(ctx, n, big ? 72 : 48), gap] : null,
      big ? [HStack({ spacing: 8 }, t(ctx.units.system === "us" ? "64 oz al día" : "2 L al día", 15, "semibold", LEFT),
        second("Días llenos: " + days)), gap] : null, foot];
    return ZStack({ ...root, fullBleed: true, padding: 0, design: "rounded" }, level(ctx, n), VStack({ align: "leading", spacing: 0, padding: 20, ...FULL }, body));
  },
};
