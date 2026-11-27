package com.wolfgames.app.games

import android.content.Context
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.platform.LocalContext
import com.wolfgames.app.i18n.LocalStrings
import com.wolfgames.app.i18n.Strings
import com.wolfgames.app.ui.Ctx
import com.wolfgames.app.ui.LocalVibe
import com.wolfgames.app.ui.SetupPanel
import com.wolfgames.app.ui.Stepper
import com.wolfgames.app.ui.Vibe
import com.wolfgames.app.ui.text
import kotlin.math.abs
import kotlin.math.max
import kotlin.math.min
import kotlin.math.sin
import kotlin.random.Random

// ===================== 🧱 늑대 젠가 ===================== (웹 games-v20.js 와 같은 방식)
// 12층 × 3칸. 블록을 빼면 맨 위로. 위험도 = 기본 + 뺀 수 + 가장자리 + 아래쪽. 한 층에 가장자리 하나만 남거나 비면 무조건 무너짐

private const val JG_LAYERS = 12

private fun jgRisk(layers: List<IntArray>, li: Int, k: Int, pulls: Int): Float {
    val l = layers[li].copyOf(); l[k] = 0; val n = l.sum()
    if (n == 0 || (n == 1 && l[1] == 0)) return 1f
    val r = 0.02f + 0.012f * pulls + (if (k != 1) 0.05f else 0f) + (if (n == 1) 0.06f else 0f) + (if (li < 3) 0.03f else 0f)
    return min(0.7f, r)
}

private fun jgCanPull(layers: List<IntArray>, li: Int): Boolean {
    val topFull = layers[layers.size - 1].all { it != 0 }
    val maxLi = layers.size - (if (topFull) 2 else 3)
    return li <= maxLi
}

private class JgRect(val x: Float, val y: Float, val w: Float, val h: Float)

private class JgGeo(val bh: Float, val bw: Float, val baseY: Float, val cx: Float) {
    fun rect(li: Int, k: Int) = JgRect(cx + (k - 1.5f) * bw, baseY - (li + 1) * bh, bw, bh)
}

private class JgAct(
    val li: Int, val k: Int, val t: Float, val fall: Boolean, val amp: Float,
    val after: List<IntArray>, val afterLayer: IntArray, val toLi: Int, val toK: Int,
)

private class JgDebris(val x: Float, val y: Float, val vx: Float, val vy: Float, val rot: Float, val vr: Float, val li: Int, val k: Int)

private class JgWolf(val x: Float, val y: Float, val vx: Float, val vy: Float)

private class JengaGame(val players: Int, val vibe: Vibe) {
    var layers: List<IntArray> = emptyList(); var cur = 0; var pulls = 0; var act: JgAct? = null; var fallT = 0f; var fallLi = 0
    val debris = ArrayList<JgDebris>(); var wolf: JgWolf? = null; var loser = 0

    init { reset() }

    fun reset() {
        layers = List(JG_LAYERS) { intArrayOf(1, 1, 1) }; cur = 0; pulls = 0; act = null; fallT = 0f; debris.clear(); wolf = null
    }

    fun geo(w: Float, h: Float): JgGeo {
        val n = layers.size + 1; val bh = min(30f, (h * 0.68f) / n); val bw = min(min(w * 0.2f, 86f), bh * 2.9f)
        return JgGeo(bh, bw, h - 76, w / 2)
    }

    private fun Ctx.blockDraw(x: Float, y: Float, w: Float, hh: Float, li: Int, alpha: Float = 1f) {
        globalAlpha = alpha
        val b0 = if (li % 2 != 0) "#E7B77A" else "#F2C98E"; val b1 = if (li % 2 != 0) "#C98B4A" else "#D69B57"
        beginPath(); roundRect(x + 1.5f, y + 1.5f, w - 3, hh - 3, 4f); linearStops(0f, y, 0f, y + hh, listOf(0f to b0, 1f to b1)); fill()
        lineWidth = 1.5f; strokeStyle = "#8D5A2B"; stroke()
        strokeStyle = "rgba(141,90,43,.35)"; lineWidth = 1f
        if (li % 2 != 0) {
            beginPath(); arc(x + w / 2, y + hh / 2, hh * 0.28f, 0f, V20_TAU); stroke()
            beginPath(); arc(x + w / 2, y + hh / 2, hh * 0.14f, 0f, V20_TAU); stroke()
        } else for (f in listOf(0.35f, 0.62f)) {
            beginPath(); moveTo(x + 4, y + hh * f); quadraticCurveTo(x + w / 2, y + hh * (f + 0.12f), x + w - 4, y + hh * f); stroke()
        }
        globalAlpha = 1f
    }

