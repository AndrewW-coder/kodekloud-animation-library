"""Load balancing, narrated, written with the KodeKloud teaching method
(references/teaching.md): problem before solution, one traced request with a named
user, jargon only after the idea, concrete numbers, the cost of the fix, and a recap
that only uses words the video taught.

    manim -pql examples/load_balancer_narrated.py LoadBalancingNarrated
    $env:SDANIM_TTS="silent"; manim -pql ...      # draft without network/audio

Lesson arc:
  hook/baseline  one server answers Alan          -> then it gets popular (CPU 90%)
  option 1       scale up: bigger box              -> ceiling + single point of failure
  option 2       scale out: copies                 -> "which one answers Alan?"
  name it        load balancer = just a server that forwards; trace Alan's request
  how            round robin, counters: 100 requests / 10 servers = ~10 each
  but…           server dies -> health check ("are you alive?") -> skipped
  cost           the load balancer is itself a single point of failure
  recap          scale up vs out, load balancer, health checks -> "scale out, not up"
"""
from manim import *
from sdanim import *


class LoadBalancingNarrated(NarratedScene):
    def construct(self):
        # ── 1. Hook / baseline: one server, one traced request ────────────────
        alan = Node("phone", "Alan", size=0.8)
        srv = Node("server", "Server")
        tiers(alan, srv, x_buff=4.2)
        c = Connector(alan, srv)

        with self.say("Your photo app runs on one server. When Alan opens the app, "
                      "<bookmark mark='req'/>his phone sends a request to that server, "
                      "<bookmark mark='resp'/>and the server sends back his feed."):
            self.show_title("One server")
            self.play(draw_all(alan, srv, c))
            self.wait_until_bookmark("req")
            self.play(send_packet(c, AMBER, 1.0), run_time=1.0)
            self.play(pulse(srv), run_time=0.6)
            self.wait_until_bookmark("resp")
            self.play(send_packet(c, GREEN, 1.0, reverse=True), run_time=1.0)

        crowd = Node("users", "Thousands of users", size=0.9).move_to(alan)
        cpu = mono("CPU 90%", RED, 22).next_to(srv, UP, buff=0.3)
        with self.say("That works, until the app gets popular. <bookmark mark='flood'/>Now thousands "
                      "of requests arrive every second, <bookmark mark='cpu'/>the CPU is stuck at "
                      "ninety percent, and every feed loads slowly."):
            self.play(ReplacementTransform(alan, crowd), run_time=0.8)
            self.wait_until_bookmark("flood")
            self.play(stream(c, n=8, color=AMBER, lag=0.12), run_time=2.0)
            self.wait_until_bookmark("cpu")
            self.play(FadeIn(cpu, shift=UP * 0.1), pulse(srv, RED), run_time=0.6)
            self.caption("One machine can only do so much", RED)

        # ── 2. Option 1: scale up ─────────────────────────────────────────────
        with self.say("The first idea is to <bookmark mark='big'/>buy a bigger server, with more "
                      "CPU and more memory. That's called scaling up, or vertical scaling."):
            self.show_title("Option 1: a bigger server", AMBER)
            self.wait_until_bookmark("big")
            self.play(FadeOut(cpu), srv.animate.scale(1.45), run_time=1.0)
            c2 = Connector(crowd, srv)            # re-aim the arrow at the bigger box
            self.play(Transform(c, c2), run_time=0.3)
            self.caption("Scale up = make one machine bigger", AMBER)

        with self.say("It's simple, but it has a ceiling: you can only buy so big a machine. "
                      "<bookmark mark='down'/>And if that one server dies, your whole app goes down with it."):
            self.wait_until_bookmark("down")
            anim, _ = fail(srv)
            self.play(anim, dim(c, 0.15))
            self.caption("A ceiling, and a single point of failure", RED)

        # ── 3. Option 2: scale out, which raises the question ─────────────────
        self.wipe()
        alan = Node("phone", "Alan", size=0.8)
        lb = Node("lb", "Load balancer", card=True)
        pool = [Node("server", f"Server {i}", size=0.7, label_size=15) for i in (1, 2, 3)]
        tiers(alan, lb, pool, x_buff=2.4, y_buff=0.45)   # final layout, LB slot left empty for now
        question = mono("?", AMBER, 64).move_to(lb)

        with self.say("The other idea is to run <bookmark mark='copies'/>several copies of your app "
                      "on several ordinary servers. That's scaling out, or horizontal scaling."):
            self.show_title("Option 2: more servers", TEAL)
            self.wait_until_bookmark("copies")
            self.play(draw_all(*pool, lag=0.25))
            self.caption("Scale out = add more machines", TEAL)

        with self.say("But that raises a question. <bookmark mark='alan'/>Alan's phone needs one "
                      "address to talk to. <bookmark mark='q'/>So which of these three servers "
                      "should answer him?"):
            self.wait_until_bookmark("alan")
            self.play(draw_in(alan))
            self.wait_until_bookmark("q")
            self.play(FadeIn(question, scale=0.6), *[pulse(s, AMBER) for s in pool], run_time=0.8)

        # ── 4. Name it: the load balancer, then trace one request ─────────────
        c_in = Connector(alan, lb)
        c_out = [Connector(lb, s, color=EDGE) for s in pool]
        with self.say("That's the job of a <bookmark mark='lb'/>load balancer. It's usually just "
                      "another server, whose only job is to take each request "
                      "<bookmark mark='fwd'/>and forward it to one of your app servers."):
            self.show_title("Add a load balancer", PINK)
            self.wait_until_bookmark("lb")
            self.play(FadeOut(question), draw_all(lb, c_in, lag=0.1))
            self.caption("Load balancer: one address in front of many servers", PINK)
            self.wait_until_bookmark("fwd")
            self.play(draw_all(*c_out, lag=0.15, run_time=0.9))

        with self.say("So now, Alan's request goes to the load balancer. <bookmark mark='pick'/>"
                      "It picks server two, <bookmark mark='back'/>and the reply comes back the same way. "
                      "Alan never knows which server answered."):
            self.play(send_packet(c_in, AMBER, 0.9), run_time=0.9)
            self.wait_until_bookmark("pick")
            self.play(send_packet(c_out[1], AMBER, 0.8), run_time=0.8)
            self.play(pulse(pool[1]), run_time=0.5)
            self.wait_until_bookmark("back")
            self.play(send_packet(c_out[1], GREEN, 0.7, reverse=True), run_time=0.7)
            self.play(send_packet(c_in, GREEN, 0.7, reverse=True), run_time=0.7)

        # ── 5. How it picks: round robin, with counters ───────────────────────
        counts = [0, 0, 0]
        ctrs = [mono("0", AMBER, 22).next_to(s, UP, buff=0.18) for s in pool]
        with self.say("How does it pick? The simplest way is round robin: taking turns. "
                      "One, two, three, then back to one. So with ten servers and a hundred "
                      "requests, each server gets about ten."):
            self.show_title("Round robin", PINK)
            self.caption("Round robin = take turns")
            self.play(*[FadeIn(m) for m in ctrs], run_time=0.4)
            for i in range(6):
                s = i % 3
                counts[s] += 1
                new = mono(str(counts[s]), AMBER, 22).move_to(ctrs[s])
                self.play(send_packet(c_in, AMBER, 0.45), run_time=0.45)
                self.play(send_packet(c_out[s], AMBER, 0.5), pulse(pool[s]),
                          Transform(ctrs[s], new), run_time=0.5)
            self.caption("100 requests / 10 servers = about 10 each")

        # ── 6. But… a server dies: health checks ─────────────────────────────
        with self.say("But what if a server dies? Every few seconds, the load balancer asks each "
                      "server: <bookmark mark='ping'/>are you alive? That's called a health check."):
            self.show_title("Health checks", GREEN)
            self.play(*[FadeOut(m) for m in ctrs], run_time=0.3)
            self.wait_until_bookmark("ping")
            self.play(*[round_trip(co, request=MUTED, response=GREEN, run_time=0.6) for co in c_out])
            self.caption("Health check = \"are you alive?\"", GREEN)

        with self.say("When server two <bookmark mark='fail'/>stops answering, it's taken out of rotation, "
                      "<bookmark mark='skip'/>and requests only go to the healthy servers. Alan never notices."):
            self.wait_until_bookmark("fail")
            self.play(send_packet(c_out[1], MUTED, 0.6), run_time=0.6)
            anim, _ = fail(pool[1])
            self.play(anim, dim(c_out[1], 0.15))
            self.caption("Dead servers are skipped automatically", RED)
            self.wait_until_bookmark("skip")
            for s in (0, 2, 0, 2):
                self.play(send_packet(c_in, AMBER, 0.4), run_time=0.4)
                self.play(send_packet(c_out[s], AMBER, 0.4), pulse(pool[s]), run_time=0.45)

        # ── 7. The cost / next problem ────────────────────────────────────────
        with self.say("There's one catch. <bookmark mark='spof'/>The load balancer itself is now "
                      "a single point of failure, so real systems run two of them, "
                      "ready to take over for each other."):
            self.show_title("The catch", RED)
            self.wait_until_bookmark("spof")
            self.play(pulse(lb, RED, scale=1.35), flash_edge(c_in, RED), run_time=0.8)
            self.caption("Run two load balancers, so one can take over", RED)

        # ── 8. Recap, only with words the video taught ────────────────────────
        self.wipe()
        with self.say("So, to recap. Scaling up, a bigger machine, hits a ceiling. "
                      "Scaling out adds more machines, and a load balancer spreads requests "
                      "across them, while health checks skip any that are down."):
            self.show_title("Recap", CYAN)
            self.pros_cons(
                ["Scale out: add machines", "Load balancer spreads requests", "Health checks skip dead servers"],
                ["Scale up: hits a ceiling", "One server = single point of failure"],
            )
        self.wipe()
        with self.say("When one machine isn't enough: scale out, not up."):
            self.quote("scale out, not up")
        self.beat(1)
