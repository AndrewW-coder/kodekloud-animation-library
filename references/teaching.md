# How to explain: the KodeKloud teaching method

The visual style makes a video look like KodeKloud. **This file is what makes it teach
like KodeKloud.** Write the explanation first, then animate it. A beautiful animation over
an unclear script is still an unclear video.

Distilled from KodeKloud's *System Design For Beginners* lesson notes (Load Balancers,
Stateless vs Stateful, Caching, Message Queues, Sharding, CAP Theorem Without the Math,
How a Request Actually Travels, Vertical vs Horizontal Scaling) and the Kubernetes courses'
cluster-architecture lessons (notes.kodekloud.com).

---

## The one rule

**Problem before solution.** A component never appears until the viewer has *seen* the
pain it fixes. KodeKloud doesn't open with "a load balancer distributes traffic"; it opens
with "your app now runs on ten servers, so which one answers when a user opens it?" The
load balancer then arrives as the answer to a question the viewer is already asking.

If you can't say what breaks without the thing, you're not ready to explain the thing.

---

## The lesson arc (use this for every video)

| # | Beat | What it does | Sounds like |
|---|------|--------------|-------------|
| 1 | **Hook** | A concrete situation plus a question. Often a *symptom* the viewer can picture. | "Users are getting logged out, and you didn't change any code. What happened?" |
| 2 | **Baseline** | The simple setup that works today. Short. | "Right now everything runs on one server." |
| 3 | **Trace & break** | Follow **one** request step by step, with named actors, to the exact moment it fails. | "Alan logs in on Server One… his next click lands on Server Five… Server Five has never heard of him." |
| 4 | **Name it** | Give the jargon *after* the viewer has seen the thing. | "Servers that remember things in their own memory are called *stateful*." |
| 5 | **Fix** | The smallest change that removes the pain. **Replay the same trace**, now succeeding. | "Now both servers read the session from one shared store, and Alan stays logged in." |
| 6 | **Cost / next problem** | Every fix has a price. Ask "but what happens if…?" This is also the bridge to the next lesson. | "But now the load balancer itself is a single point of failure." |
| 7 | **Rule of thumb** | One reusable test or heuristic the viewer can apply alone. | "Ask: if this server vanished right now, would any user lose something?" |
| 8 | **Recap** | 2–3 short points plus a one-line takeaway, using **only words already taught**. | "One machine has a ceiling. A load balancer lets many share the work, and skips the dead ones." |

Short topics can merge beats (2+3, 6+7), but never skip 1, 3, 5 or 8.

---

## Techniques (the toolbox)