    fun draw(c: Ctx, w: Float, h: Float, t: Float, s: Strings) {
        val g = geo(w, h); val a = act
        c.turnDots(w, players, cur, 30f)
        // 바닥
        c.fillStyle = "#3E3E52"; c.beginPath(); c.roundRect(g.cx - g.bw * 2.2f, g.baseY, g.bw * 4.4f, 14f, 7f); c.fill()
        // 흔들림
        var sway = 0f
        if (a != null && t - a.t > 0.45f && fallT == 0f) { val u = t - a.t - 0.45f; sway = sin(u * 18) * a.amp * max(0f, 1 - u / 1.0f) }
        val fl = if (fallT != 0f) fallLi else 99
        c.save(); c.translate(g.cx, g.baseY); c.rotate(sway); c.translate(-g.cx, -g.baseY)
        for (li in layers.indices) {
            if (li >= fl) continue
            for (k in 0 until 3) {
                if (layers[li][k] == 0) continue
                if (a != null && a.li == li && a.k == k && t - a.t < 0.45f) continue
                val r = g.rect(li, k)
                c.blockDraw(r.x, r.y, r.w, r.h, li)
                if (fallT == 0f && a == null && jgCanPull(layers, li) && sin(t * 3 + li + k) > 0.97f) { c.fillStyle = "rgba(255,255,255,.18)"; c.fillRect(r.x + 2, r.y + 2, r.w - 4, r.h - 4) }
            }
        }
        // 맨 위 늑대
        val topY = g.baseY - layers.size * g.bh; val wob = if (a != null) abs(sway) * 30 else 0f
        if (fallT == 0f) c.yWolf(g.cx, topY - g.bh * 1.25f, g.bh * 1.1f, if (wob > 0.5f) 0.6f else 0f, if (wob > 0.5f) -1 else 1, t)
        c.restore()
        // 빼는 블록 (앞으로 쓱 나오며 사라짐)
        if (a != null && t - a.t < 0.45f) {
            val u = v20EaseOut((t - a.t) / 0.45f); val r = g.rect(a.li, a.k)
            c.save(); c.translate(r.x + r.w / 2 + (a.k - 1) * u * 40, r.y + r.h / 2 + u * 30); c.scale(1 + u * 0.5f, 1 + u * 0.5f)
            c.blockDraw(-r.w / 2, -r.h / 2, r.w, r.h, a.li, 1 - u); c.restore()
        }
        // 위로 올라가는 블록
        if (a != null && !a.fall && t - a.t >= 1.45f && t - a.t < 1.85f) {
            val u = v20Ease((t - a.t - 1.45f) / 0.4f); val r = g.rect(a.li, a.k); val d = g.rect(a.toLi, a.toK)
            c.blockDraw(r.x + (d.x - r.x) * u, r.y + (d.y - r.y) * u - sin(u * V20_PI) * 60, r.w, r.h, a.toLi)
        }
        if (a != null && !a.fall && t - a.t >= 1.85f) { layers = a.after; act = null; cur = (cur + 1) % players; Beep.tone(660f, 0.08f, 3, 0.14f) }
        if (a != null && a.fall && t - a.t >= 1.2f && fallT == 0f) { // 와르르
            fallT = t; fallLi = max(0, a.li); vibe.strong(); Beep.tone(70f, 0.9f, 2, 0.24f)
            for (li in fallLi until layers.size) for (k in 0 until 3) if (layers[li][k] != 0 && !(li == a.li && k == a.k)) {
                val r = g.rect(li, k)
                debris.add(JgDebris(r.x, r.y, (Random.nextFloat() - 0.5f) * 260 + (li - fallLi) * (if (Random.nextFloat() < 0.5f) -12 else 12), -Random.nextFloat() * 160, 0f, (Random.nextFloat() - 0.5f) * 8, li, k))
            }
            wolf = JgWolf(g.cx, topY - g.bh * 1.25f, (Random.nextFloat() - 0.5f) * 200, -260f)
            layers = layers.take(fallLi).mapIndexed { i, l -> if (i == a.li) a.afterLayer else l }
        }
        if (fallT != 0f) {
            val u = t - fallT; val gy = 900f
            for (d in debris) {
                val x = d.x + d.vx * u; val y = min(g.baseY - g.bh, d.y + d.vy * u + 0.5f * gy * u * u)
                c.save(); c.translate(x + g.bw / 2, y + g.bh / 2); c.rotate(d.rot + d.vr * min(u, 0.9f)); c.blockDraw(-g.bw / 2, -g.bh / 2, g.bw, g.bh, d.li); c.restore()
            }
            val wf = wolf
            if (wf != null) {
                c.save(); c.translate(wf.x + wf.vx * u, min(g.baseY - g.bh * 1.2f, wf.y + wf.vy * u + 0.5f * gy * u * u)); c.rotate(u * 6); c.yWolf(0f, 0f, g.bh * 1.1f, 1f, -1, t); c.restore()
            }
            if (u > 0.9f) c.resultCard(w, h, u - 0.9f, "💥 " + s.shotWord, s.ybShotN("${loser + 1}"), "#FF5A6E", h * 0.36f)
            if (u > 2f) c.text(s.playAgain, w / 2, h - 22, 15f, "#9A9AB0", false)
        } else if (a == null) c.text(s.turnN(cur + 1) + " 👆", w / 2, 62f, min(18f, w / 20f), YB_COLS[cur])
    }

