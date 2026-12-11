"""Primary / read-replica database scaling."""
from manim import *
from sdanim import *


class ReadReplicas(SystemDesignScene):
    def construct(self):
        self.title_card("Read", "Replicas", tag="database scaling")
        self.wipe_all()

        self.show_title("Writes go to one primary", TEAL)
        app = Node("server", "App servers", units=3)
        primary = Node("database", "Primary", card=True, color=TEAL)
        replicas = [Node("database", f"Replica {i}", color=CYAN, size=0.7, label_size=15) for i in (1, 2, 3)]
        # triangle layout: reads (app -> replicas) pass under the primary
        app.move_to([-4.6, -0.9, 0])
        primary.move_to([-0.6, 1.5, 0])
        VGroup(*replicas).arrange(DOWN, buff=0.45).move_to([3.9, -0.4, 0])
        w = Connector(app, primary, text="writes", color=AMBER)
        repl = [Connector(primary, r, color=EDGE, dashed=True) for r in replicas]
        self.play(draw_all(app, primary, w, *replicas, *repl, lag=0.1))

        self.caption("Every write lands on the primary...")
        self.play(send_packet(w, AMBER, kind="envelope"))
        self.play(pulse(primary))
        self.caption("...and is copied to replicas asynchronously")
        self.play(fan_out(repl, TEAL, 1.0, lag=0.25))

        self.show_title("Reads spread across replicas", CYAN)
        reads = [Connector(app, r, color=CYAN) for r in replicas]
        # dim the replication edges so the read paths are the only bright lines
        self.play(*[dim(r, 0.12) for r in repl], dim(w, 0.3))
        self.play(*[draw(r) for r in reads])
        self.caption("Read-heavy apps scale by adding replicas")
        for _ in range(2):
            self.play(fan_out(reads, CYAN, 0.8, lag=0.2))

        self.caption("Catch: a replica can lag behind the primary", RED)
        self.play(flash_edge(repl[2], RED), dim(replicas[2], 0.4))
        self.beat(1.5)
