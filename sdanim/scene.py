"""Base scene with the recurring screen furniture: top heading, framed panel,
quote box, caption, step counter, and pros/cons lists."""
from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    UR,
    AnimationGroup,
    FadeIn,
    FadeOut,
    ReplacementTransform,
    RoundedRectangle,
    Scene,
    VGroup,
    Write,
)

from .icons import check_badge, cross_badge
from .theme import (
    AMBER,
    BG,
    CYAN,
    MUTED,
    PANEL,
    PANEL_EDGE,
    TEXT,
    apply_theme,
    heading,
    label,
    script,
    two_tone,
)

apply_theme()


class SystemDesignScene(Scene):
    """Subclass this instead of Scene.

    Helpers return the mobject they add, so you can keep animating it.
    """

    def setup(self):
        super().setup()
        self.camera.background_color = BG
        self.title_mob = None
        self.caption_mob = None
        self.step_mob = None

    # ── pacing ───────────────────────────────────────────────────────────
    def beat(self, t: float = 0.6):
        """Short pause between ideas. The style is brisk: 0.4–1.0 s."""
        self.wait(t)

    # ── titles ───────────────────────────────────────────────────────────
    def title_card(self, first: str = "System", second: str = "Design", tag: str | None = None,
                   hold: float = 1.5):
        """Opening card: two-tone script title + optional pill tag underneath."""
        t = two_tone(first, second)
        g = VGroup(t)
        if tag:
            pill_txt = label(tag, CYAN, 18)
            pill = RoundedRectangle(width=pill_txt.width + 0.9, height=0.55, corner_radius=0.27)
            pill.set_fill(CYAN, 0.12).set_stroke(CYAN, 1, 0.25)
            pill_txt.move_to(pill)
            g.add(VGroup(pill, pill_txt).next_to(t, DOWN, buff=0.35))
        g.move_to([0, 0.3, 0])
        self.play(Write(t), run_time=1.2)
        if tag:
            self.play(FadeIn(g[1], shift=UP * 0.15), run_time=0.5)
        self.wait(hold)
        return g

    def show_title(self, text: str, color=CYAN, size: float = 40):
        """Section heading at the top. Replaces the previous one in place."""
        new = heading(text, color, size).to_edge(UP, buff=0.55)
        if self.title_mob is None:
            self.play(Write(new), run_time=0.8)
        else:
            self.play(ReplacementTransform(self.title_mob, new), run_time=0.6)
        self.title_mob = new
        return new

    def dim_title(self):
        """Fade the heading to grey (as when the topic recedes behind content)."""
        if self.title_mob is not None:
            self.play(self.title_mob.animate.set_color(MUTED), run_time=0.4)

    # ── boxes ────────────────────────────────────────────────────────────
    def panel(self, w: float = 12.4, h: float = 5.8, y: float = -0.35):
        """Big faint framed area for content (stage)."""
        p = RoundedRectangle(width=w, height=h, corner_radius=0.18)
        p.set_fill(PANEL, 1).set_stroke(PANEL_EDGE, 1).move_to([0, y, 0])
        self.play(FadeIn(p), run_time=0.4)
        return p

    def quote(self, text: str, color=AMBER, size: float = 38, at=None):
        """Handwritten line inside an outlined rounded box: key takeaway."""
        txt = script(f"“{text}”", color, size)
        box = RoundedRectangle(width=txt.width + 1.4, height=txt.height + 0.8, corner_radius=0.2)
        box.set_fill(BG, 0.9).set_stroke(color, 2.5)
        g = VGroup(box, txt.move_to(box))
        g.move_to(at if at is not None else [0, -0.3, 0])
        self.play(FadeIn(box, scale=0.96), run_time=0.4)
        self.play(Write(txt), run_time=max(0.8, len(text) * 0.03))
        return g

    def caption(self, text: str, color=TEXT, size: float = 32):
        """Bottom subtitle in handwriting; replaces the previous caption."""
        new = script(text, color, size).to_edge(DOWN, buff=0.45)
        if self.caption_mob is None:
            self.play(FadeIn(new, shift=UP * 0.1), run_time=0.4)
        else:
            self.play(FadeOut(self.caption_mob, shift=UP * 0.1), FadeIn(new, shift=UP * 0.1), run_time=0.4)
        self.caption_mob = new
        return new

    def clear_caption(self):
        if self.caption_mob is not None:
            self.play(FadeOut(self.caption_mob), run_time=0.3)
            self.caption_mob = None

    def step(self, n: int, total: int, color=AMBER):
        """'STEP 2 / 5' marker in the top-right corner."""
        new = label(f"step {n} / {total}", color, 16).to_corner(UR, buff=0.5)
        if self.step_mob is None:
            self.play(FadeIn(new), run_time=0.3)
        else:
            self.play(ReplacementTransform(self.step_mob, new), run_time=0.3)
        self.step_mob = new
        return new

    def pros_cons(self, pros, cons, at=None, size: float = 30):
        """Two handwritten lists with check / cross bullets."""
        def col(items, badge):
            rows = VGroup(*[VGroup(badge(), script(t, TEXT, size)).arrange(RIGHT, buff=0.25) for t in items])
            return rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        g = VGroup(col(pros, check_badge), col(cons, cross_badge)).arrange(RIGHT, buff=1.4, aligned_edge=UP)
        g.move_to(at if at is not None else [0, -0.5, 0])
        for r in [*g[0], *g[1]]:
            self.play(FadeIn(r, shift=RIGHT * 0.15), run_time=0.35)
        return g

    def people(self, left: str = "Interviewer", right: str = "You"):
        """The two small people in the bottom corners (dialogue framing)."""
        from .icons import Node
        from .theme import PINK
        a = Node("user", left, color=CYAN, size=0.55, label_size=13).to_corner(DOWN + LEFT, buff=0.35)
        b = Node("user", right, color=PINK, size=0.55, label_size=13).to_corner(DOWN + RIGHT, buff=0.35)
        self.play(FadeIn(a), FadeIn(b), run_time=0.4)
        return a, b

    # ── transitions ──────────────────────────────────────────────────────
    def wipe(self, keep=(), run_time: float = 0.5):
        """Fade out everything except `keep` (and the current title)."""
        keep = list(keep) + ([self.title_mob] if self.title_mob is not None else [])
        fam = {id(f) for k in keep for f in k.get_family()}
        # draw-on animations put a node's parts (not the node) in the scene,
        # so compare by family membership, not identity.
        gone = [m for m in self.mobjects if id(m) not in fam]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)
        if self.caption_mob in gone:
            self.caption_mob = None
        if self.step_mob in gone:
            self.step_mob = None

    def wipe_all(self, run_time: float = 0.5):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)
        self.title_mob = self.caption_mob = self.step_mob = None