### 1. One running example that grows
KodeKloud runs the whole course on **one photo-sharing app** that grows from a single rented
server into a global system. Every lesson starts where the last one left off ("we added
two replicas… but what happens at fifty million users?"). Default to **"your photo app"**
unless the user's topic needs something else, and keep it across a series. Continuity means
the viewer only has to learn the *new* thing.

### 2. Plain words first, jargon second
Say what it *does* in everyday words, then attach the official name:
- "a load balancer is often **just a server** running software whose job is to forward each
  request to one of your app servers… this is a kind of *reverse proxy*."
- "a server is **just a computer in a data center** whose job is to answer requests."

Allow at most **one new term per beat**. Define each term the first time it is said, and
never put an undefined term in a caption or the recap.

### 3. One everyday analogy per concept, mapped onto the picture
- IP address → a phone number; DNS → the internet's phone book
- Kubernetes worker nodes → cargo ships carrying containers; control plane → the control
  ship that plans and watches them; scheduler → the port cranes deciding where cargo goes
- Bandwidth → the width of the pipe; latency → how long one trip takes

Introduce the analogy **once**, show the mapping (the diagram element sits where the
analogy says), then drop it and use the real term. Don't stretch an analogy past what it
explains.

### 4. Named, specific actors
"Alan", "Server One", "Server Five", "shard 2", "photoapp.com". Never "a user",
"some server" or "node X" when you can name it. Specifics are easier to follow than
abstractions.

### 5. Small, concrete numbers, with the arithmetic said aloud
- "ten servers, a hundred requests, so about ten each"
- "a cache read takes under a millisecond; the database takes twenty to thirty"
- "Alan's ID is 10. Ten mod four is two, so Alan lives on shard 2. Add a fifth shard:
  ten mod five is zero, so Alan *moves*." (This shows the resharding pain as a calculation.)
- CPU "at 80 percent", feeds "loading slower". Use symptoms with numbers on them.

### 6. Trace one request before generalising
Follow a single request end to end (DNS lookup → load balancer → server → response) before
showing traffic in bulk. The general rule lands better after one concrete pass.

### 7. Contrast pairs to teach a trade-off
Give the same choice for two different kinds of data and let the answer flip:
- likes on a photo (1,000 vs 1,001 for a moment is fine) → favour **availability**
- a bank balance (spending the same $10 twice is not fine) → favour **consistency**

### 8. Kill the misconception out loud
"A common misconception is that a load balancer is special hardware. In practice…"
"To be clear: storing photos in a database does **not** make your server stateful."
Pre-empt the wrong mental model before it forms.

### 9. Questions as transitions
Move between beats with the question the viewer is about to ask:
"But what happens if one server dies?" / "So how does the app know which shard has Alan?" /
"Why not just buy a bigger server?" Each answer becomes the next beat.

### 10. Signpost and remind
"Let's pause the scaling story for a moment…", "Quick reminder: …", "We've solved reads.
Now writes." Tell viewers where they are. Re-explain a prerequisite in one line instead of
assuming it.

### 11. Show the naive version first
Show the obvious-but-wrong approach (resize the photo *inside* the upload request), let it
fail (the user waits or times out), then show the better design (hand the job to a queue).
The contrast *is* the explanation.

### 12. Always name the trade-off
Every fix gets a "pros / cons" or a "but…": sticky sessions hide the problem but bring back
single-server failure; replicas scale reads but not storage; queues decouple but deliver
*at least once*, so workers must be safe to repeat.

---

## Narration rules (for `self.say`)

- Talk to the viewer: **"you", "your app"**. Use present tense and active voice.
- Use **short sentences, one idea each**, 8–25 words per `say` block.
- Spell out numbers the way you'd say them when the rhythm matters ("about ten each").
- **Never** use a term in the takeaway or caption that the video didn't explain.
- Don't read the caption aloud. The caption is the *term* or the *rule*; the voice explains it.
- Prefer "So…", "But…", "Now…" as connectors. These are how a teacher speaks.
- End lines on the important word, because that's where the bookmark/animation lands.

---

## Mapping the explanation onto the animation

| Teaching move | Animation move |
|---|---|
| Hook symptom | Show the symptom happening (RED packet bounce, `fail`, a slow `send_packet`) *before* any fix appears |
| Name it | Draw the component **on the word** that names it (bookmark), and put the term in the caption |
| Trace one request | One `send_packet` hop by hop with a `mono()` label riding along; `pulse` the node doing the work |
| Fix | **Keep the same layout**; only the new component appears, so the change is the one thing that moves. Replay the *same* trace |
| Generalise | Only now use `stream` / `fan_out` for bulk traffic |
| Analogy | A brief `script()` caption ("think: phone book"), not a new drawing |
| Numbers | `mono()` counters / labels above nodes; change them as the narration does the arithmetic |
| Focus | `dim()` everything not being talked about. If the narration is about the cache, the DB dims |
| Trade-off / next problem | RED `flash_edge` or `fail` on the new weak point (e.g. the load balancer itself) |
| Recap | `wipe()` and then `quote()` with the one-line takeaway, or `pros_cons` |

---

## Clarity check (do this before rendering)

Read the script as a beginner who has never heard the topic's name:

1. After the first 20 seconds, can they say **what problem** this solves?
2. Is every technical term **defined before or as** it's used? Circle each one.
3. Is there **one traced request** with named actors before any bulk traffic?
4. Is there at least **one concrete number** and **one everyday analogy**?
5. Is the **cost** of the solution stated?
6. Does the recap use **only words the video taught**?
7. Does every animation **follow the narration**? Nothing should move before it's mentioned
   or after the voice has moved on.

If any answer is no, fix the script, not the animation.

---

## Before → after (load balancing)

**Before (unclear):** "Imagine your app runs on a single server. As more users show up,
every request lands on that one machine. Eventually it hits its limit… The fix is a load
balancer… round robin… health checks… So: scale out, not up."
→ It never says what "its limit" looks like, never says what a load balancer *is*, defines
nothing, and the takeaway uses two terms that were never taught.

**After:** see `examples/load_balancer_narrated.py`. Hook with a symptom → trace Alan's
request → make the server bigger (vertical) and hit the ceiling → copies of the app
(horizontal) → "which copy answers?" → load balancer as *just a server that forwards*,
one public address → round robin with ten-servers-a-hundred-requests arithmetic → health
check as "are you alive?" ping → cost: the load balancer can fail too → recap that names
scale up / scale out *after* both were shown.

---

## Teaching angles by topic

Hook · analogy · numbers to use · misconception · the "but…" that leads to the next topic.

| Topic | Hook question | Analogy | Concrete numbers | Misconception to kill | Next problem |
|---|---|---|---|---|---|
| Load balancing | "Ten copies of your app, so which one answers?" | receptionist directing visitors | 10 servers, 100 requests → ~10 each | "it's special hardware" (it's usually just software) | the LB is a single point of failure |
| Vertical vs horizontal | "CPU at 80%, feed is slow. Bigger box or more boxes?" | bigger truck vs more trucks | 2× price for 1.3× power at the top tiers | "just buy a bigger server forever" | many servers → which one answers? (LB) |
| Stateless vs stateful | "Users get logged out and you changed nothing" | a note in one waiter's pocket vs the shared order board | Alan: Server One → Server Five | "storing photos makes you stateful" (it doesn't) | sticky sessions hide it but return single-server failure |
| Caching | "Messi's post: the same row read a million times" | keeping your keys by the door, not in the basement | under 1 ms vs 20–30 ms | "cache everything" (cache small, hot, rarely-changing data) | stale data: a deleted photo still served |
| Read replicas | "Reads are drowning the database" | photocopies of a book for a library | 1 primary + 2 replicas = 3× reads | "replicas add storage" (they hold identical copies) | replication lag; failover |
| Sharding | "Fifty million users: the data no longer fits on one machine" | filing cabinets split A–H, I–P, Q–Z | `user_id % 4`; Alan 10 → shard 2 → shard 0 with 5 shards | "replicas solve size" (only sharding does) | hot shards; resharding moves everyone → consistent hashing |
| Message queues | "Upload a photo, then wait 8 s for thumbnails?" | an order ticket rail in a kitchen | handler returns in 50 ms; workers take 2 s each | "queues deliver exactly once" (usually at least once) | duplicates → idempotency |
| CDN | "Users in Sydney, server in Virginia" | a local warehouse vs shipping from the factory | 30 thumbnails × 200 ms round trip | "it's about bandwidth" (mostly round-trip latency) | cache invalidation at the edge |
| CAP | "The link between two databases just broke, and a write arrives" | two bank branches that can't phone each other | 1,000 vs 1,001 likes; $10 spent twice | "pick any two of three" (partitions aren't optional, so it's C vs A during one) | per-data choice: likes vs payments |
| Rate limiting | "One script sends 10,000 requests a second" | a bucket of tokens; each request spends one | 5 tokens, refill 1 per second | "it's only for attackers" (it also protects you from your own bugs) | where to store counters across servers |
| DNS / request path | "You type photoapp.com and press Enter. Then what?" | DNS = phone book, IP = phone number | 4 hops, each one a round trip | "HTTPS hides everything" (IPs and SNI are still visible) | latency → caching and CDNs |
| Kubernetes | "A container crashed at 3 a.m. Who restarts it?" | cargo ships (workers) and a control ship | 3 nodes, 1 fails → pods move | "Kubernetes runs containers" (the runtime does; k8s decides where) | how traffic finds moving pods (Services) |
| Microservices | "One bug in payments takes down the whole site" | one big kitchen vs food-court stalls | 1 deploy vs 12 independent deploys | "microservices are always better" (network calls, more to operate) | service-to-service calls fail → timeouts & retries |
| Timeouts / retries | "The payment service hangs. Does your app hang too?" | hanging up after it rings too long | 2 s timeout, 3 retries with backoff | "retry immediately and forever" (retry storms) | retries duplicate work → idempotency keys |