    fun down(x: Float, y: Float, t: Float, w: Float, h: Float) {
        if (fallT != 0f) { if (t - fallT > 2f) { reset(); vibe.tap() }; return }
        if (act != null) return
        val g = geo(w, h)
        for (li in layers.size - 1 downTo 0) for (k in 0 until 3) {
            if (layers[li][k] == 0) continue
            val r = g.rect(li, k)
            if (x >= r.x && x <= r.x + r.w && y >= r.y - 3 && y <= r.y + r.h + 3) {
                if (!jgCanPull(layers, li)) { Beep.tone(200f, 0.08f, 1, 0.1f); vibe.tap(); return }
                val risk = jgRisk(layers, li, k, pulls); val fall = Random.nextFloat() < risk
                val afterLayer = layers[li].copyOf(); afterLayer[k] = 0
                val after = ArrayList<IntArray>(layers.map { it.copyOf() }); after[li] = afterLayer
                var toLi = after.size - 1; if (after[toLi].all { it != 0 }) { after.add(intArrayOf(0, 0, 0)); toLi++ }
                val toK = after[toLi].indexOf(0); after[toLi][toK] = 1
                act = JgAct(li, k, t, fall, min(0.09f, 0.01f + risk * 0.14f) * (if (fall) 1.6f else 1f), after, afterLayer, toLi, toK)
                pulls++; loser = cur; vibe.tap(); Beep.tone(520f, 0.06f, 3, 0.12f)
                return
            }
        }
    }
}

@Composable
fun JengaScreen(onBack: () -> Unit) {
    val s = LocalStrings.current; val vibe = LocalVibe.current; val ctx = LocalContext.current
    val prefs = remember { ctx.getSharedPreferences("wolfgames", Context.MODE_PRIVATE) }
    var n by remember { mutableIntStateOf(prefs.getInt("jg_n", 4).coerceIn(1, 8)) }
    SetupThen18(s.jgTitle, onBack, { start ->
        SetupPanel(s.jgDesc, start) {
            Stepper(s.players, n, 1..8) { n = it; prefs.edit().putInt("jg_n", it).apply() }
        }
    }) {
        val g = remember { JengaGame(n, vibe) }
        Anim18(g, onDown = { x, y, t, w, h -> g.down(x, y, t, w, h) }) { c, w, h, t -> g.draw(c, w, h, t, s) }
    }
}
