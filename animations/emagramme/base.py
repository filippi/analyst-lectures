
from manim import DOWN, LEFT, FadeIn, FadeOut, Line, Scene, VGroup

from .components.labels import label, paragraph
from .theme import CORAL, GOLD, GRID, MUTED, TEXT


class StoryboardScene(Scene):
    def setup_identity(self, locale):
        self.locale = locale
        self.right = VGroup()
        self.right_extras = []
        self.segment_overlays = []
        self.heading = VGroup()
        self.takeaway = VGroup()
        self.add(label(locale["brand"], 15, MUTED).move_to([-7.15, 4.07, 0], aligned_edge=LEFT))
        self.add(label(locale["lesson"], 15, TEXT).move_to([7.15, 4.07, 0], aligned_edge=-LEFT))
        self.add(Line([-7.15, 3.69, 0], [7.15, 3.69, 0], color=GRID, stroke_width=.8))
        self.kind = label(locale["synthetic"], 15, MUTED).move_to([-7.15, -4.12, 0], aligned_edge=LEFT)
        self.add(self.kind)
        self.stage_progress = VGroup()

    def editorial(self, segment, index):
        if len(self.right):
            old = [self.right, self.heading, self.takeaway, self.stage_progress,
                   *self.right_extras, *self.segment_overlays]
            self.play(*[FadeOut(item) for item in old], run_time=.3)
            # Explicitly remove families, including additions made after the initial FadeIn.
            # Do not mutate an already-added VGroup: Cairo may retain the old scene family.
            self.remove(*[member for item in old for member in item.get_family()])
            self.right_extras = []
            self.segment_overlays = []
        self.heading = label(segment["chapter"], 13, GOLD).move_to(
            [-7.15, 3.43, 0], aligned_edge=LEFT)
        kicker = label(segment["kicker"], 13, CORAL, width=5.4).move_to(
            [1.55, 2.84, 0], aligned_edge=LEFT)
        title = label(segment["title"], 33, TEXT, width=5.55, weight="SEMIBOLD")
        if title.height > 1.35:
            title.scale_to_fit_height(1.35)
        title.move_to([1.55, 2.31, 0], aligned_edge=LEFT + -DOWN)
        body = paragraph(segment["body"], 21, width=5.4, color=TEXT)
        if body.height > 1.08:
            body.scale_to_fit_height(1.08)
        body.move_to([1.55, .50, 0], aligned_edge=LEFT + -DOWN)
        self.right = VGroup(kicker, title, body)
        self.takeaway = label(segment["takeaway"], 22, TEXT, width=13.8).move_to([0, -3.64, 0])
        self.stage_progress = VGroup()
        count = len(self.locale["segments"])
        for i in range(count):
            xx = -7.15 + i * 14.3 / count
            self.stage_progress.add(Line([xx, -3.96, 0], [xx + 11.5 / count, -3.96, 0],
                                         color=GOLD if i <= index else GRID,
                                         stroke_width=2 if i == index else 1))
        self.play(FadeIn(self.right, shift=DOWN * .1), FadeIn(self.heading),
                  FadeIn(self.takeaway), FadeIn(self.stage_progress), run_time=.7)

    def right_add(self, *objects, **kwargs):
        group = VGroup(*objects)
        if group.height > 2.35:
            group.scale_to_fit_height(2.35)
        if group.get_top()[1] > -.85:
            group.shift(DOWN * (group.get_top()[1] + .85))
        self.play(FadeIn(group, **kwargs), run_time=.7)
        self.right_extras.append(group)
        return group

    def hold(self, *objects):
        """Keep an explanatory overlay until the next narrative segment begins."""
        self.segment_overlays.extend(objects)
